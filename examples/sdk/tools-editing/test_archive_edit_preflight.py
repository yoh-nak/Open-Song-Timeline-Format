# SPDX-License-Identifier: MIT

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import Mock

from native_project_conflict import FIXTURE
from native_project_sync import NativeSnapshot, notes_from_archive
from native_project_two_editors import NATIVE_INSTANCE_GUARD, NOTE, NOTE_IDS, TwoEditors, proposal
from preflight_editing_profile import ARCHIVE_EDIT_MODES, NATIVE_REVISION_GUARD, SdkError, preflight_archive_edit
from prepare_discovered_velocity import prepare


class ArchiveEditPreflightTests(TestCase):
    native_features = [*ARCHIVE_EDIT_MODES["embedded-project"], NATIVE_REVISION_GUARD]

    def test_strict_native_instance_guard_requires_implementation_before_open(self):
        native = Mock()
        adapter = TwoEditors(native, Mock(), None, require_instance_guard=True)
        native.archive_edit_features = self.native_features
        with self.assertRaises(SdkError) as missing:
            adapter.open(b"not read", [])
        self.assertEqual(missing.exception.diagnostic.code, "TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE")
        native.archive_edit_features = [*self.native_features, NATIVE_INSTANCE_GUARD]
        native.mutate_project = None
        with self.assertRaises(SdkError):
            adapter.open(b"not read", [])
        native.open.assert_not_called()

    def test_native_mutation_receives_instance_and_revision_including_history(self):
        archive = FIXTURE.read_bytes()
        notes = tuple((note["pitch"], note["velocity"]) for note in notes_from_archive(archive, NOTE_IDS))
        initial = NativeSnapshot("before-switch", "2", archive, notes)
        native = Mock(archive_edit_features=[*self.native_features, NATIVE_INSTANCE_GUARD])
        native.read.return_value = initial
        native.mutate_project.side_effect = SdkError("SDK.STALE_ARTIFACT", "Switched after the read.",
                                                     pointer="/project/instance")
        adapter = TwoEditors(native, Mock(), None, require_instance_guard=True)
        adapter.attach(initial, "open")
        view, _ = adapter.grants["js"]
        pending = proposal(view, "pending-edit", [{"noteId": NOTE, "before": 100, "after": 90}])
        for operation, request in (
            ("commit", lambda: adapter.submit("js", pending, initial.revision, native.commit)),
            ("undo", lambda: adapter.undo(initial.revision)), ("redo", lambda: adapter.redo(initial.revision)),
        ):
            with self.subTest(operation=operation), self.assertRaises(SdkError) as refused:
                request()
            self.assertEqual(refused.exception.pointer, "/project/instance")
            self.assertEqual(native.mutate_project.call_args.args[:3], (operation, initial.instance, initial.revision))
        native.commit.assert_not_called()
        native.undo.assert_not_called()
        native.redo.assert_not_called()
        self.assertEqual(adapter.host.project_revision, 1)

    def test_native_project_replacement_with_same_revision_refuses_pending_edits_and_history(self):
        archive = FIXTURE.read_bytes()
        notes = tuple((note["pitch"], note["velocity"]) for note in notes_from_archive(archive, NOTE_IDS))
        initial = NativeSnapshot("first-open", "revision-1", archive, notes)
        other = NativeSnapshot("second-open", initial.revision, archive, notes)
        native = Mock()
        client = Mock()
        adapter = TwoEditors(native, client, None)
        adapter.attach(initial, "open")
        native.read.return_value = other
        view, _ = adapter.grants["js"]
        pending = proposal(view, "pending-edit", [{"noteId": NOTE, "before": 100, "after": 90}])
        adapter.require_native_guard = Mock()
        for request in (lambda: adapter.submit("js", pending, initial.revision, native.commit),
                        lambda: adapter.undo(initial.revision), lambda: adapter.redo(initial.revision)):
            with self.subTest(request=request), self.assertRaises(SdkError) as refusal:
                request()
            self.assertEqual((refusal.exception.diagnostic.code, refusal.exception.pointer),
                             ("SDK.STALE_ARTIFACT", "/project/instance"))
        native.commit.assert_not_called()
        native.undo.assert_not_called()
        native.redo.assert_not_called()
        self.assertEqual(adapter.host.project_revision, 1)

    def test_native_no_op_does_not_commit_or_publish(self):
        archive = FIXTURE.read_bytes()
        notes = tuple((note["pitch"], note["velocity"]) for note in notes_from_archive(archive, NOTE_IDS))
        initial = NativeSnapshot("open", "revision-1", archive, notes)
        native = Mock()
        native.read.return_value = initial
        adapter = TwoEditors(native, Mock(), None)
        adapter.attach(initial, "open")
        adapter.require_native_guard = Mock()
        view, _ = adapter.grants["js"]
        pending = proposal(view, "no-op", [{"noteId": NOTE, "before": 100, "after": 100}])
        with self.assertRaises(SdkError) as refusal:
            adapter.submit("js", pending, initial.revision, native.commit)
        self.assertEqual((refusal.exception.diagnostic.code, refusal.exception.pointer),
                         ("SDK.INVALID_ARGUMENT", "/proposal"))
        native.commit.assert_not_called()
        self.assertEqual(adapter.host.project_revision, 1)

    def test_save_modes_are_independent(self):
        standalone = ["edit-transaction", "standalone-ostfp-export"]
        project = ["edit-transaction", "project-owned-ostfp", "shared-archive-note-undo"]
        self.assertEqual(preflight_archive_edit("standalone-export", standalone, "instance")["status"], "eligible")
        self.assertEqual(preflight_archive_edit("embedded-project", project, "instance")["status"], "eligible")
        cases = (
            ("standalone-export", project, ["standalone-ostfp-export"]),
            ("embedded-project", standalone, ["project-owned-ostfp", "shared-archive-note-undo"]),
            ("embedded-project", project[:-1], ["shared-archive-note-undo"]),
            ("embedded-project", project[1:], ["edit-transaction"]),
        )
        for mode, declared, missing in cases:
            with self.subTest(mode=mode, declared=declared):
                result = preflight_archive_edit(mode, declared, "instance")
                self.assertEqual(result, {
                    "mode": mode, "status": "host-feature-unavailable",
                    "diagnostic": {"code": "TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE", "targetId": "instance",
                                   "pointer": "/archiveEditFeatures", "missingHostFeatures": missing},
                })

    def test_missing_undo_refuses_before_reading_project_or_creating_a_preview(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            config = root / "host.json"
            config.write_text(json.dumps({"archiveEditFeatures": ["edit-transaction", "project-owned-ostfp"]}),
                              encoding="utf-8")
            result = prepare(root, config, root / "missing.csv", ostfp_reference=(root / "missing.ostfp", "instance"),
                             archive_edit_mode="embedded-project")
            self.assertEqual(result["status"], "host-feature-unavailable")
            self.assertFalse(result["toolLaunched"])
            self.assertEqual(list(root.iterdir()), [config])

    def test_malformed_host_features_fail_closed(self):
        with self.assertRaisesRegex(ValueError, "array of host feature"):
            preflight_archive_edit("embedded-project", "shared-archive-note-undo", "instance")

    def test_guard_refuses_before_reading_project_or_launching_tool(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            config = root / "host.json"
            config.write_text(json.dumps({"archiveEditFeatures": [
                "edit-transaction", "project-owned-ostfp", "shared-archive-note-undo",
            ]}), encoding="utf-8")
            result = prepare(root, config, root / "missing.csv", ostfp_reference=(root / "missing.ostfp", "instance"),
                             archive_edit_mode="embedded-project", native_project_id="project", native_revision="rev",
                             require_native_revision_guard=True)
            self.assertEqual(result["status"], "host-feature-unavailable")
            self.assertEqual(result["diagnostic"]["missingHostFeatures"], ["native-revision-guard"])
            self.assertFalse(result["toolLaunched"])
            self.assertEqual(list(root.iterdir()), [config])

    def test_two_editor_adapter_refuses_before_opening_native_project(self):
        class Unguarded:
            archive_edit_features = ["edit-transaction", "project-owned-ostfp", "shared-archive-note-undo"]

        host = TwoEditors(Unguarded(), None, None)
        with self.assertRaises(SdkError) as error:
            host.open(b"", [])
        self.assertEqual(error.exception.diagnostic.code, "TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE")
        self.assertEqual(error.exception.pointer, "/archiveEditFeatures")
