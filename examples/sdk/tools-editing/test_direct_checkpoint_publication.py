"""Check recovery at the journal-to-OSTFP publication boundary."""

from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

from native_parameter_checkpoint_adapter import FileCheckpoint, PROJECT
from ostf_sdk import ByteSequence, SdkError, SqliteEfficientCheckpointStorage


class DirectCheckpointPublicationTest(TestCase):
    def test_committed_save_recovers_only_over_the_recorded_predecessor(self):
        prior = ByteSequence.capture(b"prior checkpoint", 1024)
        successor = ByteSequence.capture(b"successor checkpoint", 1024)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.ostfp"
            with closing(FileCheckpoint(path, False)) as store:
                self.assertEqual(store.replace(PROJECT, None, prior, "seed").revision, "1")
                with patch.object(store, "_publish", side_effect=OSError("interrupted before rename")):
                    with self.assertRaisesRegex(OSError, "interrupted before rename"):
                        store.replace(PROJECT, "1", successor, "edit")

            with closing(FileCheckpoint(path, True)) as store:
                self.assertEqual(path.read_bytes(), prior.copy_bytes())
                with self.assertRaisesRegex(SdkError, "differs from the checkpoint journal"):
                    store.read(PROJECT)
                path.write_bytes(b"unrelated bytes")
                with self.assertRaisesRegex(ValueError, "does not match an interrupted publication"):
                    store.recover_publication()
                self.assertEqual(path.read_bytes(), b"unrelated bytes")
                path.write_bytes(prior.copy_bytes())
                store.recover_publication()
                store.recover_publication()
                restored = store.read(PROJECT)
                self.assertEqual(restored.revision, "2")
                self.assertEqual(restored.bytes.copy_bytes(), successor.copy_bytes())

    def test_intent_without_commit_leaves_the_previous_checkpoint(self):
        prior = ByteSequence.capture(b"prior checkpoint", 1024)
        successor = ByteSequence.capture(b"successor checkpoint", 1024)
        replace = SqliteEfficientCheckpointStorage.replace

        def fail_before_commit(store, namespace, *args):
            if namespace == PROJECT:
                raise OSError("interrupted before journal commit")
            return replace(store, namespace, *args)

        with TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.ostfp"
            with closing(FileCheckpoint(path, False)) as store:
                self.assertEqual(store.replace(PROJECT, None, prior, "seed").revision, "1")
                with patch.object(SqliteEfficientCheckpointStorage, "replace", fail_before_commit):
                    with self.assertRaisesRegex(OSError, "interrupted before journal commit"):
                        store.replace(PROJECT, "1", successor, "edit")

            with closing(FileCheckpoint(path, True)) as store:
                store.recover_publication()
                self.assertEqual(store.read(PROJECT).revision, "1")
                self.assertEqual(path.read_bytes(), prior.copy_bytes())


if __name__ == "__main__":
    main()
