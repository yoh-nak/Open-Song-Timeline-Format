"""Serve native fixture PCM and OSTFP state to the checkpoint checker."""

from contextlib import closing
import json
from os import fsync
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile
from uuid import uuid4

from native_plugin_state_package import LIMITS, DeviceBinding, NativeState, build_package
from native_state_checkpoint import PROJECT
from ostf_sdk import ByteSequence, EfficientCheckpointRecord, SdkError, SqliteEfficientCheckpointStorage
from parameter_pipe import serve_parameter_pipe
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


class UnwritableCheckpoint(SqliteEfficientCheckpointStorage):
    def replace(self, namespace, expected_revision, value, operation_id):
        if namespace == PROJECT and expected_revision is not None:
            raise OSError("fixture checkpoint parent is unavailable")
        return super().replace(namespace, expected_revision, value, operation_id)


class FileCheckpoint(SqliteEfficientCheckpointStorage):
    """Single-writer fixture with an OSTFP file and an adjacent receipt journal."""

    def __init__(self, path, reopen):
        self.path = path
        journal = path.with_suffix(path.suffix + ".sqlite")
        if journal.is_file() != reopen:
            raise ValueError("Direct OSTFP reopen requires its matching checkpoint journal.")
        super().__init__(journal, LIMITS.max_archive_bytes)

    def read(self, namespace):
        record = super().read(namespace)
        if namespace != PROJECT or record is None:
            return record
        with self.path.open("rb") as archive:
            data = ByteSequence.capture(archive.read(LIMITS.max_archive_bytes + 1), LIMITS.max_archive_bytes)
        if data.identify() != record.bytes.identify():
            raise SdkError("SDK.INVALID_ARGUMENT", "The OSTFP file differs from the checkpoint journal.")
        return EfficientCheckpointRecord(record.revision, data)

    def replace(self, namespace, expected_revision, data, operation_id=None):
        if namespace == PROJECT and expected_revision is not None:
            self.read(PROJECT)
        result = super().replace(namespace, expected_revision, data, operation_id)
        if namespace == PROJECT and result.state == "saved":
            current = super().read(PROJECT)
            if current.revision == result.revision:
                self._publish(current.bytes)
        return result

    def _publish(self, data):
        staged = None
        try:
            with NamedTemporaryFile(dir=self.path.parent, delete=False) as file:
                staged = Path(file.name)
                file.write(data.copy_bytes())
                file.flush()
                fsync(file.fileno())
            staged.replace(self.path)
        finally:
            if staged is not None:
                staged.unlink(missing_ok=True)


class ObservedClient(ReferenceParameterClient):
    def __init__(self, session, sync, store, render, bindings, medium):
        super().__init__(session, lambda _: True, lambda *_: True, lambda *_: True)
        self.sync = sync
        self.store = store
        self.measure = render
        self.bindings = bindings
        self.medium = medium
        self.before = None
        self.saved_revision = int(store.read(PROJECT).revision)
        self.report("open")

    def list_instances(self):
        rows = super().list_instances()
        for row in rows:
            binding = self.bindings[row["instanceId"]]
            row["savedDevice"] = {"channelId": binding.channel_id, "deviceId": binding.device_id}
        return rows

    def report(self, phase):
        self.pcm = self.measure()
        print("OSTF_PCM " + json.dumps({"phase": phase, "revision": self.sync.project_revision, "pcm": self.pcm}),
              file=sys.stderr, flush=True)
        checkpoint = self.store.read(PROJECT)
        print("OSTF_SAVED " + json.dumps({"phase": phase, "storageRevision": int(checkpoint.revision),
                                          "medium": self.medium,
                                          "ostfp": checkpoint.bytes.identify().as_dict()}), file=sys.stderr, flush=True)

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


def serve(instances, checkpoint, reopen, render, *, direct_ostfp=False):
    bindings = {key: DeviceBinding(f"{key}-channel", f"{key}-effect") for key in instances}
    assert checkpoint.exists() == reopen, "use a private checkpoint path created by this test"
    if not checkpoint.parent.is_dir():
        store = UnwritableCheckpoint(":memory:", LIMITS.max_archive_bytes)
        medium = "memory"
    elif direct_ostfp:
        store = FileCheckpoint(checkpoint, reopen)
        medium = "file"
    else:
        store = SqliteEfficientCheckpointStorage(checkpoint, LIMITS.max_archive_bytes)
        medium = "sqlite"
    with closing(store):
        if not reopen:
            for key, target in (("lead", 75), ("backing", 50)):
                instance = instances[key]
                snapshot = instance.snapshot()
                parameter, = [row for row in snapshot["parameters"] if row["id"] == instance.parameter_id]
                if parameter["value"] != target:
                    assert instance.compare_and_set(snapshot["catalogRevision"], instance.parameter_id,
                                                    parameter["value"], target) == {"status": "applied", "value": target}
            states = tuple(NativeState(device.format, device.plugin_id, device.capture_state()) for device in instances.values())
            start = ByteSequence.capture(build_package(states, bindings=tuple(bindings.values())), LIMITS.max_archive_bytes)
            assert store.replace(PROJECT, None, start, "seed").revision == "1"

        def capture_views(archive, _gains):
            return {"project": ByteSequence.capture(archive, LIMITS.max_archive_bytes)}

        # Project Sync gets a fresh live identity distinct from the saved project revision.
        project_id = f"native-checkpoint-{uuid4().hex}"
        session, sync = open_saved_plugin_session(project_id, instances, store, capture_views,
                                                   lambda _: True, lambda *_: True, bindings=bindings)
        serve_parameter_pipe(ObservedClient(session, sync, store, render, bindings, medium),
                             sys.stdin.buffer, sys.stdout.buffer)
