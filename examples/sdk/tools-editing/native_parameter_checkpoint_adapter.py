"""Serve native fixture PCM and OSTFP state to the checkpoint checker."""

from contextlib import closing
import json
from os import fsync
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile
from uuid import uuid4

from native_state_checkpoint import PROJECT
from native_plugin_state_package import LIMITS, DeviceBinding, NativeState, build_package
from ostf_sdk import ByteSequence, EfficientCheckpointRecord, SdkError, SqliteEfficientCheckpointStorage
from parameter_pipe import serve_parameter_pipe
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


SEED_OPERATION = "seed"


class UnwritableCheckpoint(SqliteEfficientCheckpointStorage):
    def replace(self, namespace, expected_revision, value, operation_id):
        if namespace == PROJECT and expected_revision is not None:
            raise OSError("fixture checkpoint parent is unavailable")
        return super().replace(namespace, expected_revision, value, operation_id)


class FileCheckpoint(SqliteEfficientCheckpointStorage):
    """Single-writer fixture with an OSTFP file and an adjacent receipt journal."""

    _publication_key = "project/native-gain/ostfp-publication"

    def __init__(self, path, reopen):
        self.path = path
        self._initial = path.with_suffix(path.suffix + ".initial")
        journal = path.with_suffix(path.suffix + ".sqlite")
        if journal.is_file() != reopen:
            raise ValueError("Direct OSTFP reopen requires its matching checkpoint journal.")
        super().__init__(journal, LIMITS.max_archive_bytes)

    def read(self, namespace):
        record = super().read(namespace)
        if namespace != PROJECT or record is None:
            return record
        data = self._read_file(self.path)
        if data.identify() != record.bytes.identify():
            raise SdkError("SDK.INVALID_ARGUMENT", "The OSTFP file differs from the checkpoint journal.")
        return EfficientCheckpointRecord(record.revision, data)

    def replace(self, namespace, expected_revision, data, operation_id=None):
        if namespace == PROJECT and expected_revision is None:
            return self._seed(data, operation_id)
        if namespace == PROJECT and expected_revision is not None:
            previous = self.read(PROJECT)
            if previous is None or previous.revision != expected_revision:
                return super().replace(namespace, expected_revision, data, operation_id)
            if not operation_id:
                raise ValueError("A direct OSTFP edit needs a save operation ID.")
            intent = {
                "operationId": operation_id, "beforeRevision": previous.revision,
                "before": previous.bytes.identify().as_dict(), "after": data.identify().as_dict(),
            }
            stored = super().read(self._publication_key)
            expected = None if stored is None else stored.revision
            saved = super().replace(self._publication_key, expected,
                                    ByteSequence.capture(json.dumps(intent).encode(), LIMITS.max_archive_bytes))
            if saved.state != "saved":
                raise OSError("The OSTFP publication intent could not be recorded.")
        result = super().replace(namespace, expected_revision, data, operation_id)
        if namespace == PROJECT and result.state == "saved":
            current = super().read(PROJECT)
            if current.revision == result.revision:
                self._publish(current.bytes)
        return result

    def _seed(self, data, operation_id):
        if operation_id != SEED_OPERATION or self.path.exists() or self.path.is_symlink() or super().read(PROJECT) is not None:
            raise ValueError("Initial OSTFP publication requires an unused path and journal.")
        if data.byte_length > LIMITS.max_archive_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "Checkpoint exceeds the byte limit.")
        with self._initial.open("xb") as staged:
            staged.write(data.copy_bytes())
            staged.flush()
            fsync(staged.fileno())
        result = super().replace(PROJECT, None, data, operation_id)
        if result.state == "saved":
            self._publish_initial(data.identify())
        return result

    def _publish_initial(self, identity):
        if (self.path.exists() or self.path.is_symlink() or self._initial.is_symlink()
                or not self._initial.is_file() or self._read_file(self._initial).identify() != identity):
            raise ValueError("The staged initial OSTFP does not match the unused destination and save record.")
        self._initial.replace(self.path)

    def recover_publication(self):
        """Finish an interrupted publication only when the prior file and save receipt match."""
        current = super().read(PROJECT)
        if current is None:
            raise ValueError("The journal has no OSTFP checkpoint.")
        final_identity = current.bytes.identify()
        if not self.path.exists() and not self.path.is_symlink():
            receipt = self.read_save_receipt(PROJECT, None, final_identity, SEED_OPERATION) if current.revision == "1" else None
            if receipt is None or receipt.revision != current.revision:
                raise ValueError("No committed initial OSTFP publication can restore this missing file.")
            self._publish_initial(final_identity)
            return
        previous_file = self._read_file(self.path).identify()
        if previous_file == final_identity:
            return
        stored = super().read(self._publication_key)
        if stored is not None:
            intent = json.loads(stored.bytes.copy_bytes())
            if intent["before"] == previous_file.as_dict() and intent["after"] == final_identity.as_dict():
                receipt = self.read_save_receipt(PROJECT, intent["beforeRevision"], final_identity, intent["operationId"])
                if receipt is not None and receipt.revision == current.revision:
                    self._publish(current.bytes)
                    return
        raise ValueError("The OSTFP file does not match an interrupted publication.")

    @staticmethod
    def _read_file(path):
        with path.open("rb") as archive:
            return ByteSequence.capture(archive.read(LIMITS.max_archive_bytes + 1), LIMITS.max_archive_bytes)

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
    def __init__(self, session, sync, store, render, bindings, medium, observation_export=None):
        super().__init__(session, lambda _: True, lambda *_: True, lambda *_: True)
        self.sync = sync
        self.store = store
        self.measure = render
        self.bindings = bindings
        self.medium = medium
        self.observation_export = observation_export
        self.before = None
        self.needs_reopen = False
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
        if self.observation_export is not None and phase == self.observation_export[0]:
            with Path(self.observation_export[1]).open("xb") as file:
                file.write(checkpoint.bytes.copy_bytes())
        print("OSTF_SAVED " + json.dumps({"phase": phase, "storageRevision": int(checkpoint.revision),
                                          "medium": self.medium,
                                          "ostfp": checkpoint.bytes.identify().as_dict()}), file=sys.stderr, flush=True)

    def observe(self, action, previous, result):
        if result["status"] == "reopen-required":
            self.needs_reopen = True
            return result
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
        if self.needs_reopen:
            return {"status": "reopen-required"}
        previous = self.store.read(PROJECT)
        return self.observe("apply-change", previous, super().apply_change(instance_id, source, **options))

    def undo_change(self, instance_id, **options):
        if self.needs_reopen:
            return {"status": "reopen-required"}
        previous = self.store.read(PROJECT)
        return self.observe("undo-change", previous, super().undo_change(instance_id, **options))


