"""Expose live AUv3 fixture PCM and SQLite-backed OSTFP state to the checkpoint checker."""

from argparse import ArgumentParser
from contextlib import closing
import json
from pathlib import Path
import sys

from check_au_parameter_tree import AudioUnitParameterTree, BINDINGS, LEAD, running_instances
from native_plugin_state_package import LIMITS, NativeState, build_package
from native_state_checkpoint import PROJECT
from ostf_sdk import ByteSequence, SqliteEfficientCheckpointStorage
from parameter_pipe import serve_parameter_pipe
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


class CheckpointGain(AudioUnitParameterTree):
    def snapshot(self):
        result = super().snapshot()
        for parameter in result["parameters"]:
            if parameter["id"] == LEAD:
                parameter["semantic"] = {"id": "gain.linearMultiplier", "source": "adapter"}
        return result


class UnwritableCheckpoint(SqliteEfficientCheckpointStorage):
    def replace(self, namespace, expected_revision, value, operation_id):
        if namespace == PROJECT and expected_revision is not None:
            raise OSError("fixture checkpoint parent is unavailable")
        return super().replace(namespace, expected_revision, value, operation_id)


class ObservedClient(ReferenceParameterClient):
    def __init__(self, session, sync, store, instances):
        super().__init__(session, lambda _: True, lambda *_: True, lambda *_: True)
        self.sync = sync
        self.store = store
        self.instances = instances
        self.before = None
        self.saved_revision = int(store.read(PROJECT).revision)
        self.report("open")

    def measure(self):
        return {key: instance.render() for key, instance in self.instances.items()}

    def report(self, phase):
        self.pcm = self.measure()
        print("OSTF_PCM " + json.dumps({"phase": phase, "revision": self.sync.project_revision, "pcm": self.pcm}),
              file=sys.stderr, flush=True)

    def observe(self, action, previous, result):
        if result == {"status": "save-failed"}:
            current = self.store.read(PROJECT)
            assert current.revision == previous.revision and current.bytes.identify() == previous.bytes.identify()
            assert self.measure() == self.pcm
            return {"status": "checkpoint-failed"}
        saved = self.store.read(PROJECT)
        if int(saved.revision) != self.saved_revision:
            assert result["status"] == "applied" and int(saved.revision) == self.saved_revision + 1
            self.saved_revision += 1
            if action == "apply-change":
                self.before = previous.bytes.copy_bytes()
            else:
                assert saved.bytes.copy_bytes() == self.before
                self.before = None
            self.report(action)
        return result

    def apply_change(self, instance_id, source, **options):
        previous = self.store.read(PROJECT)
        return self.observe("apply-change", previous, super().apply_change(instance_id, source, **options))

    def undo_change(self, instance_id, **options):
        previous = self.store.read(PROJECT)
        return self.observe("undo-change", previous, super().undo_change(instance_id, **options))


def serve(raw, checkpoint, reopen):
    instances = {"lead": raw["mix"], "backing": raw["copy"]}
    bindings = dict(zip(instances, BINDINGS.values(), strict=True))
    assert checkpoint.exists() == reopen, "use a private checkpoint path created by this test"
    store = (SqliteEfficientCheckpointStorage(checkpoint, LIMITS.max_archive_bytes) if checkpoint.parent.is_dir() else
             UnwritableCheckpoint(":memory:", LIMITS.max_archive_bytes))
    with closing(store):
        if not reopen:
            assert instances["backing"].compare_and_set(1, LEAD, 75, 50) == {"status": "applied", "value": 50}
            states = tuple(NativeState(device.format, device.plugin_id, device.capture_state()) for device in instances.values())
            start = ByteSequence.capture(build_package(states, bindings=tuple(bindings.values())), LIMITS.max_archive_bytes)
            assert store.replace(PROJECT, None, start, "seed").revision == "1"

        def capture_views(archive, _gains):
            return {"project": ByteSequence.capture(archive, LIMITS.max_archive_bytes)}

        # Project Sync gets a fresh live identity distinct from the saved project revision.
        project_id = "auv3-checkpoint-" + store.read(PROJECT).revision
        session, sync = open_saved_plugin_session(project_id, instances, store, capture_views,
                                                   lambda _: True, lambda *_: True, bindings=bindings)
        serve_parameter_pipe(ObservedClient(session, sync, store, instances), sys.stdin.buffer, sys.stdout.buffer)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--reopen", action="store_true")
    args = parser.parse_args()
    with running_instances(args.probe.resolve(strict=True), adapter=CheckpointGain) as devices:
        serve(devices, args.checkpoint, args.reopen)
