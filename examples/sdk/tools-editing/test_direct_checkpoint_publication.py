"""Check recovery at the journal-to-OSTFP publication boundary."""

from contextlib import closing
from pathlib import Path
from runpy import run_path
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch

from check_parameter_checkpoint import FIXTURE_PCM, edit, frame, gain_catalog, run
from native_parameter_checkpoint_adapter import FileCheckpoint
from native_state_checkpoint import PROJECT
from ostf_sdk import ByteSequence, SdkError, SqliteEfficientCheckpointStorage

ADAPTERS = {"au": "au_parameter_checkpoint_adapter.py", "vst3-clap": "vst3_clap_checkpoint_adapter.py"}


class DirectCheckpointPublicationTest(TestCase):
    def test_initial_recovery_requires_the_original_staged_file(self):
        data = ByteSequence.capture(b"initial checkpoint", 1024)
        with TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.ostfp"
            staged = path.with_suffix(".ostfp.initial")
            with closing(FileCheckpoint(path, False)) as store:
                with patch.object(store, "_publish_initial", side_effect=OSError("initial rename interrupted")):
                    with self.assertRaisesRegex(OSError, "initial rename interrupted"):
                        store.replace(PROJECT, None, data, "seed")
            with closing(FileCheckpoint(path, True)) as store:
                self.assertFalse(path.exists())
                staged.write_bytes(b"wrong staged bytes")
                with self.assertRaisesRegex(ValueError, "staged initial OSTFP does not match"):
                    store.recover_publication()
                self.assertFalse(path.exists())
                staged.write_bytes(data.copy_bytes())
                store.recover_publication()
                self.assertEqual(path.read_bytes(), data.copy_bytes())
                self.assertFalse(staged.exists())
                path.unlink()
                with self.assertRaisesRegex(ValueError, "staged initial OSTFP does not match"):
                    store.recover_publication()
                self.assertFalse(path.exists())

    def test_uncommitted_initial_stage_cannot_be_published(self):
        data = ByteSequence.capture(b"uncommitted checkpoint", 1024)
        replace = SqliteEfficientCheckpointStorage.replace

        def fail_seed(store, namespace, *args):
            if namespace == PROJECT:
                raise OSError("initial journal commit interrupted")
            return replace(store, namespace, *args)

        with TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.ostfp"
            with closing(FileCheckpoint(path, False)) as store:
                with patch.object(SqliteEfficientCheckpointStorage, "replace", fail_seed):
                    with self.assertRaisesRegex(OSError, "initial journal commit interrupted"):
                        store.replace(PROJECT, None, data, "seed")
            with closing(FileCheckpoint(path, True)) as store:
                with self.assertRaisesRegex(ValueError, "journal has no OSTFP checkpoint"):
                    store.recover_publication()
                self.assertFalse(path.exists())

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


def interrupt_undo_child(fixture, arguments):
    adapter = Path(__file__).with_name(ADAPTERS[fixture])
    publish = FileCheckpoint._publish
    publications = 0

    def interrupt_after_commit(store, data):
        nonlocal publications
        publications += 1
        if publications == 3:  # Lead Apply, backing Apply, backing Undo.
            raise OSError("interrupted after Undo journal commit")
        publish(store, data)

    with patch.object(FileCheckpoint, "_publish", interrupt_after_commit), patch.object(sys, "argv", [str(adapter), *arguments]):
        run_path(str(adapter), run_name="__main__")


def interrupt_seed_child(fixture, arguments):
    adapter = Path(__file__).with_name(ADAPTERS[fixture])
    with patch.object(FileCheckpoint, "_publish_initial", side_effect=OSError("initial publication interrupted")), \
            patch.object(sys, "argv", [str(adapter), *arguments]):
        run_path(str(adapter), run_name="__main__")


