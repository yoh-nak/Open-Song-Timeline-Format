"""Exercise a draft installer without changing real installation roots."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from check_discovered_tool_approval import identify_selected_tool
from publish_staged_tool import begin_stage, publish_stage, review_stage
from scan_discovery_layout import MANIFEST, scan_roots
from test_discovered_tool_approval import BOUNDS
from test_scan_discovery_layout import TARGET, TOOL, VELOCITY, entry
from test_select_discovered_tool import install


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
