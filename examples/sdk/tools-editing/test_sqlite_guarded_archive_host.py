# SPDX-License-Identifier: MIT
"""Test the persisted revision boundary through independent SQLite connections."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json
from pathlib import Path
from shutil import copyfile
from subprocess import check_output
import sys
from tempfile import TemporaryDirectory
from threading import Barrier
from unittest import TestCase, main
from unittest.mock import patch

from check_project_sync import FIXTURE, NOTE_IDS
from native_project_sync import encode, stage_velocities
from preflight_editing_profile import preflight_archive_edit
from sqlite_guarded_archive_host import (
    ARCHIVE_EDIT_FEATURES, MAX_CHECKPOINT_BYTES, TARGET, ReferenceHost, SdkError, checkpoint, sdk,
)


HERE = Path(__file__).resolve().parent
OPERATION = "edit-note-velocity"
OFFER = {"revisions": [1], "operations": [
    {"operation": OPERATION, "target": "note-selection", "requiredHostFeatures": []},
]}


class SqliteGuardedHostTests(TestCase):
    def setUp(self):
        workspace = self.enterContext(TemporaryDirectory())
        self.database = Path(workspace) / "reference.sqlite"
        self.host = ReferenceHost(self.database)
        self.source = FIXTURE.read_bytes()
        self.original = self.host.open(self.source)

    def candidate(self, wire):
        return stage_velocities(self.source, TARGET, list(NOTE_IDS), sdk.parse_draft_velocity_changes(wire))

    def proposal(self, after):
        return encode([{"noteId": NOTE_IDS[0], "before": 100, "after": after}])

    def test_tool_commit_history_and_fresh_process_reopen(self):
        preflight = preflight_archive_edit("embedded-project", list(ARCHIVE_EDIT_FEATURES), "fixture-velocity",
                                          require_native_revision_guard=True)
        self.assertEqual(preflight["status"], "eligible")
        tool = [sys.executable, str(HERE / "tool.py")]
        description = sdk.parse_draft_tool_description(check_output([*tool, "describe"], timeout=15))
        initial = self.host.read()
        request = sdk.encode_draft_tool_proposal_request(
            OFFER, description, "note-selection", {"edit-transaction"}, OPERATION,
            encode([{"noteId": note["id"], "before": note["velocity"]} for note in initial["notes"]]),
        )
        wire = check_output([*tool, "accept"], input=request, timeout=15)
        applied = self.host.apply(initial["revision"], self.candidate(wire), wire)
        forward = self.host.read()
        self.assertEqual([n["velocity"] for n in forward["notes"]], [90, 96])
        self.assertEqual((forward["undoDepth"], forward["redoDepth"]), (1, 0))
        undone = self.host.undo(applied)
        self.assertEqual(self.host.read() | {"revision": initial["revision"], "redoDepth": 0}, initial)
        self.assertEqual(self.host.read()["redoDepth"], 1)
        redone = self.host.redo(undone)
        reopened = json.loads(check_output(
            [sys.executable, str(HERE / "sqlite_guarded_archive_host.py"), str(self.database)], timeout=15,
        ))
        self.assertEqual(reopened, forward | {"revision": redone})
        self.assertEqual(len({initial["revision"], applied, undone, redone}), 4)

    def test_atomic_guard_rejects_writer_that_passed_initial_revision_check(self):
        wires = [self.proposal(90), self.proposal(75)]
        candidates = [self.candidate(wire) for wire in wires]
        both_validated = Barrier(2, timeout=10)

        def overlap(*args, **kwargs):
            staged = stage_velocities(*args, **kwargs)
            both_validated.wait()
            return staged

        def apply(pair):
            wire, candidate = pair
            host = ReferenceHost(self.database)
            try:
                return host.apply(self.original, candidate, wire)
            except SdkError as error:
                return error

        with patch("sqlite_guarded_archive_host.stage_velocities", side_effect=overlap):
            with ThreadPoolExecutor(max_workers=2) as pool:
                outcomes = list(pool.map(apply, zip(wires, candidates, strict=True)))
        committed = self.host.read()
        self.assertEqual(outcomes.count(committed["revision"]), 1)
        refusal = next(result for result in outcomes if result != committed["revision"])
        self.assertEqual((refusal.diagnostic.code, refusal.pointer), ("SDK.STALE_ARTIFACT", "/project/revision"))
        winner = outcomes.index(committed["revision"])
        self.assertEqual([n["velocity"] for n in committed["notes"]], [[90, 75][winner], 96])
        self.assertEqual((committed["undoDepth"], committed["redoDepth"]), (1, 0))
        undone = self.host.undo(committed["revision"])
        self.assertEqual([n["velocity"] for n in self.host.read()["notes"]], [100, 96])
        self.host.redo(undone)
        self.assertEqual(self.host.read()["archiveSha256"], committed["archiveSha256"])

    def test_wrong_candidate_preserves_project_and_history(self):
        original = self.host.read()
        with self.assertRaises(SdkError) as refused:
            self.host.apply(self.original, self.candidate(self.proposal(75)), self.proposal(90))
        self.assertEqual(refused.exception.pointer, "/project/candidate")
        self.assertEqual(self.host.read(), original)

    def test_equal_archives_in_different_databases_refuse_foreign_preview(self):
        copy = self.database.with_name("copy.sqlite")
        copyfile(self.database, copy)
        other = ReferenceHost(copy)
        original, copied = self.host.read(), other.read()
        self.assertEqual(copied | {"revision": original["revision"]}, original)
        self.assertNotEqual(copied["revision"], original["revision"])
        wire = self.proposal(90)
        with self.assertRaises(SdkError) as refused:
            other.apply(original["revision"], self.candidate(wire), wire)
        self.assertEqual((refused.exception.diagnostic.code, refused.exception.pointer),
                         ("SDK.STALE_ARTIFACT", "/project/revision"))
        self.assertEqual(other.read(), copied)
        self.assertEqual(self.host.read(), original)

    def test_no_op_preserves_revision_and_redo(self):
        edit = self.proposal(90)
        applied = self.host.apply(self.original, self.candidate(edit), edit)
        self.host.undo(applied)
        before = self.host.read()
        unchanged = self.proposal(100)
        with self.assertRaises(SdkError) as refused:
            self.host.apply(before["revision"], self.candidate(unchanged), unchanged)
        self.assertEqual(refused.exception.pointer, "/proposal")
        self.assertEqual(self.host.read(), before)

    def test_legacy_record_remains_readable_and_upgrades_on_write(self):
        database = self.database.with_name("legacy.sqlite")
        original = self.host.read()
        legacy = {"current": checkpoint(self.source, original["notes"]), "undo": [], "redo": []}
        with closing(sdk.SqliteEfficientCheckpointStorage(database, MAX_CHECKPOINT_BYTES)) as store:
            raw = sdk.ByteSequence.capture(encode(legacy), MAX_CHECKPOINT_BYTES)
            self.assertEqual(store.replace("project", None, raw).state, "saved")
        host = ReferenceHost(database)
        before = host.read()
        self.assertEqual(before["archiveSha256"], original["archiveSha256"])
        wire = self.proposal(90)
        revision = host.apply(before["revision"], self.candidate(wire), wire)
        self.assertEqual(ReferenceHost(database).read()["revision"], revision)
        with closing(sdk.SqliteEfficientCheckpointStorage(database, MAX_CHECKPOINT_BYTES)) as store:
            state = json.loads(store.read("project").bytes.copy_bytes())
            self.assertTrue(state["projectId"])


if __name__ == "__main__":
    main()
