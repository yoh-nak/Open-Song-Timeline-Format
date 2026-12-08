"""Verify paired host saves, competing updates, Undo and restart reconciliation."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Barrier
import unittest

from draft_reference_checkpoint import ReferenceCheckpoint, unpack_pair
import test_reference_binding
from test_saved_reference_persistence import fixture_reference


class ReferenceCheckpointTests(unittest.TestCase):
    def test_reopen_retry_and_undo_preserve_exact_pair(self):
        previous, edited = test_reference_binding.ReferenceBindingTests.save_snapshots()
        with TemporaryDirectory() as temporary:
            database = Path(temporary) / "host.sqlite"
            first = ReferenceCheckpoint(database, "fixture")
            initial = first.save(None, *previous, "open")
            changed = first.save(initial.revision, *edited, "apply-title")
            self.assertEqual(changed.state, "saved")
            reopened = ReferenceCheckpoint(database, "fixture")
            receipt = reopened.save(initial.revision, *edited, "apply-title")
            self.assertEqual((receipt.state, receipt.revision), ("saved", changed.revision))
            self.assertEqual(reopened.read(), (changed.revision, edited))
            restored = reopened.save(changed.revision, *previous, "undo")
            self.assertEqual(restored.state, "saved")
            self.assertEqual(first.read(), (restored.revision, previous))
            self.assertNotEqual(restored.revision, initial.revision)
            later_retry = first.save(initial.revision, *edited, "apply-title")
            self.assertEqual((later_retry.state, later_retry.revision), ("saved", changed.revision))
            self.assertEqual(first.read(), (restored.revision, previous))

    def test_competing_saves_cannot_mix_score_and_reference_or_undo_a_newer_revision(self):
        previous, edited = test_reference_binding.ReferenceBindingTests.save_snapshots()
        updated_reference = json.loads(fixture_reference())
        updated_reference["settings"]["value"]["delta"] = 12
        settings_edit = previous[0], test_reference_binding.companion_bytes(previous[0], [updated_reference])
        with TemporaryDirectory() as temporary:
            database = Path(temporary) / "host.sqlite"
            checkpoint = ReferenceCheckpoint(database, "fixture")
            initial = checkpoint.save(None, *previous, "open")
            barrier = Barrier(2, timeout=5)

            def save(pair, operation_id):
                contender = ReferenceCheckpoint(database, "fixture")
                barrier.wait()
                return contender.save(initial.revision, *pair, operation_id)

            with ThreadPoolExecutor(2) as threads:
                futures = [threads.submit(save, pair, op) for pair, op in (
                    (edited, "title"), (settings_edit, "settings"),
                )]
                results = [future.result(timeout=10) for future in futures]
            self.assertCountEqual([result.state for result in results], ["saved", "conflict"])
            index = next(index for index, result in enumerate(results) if result.state == "saved")
            current = results[index].revision, (edited, settings_edit)[index]
            self.assertEqual(checkpoint.read(), current)
            stale = checkpoint.save(initial.revision, *previous, "stale-undo")
            self.assertEqual(stale.state, "conflict")
            self.assertEqual(checkpoint.read(), current)

    def test_mixed_or_truncated_pairs_are_refused(self):
        previous, edited = test_reference_binding.ReferenceBindingTests.save_snapshots()
        with TemporaryDirectory() as temporary:
            checkpoint = ReferenceCheckpoint(Path(temporary) / "host.sqlite", "fixture")
            original = checkpoint.save(None, *previous, "open")
            with self.assertRaisesRegex(ValueError, "companion does not match"):
                checkpoint.save(original.revision, edited[0], previous[1], "mixed")
            self.assertEqual(checkpoint.read(), (original.revision, previous))
        with self.assertRaisesRegex(ValueError, "invalid project pair checkpoint"):
            unpack_pair(b"OSTF-TOOL-PAIR\x00\x00\x00")


if __name__ == "__main__":
    unittest.main()