def parse_checkpoint_arguments(parser):
    parser.add_argument("--checkpoint", type=Path, required=True)
    parser.add_argument("--reopen", action="store_true")
    parser.add_argument("--direct-ostfp", action="store_true")
    parser.add_argument("--export-ostfp", type=Path, help="Write the final saved OSTFP to a new file")
    parser.add_argument("--export-ostfp-observation", nargs=2, metavar=("PHASE", "PATH"),
                        help="Write the saved OSTFP for an observed phase to a new file")
    parser.add_argument("--recover-publication", action="store_true",
                        help="Finish an interrupted direct OSTFP publication before reopening")
    args = parser.parse_args()
    if args.recover_publication and not (args.direct_ostfp and args.reopen):
        parser.error("--recover-publication requires --direct-ostfp and --reopen")
    return args


def serve(instances, checkpoint, reopen, render, *, direct_ostfp=False, recover_publication=False, export_ostfp=None,
          observation_export=None, bindings=None):
    if bindings is None:
        bindings = {key: DeviceBinding(f"{key}-channel", f"{key}-effect") for key in instances}
    assert checkpoint.exists() == reopen or (direct_ostfp and recover_publication and reopen), (
        "use a private checkpoint path created by this test")
    if not checkpoint.parent.is_dir():
        if reopen:
            raise FileNotFoundError("The checkpoint directory is unavailable.")
        store = UnwritableCheckpoint(":memory:", LIMITS.max_archive_bytes)
        medium = "memory"
    elif direct_ostfp:
        store = FileCheckpoint(checkpoint, reopen)
        medium = "file"
    else:
        store = SqliteEfficientCheckpointStorage(checkpoint, LIMITS.max_archive_bytes)
        medium = "sqlite"
    with closing(store):
        if recover_publication:
            store.recover_publication()
        if not reopen:
            for key, target in (("lead", 75), ("backing", 50)):
                instance = instances[key]
                snapshot = instance.snapshot()
                parameter, = [row for row in snapshot["parameters"] if row["id"] == instance.parameter_id]
                if parameter["value"] != target:
                    assert instance.compare_and_set(snapshot["catalogRevision"], instance.parameter_id,
                                                    parameter["value"], target) == {"status": "applied", "value": target}
            states = tuple(NativeState(device.format, device.plugin_id, device.capture_state()) for device in instances.values())
            start = ByteSequence.capture(build_package(states, bindings=tuple(bindings[key] for key in instances)),
                                         LIMITS.max_archive_bytes)
            assert store.replace(PROJECT, None, start, SEED_OPERATION).revision == "1"

        def capture_views(archive, _gains):
            return {"project": ByteSequence.capture(archive, LIMITS.max_archive_bytes)}

        # Project Sync gets a fresh live identity distinct from the saved project revision.
        project_id = f"native-checkpoint-{uuid4().hex}"
        session, sync = open_saved_plugin_session(project_id, instances, store, capture_views,
                                                   lambda _: True, lambda *_: True, bindings=bindings)
        serve_parameter_pipe(ObservedClient(session, sync, store, render, bindings, medium, observation_export),
                             sys.stdin.buffer, sys.stdout.buffer)
        if export_ostfp is not None:
            saved = store.read(PROJECT)
            with export_ostfp.open("xb") as file:
                file.write(saved.bytes.copy_bytes())