def check_native_seed(fixture, probes):
    tester = Path(__file__).resolve()
    adapter_path = tester.with_name(ADAPTERS[fixture])
    child = [sys.executable, str(tester), "--interrupt-seed-child", fixture, "--direct-ostfp", *probes]
    adapter = [sys.executable, str(adapter_path), "--direct-ostfp", "--recover-publication", *probes]
    request = frame("read-catalog", instanceId="lead")
    with TemporaryDirectory() as directory:
        checkpoint = Path(directory) / "fixture.ostfp"
        with TestCase().assertRaisesRegex(AssertionError, "initial publication interrupted"):
            run(child, checkpoint, [request])
        assert not checkpoint.exists()
        staged = checkpoint.with_suffix(".ostfp.initial")
        initial_bytes = staged.read_bytes()
        replies, pcm = run(adapter, checkpoint, [request], reopen=True)
        assert gain_catalog(replies[0]["catalog"])["parameters"][0]["value"] == 75
        assert len(pcm) == 1 and pcm[0]["pcm"] == FIXTURE_PCM[fixture][0]
        assert checkpoint.read_bytes() == initial_bytes and not staged.exists()
    print("Interrupted initial OSTFP publication restored both original PCM streams.")


def check_native_undo(fixture, probes):
    tester = Path(__file__).resolve()
    adapter_path = tester.with_name(ADAPTERS[fixture])
    _, lead_pcm, both_pcm = FIXTURE_PCM[fixture]
    child = [sys.executable, str(tester), "--interrupt-undo-child", fixture, "--direct-ostfp", *probes]
    adapter = [sys.executable, str(adapter_path), "--direct-ostfp", *probes]
    backing = frame("read-catalog", instanceId="backing")
    with TemporaryDirectory() as directory:
        checkpoint = Path(directory) / "fixture.ostfp"
        saved_before_backing = b""
        saved_after_backing = b""

        def apply_backing(replies):
            nonlocal saved_before_backing
            saved_before_backing = checkpoint.read_bytes()
            return edit(gain_catalog(replies[2]["catalog"]), "backing-apply")

        def undo_backing(replies):
            nonlocal saved_after_backing
            saved_after_backing = checkpoint.read_bytes()
            return frame("undo-change", instanceId="backing", projectRevision=replies[3]["revision"],
                         requestId="backing-undo")

        requests = [frame("read-catalog", instanceId="lead"),
                    lambda replies: edit(gain_catalog(replies[0]["catalog"]), "lead-apply"),
                    backing, apply_backing, undo_backing, undo_backing]
        replies, pcm = run(child, checkpoint, requests)
        assert replies[1]["status"] == replies[3]["status"] == "applied"
        assert replies[4:] == [{"status": "reopen-required"}] * 2
        assert len(pcm) == 3 and pcm[-1]["pcm"] == both_pcm
        assert saved_before_backing != saved_after_backing == checkpoint.read_bytes()

        stale_edit = edit(gain_catalog(replies[2]["catalog"]), "backing-apply")
        reopened, pcm = run([*adapter, "--recover-publication"], checkpoint,
                            [backing, frame("read-change-receipt", instanceId="backing", requestId="backing-undo"),
                             stale_edit,
                             lambda rows: frame("undo-change", instanceId="backing", requestId="fresh-undo",
                                                projectRevision=rows[0]["catalog"]["projectRevision"])],
                            reopen=True)
        assert gain_catalog(reopened[0]["catalog"])["parameters"][0]["value"] == 50
        assert reopened[1:] == [{"status": "not-found"}, {"status": "wrong-target"}, {"status": "no-undo"}]
        assert len(pcm) == 1 and pcm[0]["pcm"] == lead_pcm
        assert checkpoint.read_bytes() == saved_before_backing
    print("Interrupted native Undo restored the exact pre-edit OSTFP, both PCM streams and a fresh receipt scope.")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--interrupt-undo-child"]:
        interrupt_undo_child(sys.argv[2], sys.argv[3:])
    elif sys.argv[1:2] == ["--interrupt-seed-child"]:
        interrupt_seed_child(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) == 6 and sys.argv[1] == "--native":
        check_native_seed("vst3-clap", sys.argv[2:])
        check_native_undo("vst3-clap", sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == "--native-au":
        check_native_seed("au", sys.argv[2:])
        check_native_undo("au", sys.argv[2:])
    else:
        main()
