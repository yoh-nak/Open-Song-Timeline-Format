"""Commit a verified native batch to one reference OSTFP checkpoint."""

from sqlite3 import Error as SqliteError
from uuid import uuid4

from global_mix_transaction import MixBatchSaveFailure, restore_mix_checkpoint
from native_plugin_state_package import LIMITS, read_bound_states
from ostf_sdk import EfficientCheckpointRecord, SdkError, replace_ostfp_plugin_state


class SavedGlobalMix:
    """Bind a batch-only host session to one opened archive and device map."""

    def __init__(self, store, project, devices, bindings):
        self._store = store
        self._project = project
        self._bindings = dict(bindings)
        self._devices = dict(devices)
        self._checkpoint = store.read(project)
        addresses = {(binding.channel_id, binding.device_id) for binding in self._bindings.values()}
        if (self._checkpoint is None or not self._bindings or self._bindings.keys() != self._devices.keys()
                or len(addresses) != len(self._bindings)):
            raise ValueError("a saved mix requires an existing project and distinct device bindings")
        self._revision = 1
        self._before_apply = None

    @classmethod
    def reopen(cls, store, project, devices, bindings):
        """Restore the latest checkpoint before exposing a new reference session."""
        mix = cls(store, project, devices, bindings)
        result = mix._restore_checkpoint(mix._checkpoint)
        if result["status"] != "reconciled":
            raise RuntimeError(f"Cannot open saved Global Mix: {result}")
        return mix

    def _read_bound_states(self, source):
        try:
            return read_bound_states(source.copy_bytes(), self._bindings)
        except (OSError, RuntimeError, SdkError, ValueError) as error:
            raise MixBatchSaveFailure("save-rejected") from error

    def _check_base(self, base, before):
        current = self._read_bound_states(base)
        for key, native in self._devices.items():
            saved = current[key]
            live_bytes = before[key] if key in before else native.capture_state()
            if (saved.format, saved.plugin_id, saved.data) != (native.format, native.plugin_id, live_bytes):
                raise MixBatchSaveFailure("save-stale")
        return current

    def _stage(self, base, current, changes):
        staged = base
        try:
            for key, data in changes.items():
                binding = self._bindings[key]
                native = current[key]
                staged = replace_ostfp_plugin_state(
                    staged.copy_bytes(), staged.identify(), LIMITS, binding.channel_id, binding.device_id,
                    native.format, native.plugin_id, data,
                )
        except (KeyError, OSError, RuntimeError, SdkError, ValueError) as error:
            raise MixBatchSaveFailure("save-rejected") from error
        return staged

    def _recover(self, expected, candidate, operation):
        try:
            receipt = self._store.read_save_receipt(self._project, expected.revision, candidate, operation)
            current = self._store.read(self._project)
        except (OSError, SqliteError, SdkError) as error:
            raise MixBatchSaveFailure("save-unresolved") from error
        if receipt is not None and current is not None and receipt.revision == current.revision:
            if current.bytes.identify() == candidate.identify():
                return current.revision
        if (receipt is None and current is not None and current.revision == expected.revision
                and current.bytes.identify() == expected.bytes.identify()):
            raise MixBatchSaveFailure("save-rejected")
        raise MixBatchSaveFailure("save-unresolved")

    def reconcile_checkpoint(self, revision):
        """Load the immediate saved successor on the host control path."""
        if revision != self._revision:
            return {"status": "stale"}
        try:
            checkpoint = self._store.read(self._project)
            if checkpoint is None:
                return {"status": "stale"}
            current = self._checkpoint
            if checkpoint.revision == current.revision and checkpoint.bytes.identify() == current.bytes.identify():
                return {"status": "unchanged", "revision": revision}
            if checkpoint.revision != str(int(current.revision) + 1):
                return {"status": "reopen-required", "sessionClosed": True}
            result = self._restore_checkpoint(checkpoint)
        except (OSError, SqliteError, SdkError):
            return {"status": "reload-failed"}
        if result["status"] == "rollback-incomplete":
            return {**result, "sessionClosed": True}
        if result["status"] != "reconciled":
            return result
        self._checkpoint = checkpoint
        self._before_apply = None
        self._revision += 1
        return {"status": "reconciled", "revision": self._revision}

    def _restore_checkpoint(self, checkpoint):
        try:
            states = self._read_bound_states(checkpoint.bytes)
            if any((states[key].format, states[key].plugin_id) != (device.format, device.plugin_id)
                   for key, device in self._devices.items()):
                return {"status": "unsupported"}
            return restore_mix_checkpoint(self._devices, {key: state.data for key, state in states.items()},
                                          lambda: self._checkpoint_is_current(checkpoint))
        except (OSError, SqliteError, MixBatchSaveFailure, SdkError):
            return {"status": "reload-failed"}

    def _checkpoint_is_current(self, checkpoint):
        current = self._store.read(self._project)
        return (current is not None and current.revision == checkpoint.revision
                and current.bytes.identify() == checkpoint.bytes.identify())

    def __call__(self, action, revision, states, guard):
        current = self._checkpoint
        if revision != self._revision:
            raise MixBatchSaveFailure("save-stale")
        bound_states = self._check_base(current.bytes, states.before)
        if action == "apply":
            candidate = self._stage(current.bytes, bound_states, states.after)
        else:
            candidate = self._before_apply
            if candidate is None:
                raise MixBatchSaveFailure("save-stale")
            original = self._read_bound_states(candidate)
            if any(key not in original or original[key].data != data for key, data in states.after.items()):
                raise MixBatchSaveFailure("save-stale")
        if not guard():
            raise MixBatchSaveFailure("denied")
        operation = f"global-mix:{action}:{uuid4().hex}"
        try:
            result = self._store.replace(self._project, current.revision, candidate, operation)
        except (OSError, SqliteError, SdkError):
            saved_revision = self._recover(current, candidate, operation)
        else:
            if result.state == "conflict":
                raise MixBatchSaveFailure("save-stale")
            saved_revision = (result.revision if result.state == "saved"
                              else self._recover(current, candidate, operation))
        if saved_revision != str(int(current.revision) + 1):
            raise MixBatchSaveFailure("save-unresolved")
        self._checkpoint = EfficientCheckpointRecord(saved_revision, candidate)
        self._before_apply = current.bytes if action == "apply" else None
        self._revision += 1
