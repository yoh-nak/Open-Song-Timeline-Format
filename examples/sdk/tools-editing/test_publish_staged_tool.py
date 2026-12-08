"""Exercise a draft installer without changing real installation roots."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from check_discovered_tool_approval import check_local_approval, identify_selected_tool
from publish_staged_tool import (
    _publication_lock, begin_stage, inspect_publication, publish_stage, restore_retired_version, retire_version, review_stage,
)
from scan_discovery_layout import MANIFEST, scan_roots
from test_discovered_tool_approval import BOUNDS
from test_scan_discovery_layout import TARGET, TOOL, VELOCITY, entry
from select_discovered_tool import select_tool
from test_select_discovered_tool import FEATURES, HOST, install, reference


def populate_stage(root, version):
    stage = begin_stage(root, TOOL)
    (stage / "bin").mkdir()
    (stage / "bin" / "velocity-editor").write_bytes(b"placeholder from reviewed distribution")
    (stage / MANIFEST).write_text(json.dumps({
        "manifestVersion": 1, "toolId": TOOL, "version": version, "settingsSchemas": ["velocity-style/1"],
        "capabilities": {"revisions": [1], "operations": [VELOCITY]}, "entryPoints": [entry()],
    }), encoding="utf-8")
    reviewed = review_stage(root, TOOL, version, stage, TARGET, **BOUNDS)
    return stage, reviewed


class PublishStagedToolTests(unittest.TestCase):
    def test_process_exit_at_either_side_of_rename_preserves_the_package(self):
        child = """
import json
import os
from pathlib import Path
import sys
from publish_staged_tool import publish_stage

root, tool, version, stage, target, reviewed, bounds, phase = json.loads(sys.argv[1])
rename = Path.rename

def stop_during_rename(source, destination):
    if phase == 'after':
        rename(source, destination)
    os._exit(41)

Path.rename = stop_during_rename
publish_stage(root, tool, version, stage, tuple(target), reviewed, **bounds)
"""
        for phase in ("before", "after"):
            with self.subTest(phase=phase), TemporaryDirectory() as temporary:
                root = Path(temporary).resolve()
                older = install(root, "1.0.0")
                previous_bytes = older.read_bytes()
                stage, approved = populate_stage(root, "1.2.0")
                args = (root, TOOL, "1.2.0", stage, TARGET, approved)
                encoded = json.dumps([str(root), TOOL, "1.2.0", str(stage), TARGET, approved, BOUNDS, phase])
                process = subprocess.run([sys.executable, "-c", child, encoded], cwd=Path(__file__).resolve().parent,
                                         capture_output=True, timeout=15)
                self.assertEqual(process.returncode, 41, process.stderr.decode(errors="replace"))
                candidates = scan_roots([root], target=TARGET)["candidates"]
                versions = [candidate["version"] for candidate in candidates]
                self.assertEqual(versions, ["1.0.0"] if phase == "before" else ["1.0.0", "1.2.0"])
                self.assertEqual(older.read_bytes(), previous_bytes)

                self.assertTrue((stage.parent / ".publish-guard").is_file())
                expected = "ready-to-publish" if phase == "before" else "published"
                self.assertEqual(inspect_publication(*args, **BOUNDS), expected)
                if phase == "before":
                    publish_stage(*args, **BOUNDS)
                    self.assertEqual(inspect_publication(*args, **BOUNDS), "published")

    def test_live_owner_refuses_another_process_and_releases_on_close(self):
        child = """
from pathlib import Path
import sys
from publish_staged_tool import _publication_lock

try:
    with _publication_lock(Path(sys.argv[1])):
        print('acquired')
except FileExistsError:
    print('busy')
