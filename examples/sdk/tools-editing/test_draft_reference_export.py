"""Exercise new-folder publication from a verified host checkpoint."""

from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from draft_reference_checkpoint import ReferenceCheckpoint
from draft_reference_export import MEMBERS, READY, complete_export, prepare_export, read_export
import test_reference_binding


class ReferenceExportTests(unittest.TestCase):
    def test_complete_after_either_partial_order_and_retry_without_changes(self):
        old, edited = test_reference_binding.ReferenceBindingTests.save_snapshots()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            checkpoint = ReferenceCheckpoint(root / "host.sqlite", "project")
            initial = checkpoint.save(None, *old, "create")
            saved = checkpoint.save(initial.revision, *edited, "apply")
            snapshot = checkpoint.read()
            self.assertEqual(snapshot, (saved.revision, edited))
            for index in range(len(MEMBERS)):
                with self.subTest(written=MEMBERS[index]):
                    folder = root / f"staging-{index}"
                    prepare_export(folder, snapshot)
                    self.assertIsNone(read_export(folder))
                    (folder / MEMBERS[index]).write_bytes(edited[index])
                    self.assertIsNone(read_export(folder))
                    complete_export(folder, snapshot)
                    self.assertEqual(read_export(folder), snapshot)
                    moved = Path(copytree(folder, root / f"copied-{index}"))
                    self.assertEqual(read_export(moved), snapshot)
                    complete_export(folder, snapshot)
                    self.assertEqual(read_export(folder), snapshot)
            self.assertEqual(checkpoint.read(), snapshot)

    def test_competing_snapshot_or_foreign_partial_file_preserves_the_export(self):
        old, edited = test_reference_binding.ReferenceBindingTests.save_snapshots()
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            folder = root / "reserved"
            prepare_export(folder, ("1", old))
            with self.assertRaisesRegex(ValueError, "retained export intent"):
                complete_export(folder, ("2", edited))
            self.assertIsNone(read_export(folder))
            foreign = folder / MEMBERS[1]
            foreign.write_bytes(b"partial or unrelated bytes")
            with self.assertRaisesRegex(ValueError, "conflicting export file"):
                complete_export(folder, ("1", old))
            self.assertEqual(foreign.read_bytes(), b"partial or unrelated bytes")
            self.assertFalse((folder / MEMBERS[0]).exists())
            self.assertFalse((folder / READY).exists())
            with self.assertRaises(FileExistsError):
                prepare_export(folder, ("2", edited))
            self.assertEqual(foreign.read_bytes(), b"partial or unrelated bytes")

    def test_reader_refuses_published_files_that_change(self):
        old, _ = test_reference_binding.ReferenceBindingTests.save_snapshots()
        with TemporaryDirectory() as temporary:
            folder = Path(temporary) / "exported"
            prepare_export(folder, ("1", old))
            complete_export(folder, ("1", old))
            companion = folder / MEMBERS[1]
            companion.write_bytes(old[1] + b"\n")
            with self.assertRaisesRegex(ValueError, "published files do not match"):
                read_export(folder)
            with self.assertRaisesRegex(ValueError, "published export differs"):
                complete_export(folder, ("1", old))
            self.assertEqual(companion.read_bytes(), old[1] + b"\n")


if __name__ == "__main__":
    unittest.main()