"""
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            stage, _ = populate_stage(root, "1.2.0")
            command = [sys.executable, "-c", child, str(stage.parent)]
            with _publication_lock(stage.parent):
                result = subprocess.check_output(command, cwd=Path(__file__).resolve().parent, timeout=15, text=True)
                self.assertEqual(result.strip(), "busy")
            result = subprocess.check_output(command, cwd=Path(__file__).resolve().parent, timeout=15, text=True)
            self.assertEqual(result.strip(), "acquired")

    def test_inspection_rejects_a_directory_in_place_of_the_publication_guard(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            stage, approved = populate_stage(root, "1.2.0")
            guard = stage.parent / ".publish-guard"
            guard.mkdir()
            with self.assertRaisesRegex(ValueError, "regular publication guard"):
                inspect_publication(root, TOOL, "1.2.0", stage, TARGET, approved, **BOUNDS)
            self.assertTrue(stage.is_dir())
            self.assertTrue(guard.is_dir())

    def test_inspection_distinguishes_staging_and_completed_publication(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            stage, approved = populate_stage(root, "1.2.0")
            args = (root, TOOL, "1.2.0", stage, TARGET, approved)
            self.assertEqual(inspect_publication(*args, **BOUNDS), "ready-to-publish")
            self.assertEqual(scan_roots([root], target=TARGET)["candidates"], [])
            lock = stage.parent / ".publish-lock"
            lock.write_bytes(b"existing lock")
            self.assertEqual(inspect_publication(*args, **BOUNDS), "publication-busy")
            self.assertEqual(lock.read_bytes(), b"existing lock")
            lock.unlink()
            installed = publish_stage(*args, **BOUNDS)
            self.assertEqual(inspect_publication(*args, **BOUNDS), "published")
            self.assertFalse(stage.exists())
            self.assertFalse(lock.exists())
            self.assertEqual(scan_roots([root], target=TARGET)["candidates"][0]["version"], "1.2.0")
            (installed / "bin/velocity-editor").write_bytes(b"changed")
            self.assertEqual(inspect_publication(*args, **BOUNDS), "conflict")
            self.assertEqual((installed / "bin/velocity-editor").read_bytes(), b"changed")

    def test_inspection_preserves_overlapping_paths_and_reports_missing_copies(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            stage, approved = populate_stage(root, "1.2.0")
            args = (root, TOOL, "1.2.0", stage, TARGET, approved)
            installed_descriptor = install(root, "1.2.0")
            self.assertEqual(inspect_publication(*args, **BOUNDS), "conflict")
            self.assertTrue(stage.is_dir())
            self.assertTrue(installed_descriptor.is_file())
            self.assertEqual(inspect_publication(root, TOOL, "2.0.0", stage.parent / ".stage-absent",
                                                 TARGET, approved, **BOUNDS), "missing")
            with self.assertRaisesRegex(ValueError, "directly under the Tool directory"):
                inspect_publication(root, TOOL, "1.2.0", root / ".stage-foreign", TARGET, approved, **BOUNDS)
            self.assertFalse((stage.parent / ".publish-lock").exists())

    def test_retirement_and_restore_keep_the_exact_saved_reference(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            install(root, "1.0.0")
            stage, approved = populate_stage(root, "1.2.0")
            installed = publish_stage(root, TOOL, "1.2.0", stage, TARGET, approved, **BOUNDS)
            exact = reference({"exact": "1.2.0"})
            before = scan_roots([root], target=TARGET)["candidates"]
            self.assertEqual(select_tool(before, reference(), HOST, FEATURES)["candidate"]["version"], "1.2.0")
            portable = root / "project-tool-reference.json"
            portable.write_text(json.dumps(exact), encoding="utf-8")
            saved = portable.read_bytes()
            descriptor = (installed / MANIFEST).read_bytes()
            retired = retire_version(root, TOOL, "1.2.0", TARGET, approved, **BOUNDS)
            self.assertFalse(installed.exists())
            self.assertTrue(retired.parent.name.startswith(".retired-"))
            self.assertEqual((retired / MANIFEST).read_bytes(), descriptor)
            self.assertEqual((retired / "bin/velocity-editor").read_bytes(), b"placeholder from reviewed distribution")
            remaining = scan_roots([root], target=TARGET)
            self.assertEqual([candidate["version"] for candidate in remaining["candidates"]], ["1.0.0"])
            self.assertEqual(remaining["diagnostics"], [])
            self.assertEqual(select_tool(remaining["candidates"], exact, HOST, FEATURES)["status"], "unavailable")
            self.assertEqual(select_tool(remaining["candidates"], reference(), HOST, FEATURES)["candidate"]["version"], "1.0.0")
            self.assertEqual(portable.read_bytes(), saved)
            restored = restore_retired_version(root, TOOL, "1.2.0", retired, TARGET, approved, **BOUNDS)
            self.assertEqual(restored, installed)
            self.assertFalse(retired.exists())
            restored_candidates = scan_roots([root], target=TARGET)["candidates"]
            selection = select_tool(restored_candidates, exact, HOST, FEATURES)
            self.assertEqual(selection["candidate"]["version"], "1.2.0")
            self.assertEqual(check_local_approval(selection["candidate"], approved, **BOUNDS)["status"], "matched")
            self.assertEqual((restored / MANIFEST).read_bytes(), descriptor)
            self.assertEqual(portable.read_bytes(), saved)

    def test_restore_refuses_changed_package_occupied_path_and_another_tool_root(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            stage, approved = populate_stage(root, "1.2.0")
            installed = publish_stage(root, TOOL, "1.2.0", stage, TARGET, approved, **BOUNDS)
            retired = retire_version(root, TOOL, "1.2.0", TARGET, approved, **BOUNDS)
            payload = retired / "bin/velocity-editor"
            original = payload.read_bytes()
            payload.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "retained Tool differs"):
                restore_retired_version(root, TOOL, "1.2.0", retired, TARGET, approved, **BOUNDS)
            self.assertFalse(installed.exists())
            payload.write_bytes(original)
            lock = installed.parent / ".publish-lock"
            lock.touch()
            with self.assertRaises(FileExistsError):
                restore_retired_version(root, TOOL, "1.2.0", retired, TARGET, approved, **BOUNDS)
            self.assertTrue(lock.exists())
            lock.unlink()
            replacement = install(root, "1.2.0")
            replacement_bytes = replacement.read_bytes()
            with self.assertRaisesRegex(FileExistsError, "already present"):
                restore_retired_version(root, TOOL, "1.2.0", retired, TARGET, approved, **BOUNDS)
            self.assertEqual(replacement.read_bytes(), replacement_bytes)
            other_root = root / "other"
            (other_root / TOOL).mkdir(parents=True)
            with self.assertRaisesRegex(ValueError, "under the same Tool directory"):
                restore_retired_version(other_root, TOOL, "1.2.0", retired, TARGET, approved, **BOUNDS)
            self.assertEqual(payload.read_bytes(), original)

    def test_retire_refuses_changed_or_in_use_package_without_hiding_it(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            stage, approved = populate_stage(root, "1.2.0")
            installed = publish_stage(root, TOOL, "1.2.0", stage, TARGET, approved, **BOUNDS)
            payload = installed / "bin/velocity-editor"
            original = payload.read_bytes()
            payload.write_bytes(b"changed")
            with self.assertRaisesRegex(ValueError, "differs from the reviewed package"):
                retire_version(root, TOOL, "1.2.0", TARGET, approved, **BOUNDS)
            payload.write_bytes(original)
            with patch.object(Path, "rename", side_effect=PermissionError("Tool is in use")):
                with self.assertRaisesRegex(PermissionError, "in use"):
                    retire_version(root, TOOL, "1.2.0", TARGET, approved, **BOUNDS)
            self.assertTrue(installed.exists())
            self.assertEqual(list(installed.parent.glob(".retired-*")), [])
            self.assertFalse((installed.parent / ".publish-lock").exists())

    def test_only_published_versions_are_visible_and_identity_is_unchanged(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            older = install(root, "1.0.0")
            prior = older.read_bytes()
            stage, approved = populate_stage(root, "1.2.0")
            before = scan_roots([root], target=TARGET)
            self.assertEqual([entry["version"] for entry in before["candidates"]], ["1.0.0"])
            self.assertEqual(before["diagnostics"], [])
            destination = publish_stage(root, TOOL, "1.2.0", stage, TARGET, approved, **BOUNDS)
            after = scan_roots([root], target=TARGET)
            self.assertEqual([entry["version"] for entry in after["candidates"]], ["1.0.0", "1.2.0"])
            self.assertEqual(after["diagnostics"], [])
            self.assertEqual(identify_selected_tool(after["candidates"][1], **BOUNDS), approved)
            self.assertEqual(destination, root / TOOL / "1.2.0")
            self.assertFalse(stage.exists())
            self.assertEqual(older.read_bytes(), prior)

    def test_changed_stage_never_becomes_a_candidate(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            stage, reviewed = populate_stage(root, "1.2.0")
            (stage / "defaults.json").write_bytes(b'{"delta":15}')
            with self.assertRaisesRegex(ValueError, "differs from the reviewed package"):
                publish_stage(root, TOOL, "1.2.0", stage, TARGET, reviewed, **BOUNDS)
            self.assertTrue(stage.exists())
            self.assertEqual(scan_roots([root], target=TARGET), {"candidates": [], "diagnostics": []})
            self.assertFalse((stage.parent / ".publish-lock").exists())

    def test_existing_version_and_busy_lock_preserve_the_stage(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            stage, reviewed = populate_stage(root, "1.2.0")
            lock = stage.parent / ".publish-lock"
            lock.touch()
            with self.assertRaises(FileExistsError):
                publish_stage(root, TOOL, "1.2.0", stage, TARGET, reviewed, **BOUNDS)
            self.assertTrue(lock.exists())
            lock.unlink()
            destination = stage.parent / "1.2.0"
            destination.mkdir()
            with self.assertRaisesRegex(FileExistsError, "already present"):
                publish_stage(root, TOOL, "1.2.0", stage, TARGET, reviewed, **BOUNDS)
            self.assertTrue(stage.exists())
            self.assertEqual(list(destination.iterdir()), [])

    def test_stage_from_another_root_is_rejected(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            other_root = root / "other"
            other_root.mkdir()
            stage, reviewed = populate_stage(other_root, "1.2.0")
            (root / TOOL).mkdir()
            with self.assertRaisesRegex(ValueError, "stage directly under the Tool directory"):
                publish_stage(root, TOOL, "1.2.0", stage, TARGET, reviewed, **BOUNDS)
            self.assertTrue(stage.exists())
            self.assertFalse((root / TOOL / "1.2.0").exists())


if __name__ == "__main__":
    unittest.main()
