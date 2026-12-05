"""Connect a live reference parameter adapter to one OSTFP checkpoint and Project Sync."""

from sqlite3 import Error as SqliteError

from native_plugin_state_package import NativeState, read_states
from native_state_checkpoint import PROJECT, _prepare, _stage, _undo, require
from ostf_sdk import SdkError


class SavedParameterBackend:
    """A serialized reference adapter for one device in an open project."""

    def __init__(self, native, store, sync, project_views):
        self.format = native.format
        self.plugin_id = native.plugin_id
        self._native = native
        self._store = store
        self._sync = sync
        self._project_views = project_views
        self._undo = None
        self._reopen_required = False

    def snapshot(self):
        return self._native.snapshot()

    @property
    def requires_reopen(self):
        return self._reopen_required

    def _device_state(self, archive):
        matching = [state for state in read_states(archive)
                    if (state.format, state.plugin_id) == (self.format, self.plugin_id)]
        return matching[0] if len(matching) == 1 else None

    def _current(self):
        checkpoint = self._store.read(PROJECT)
        if checkpoint is None or int(checkpoint.revision) != self._sync.project_revision:
            return None, None
        state = self._device_state(checkpoint.bytes.copy_bytes())
        if state is None or state.data != self._native.capture_state():
            return None, None
        return checkpoint, state.data

    def _restore(self, state):
        require(self._native.restore_state(state) and self._native.capture_state() == state,
                "native state could not be rolled back")

    def _publish(self, previous, views):
        revision = self._sync.publish_committed(int(previous), views)
        require(revision == int(previous) + 1, "published revision differs from the saved checkpoint")

    def reconcile_checkpoint(self, expected_revision):
        """Reload and publish one externally committed successor."""
        if self._reopen_required:
            return {"status": "reopen-required"}
        checkpoint = self._store.read(PROJECT)
        if checkpoint is None or self._sync.project_revision != expected_revision:
            return {"status": "stale"}
        revision = int(checkpoint.revision)
        if revision == expected_revision:
            return {"status": "unchanged", "revision": revision}
        if revision != expected_revision + 1:
            return {"status": "reopen-required"}
        archive = checkpoint.bytes.copy_bytes()
        state = self._device_state(archive)
        if state is None:
            return {"status": "unsupported"}
        previous = self._native.capture_state()
        try:
            self._restore(state.data)
            value = next(p["value"] for p in self.snapshot()["parameters"] if p["id"] == self._native.parameter_id)
            views = self._project_views(archive, state, value)
            current = self._store.read(PROJECT)
            if (current is None or current.revision != checkpoint.revision
                    or current.bytes.identify() != checkpoint.bytes.identify()):
                self._restore(previous)
                return {"status": "stale"}
            self._publish(expected_revision, views)
        except Exception:
            self._restore(previous)
            raise
        self._undo = None
        return {"status": "reconciled", "revision": revision, "value": value}

    def compare_and_set(self, catalog_revision, parameter_id, before, after):
        if self._reopen_required:
            return {"status": "reopen-required"}
        base, original = self._current()
        if base is None:
            return {"status": "stale"}
        result = self._native.compare_and_set(catalog_revision, parameter_id, before, after)
        if result["status"] != "applied":
            return result
        try:
            replacement = NativeState(self.format, self.plugin_id, self._native.capture_state())
            staged = _stage(base, replacement)
            views = self._project_views(staged.copy_bytes(), replacement, result["value"])
            operation = f"typed:{self.format}:{base.revision}:{staged.identify().sha256}"
            _prepare(self._store, base, staged, operation)
        except Exception:
            self._restore(original)
            raise
        try:
            saved = self._store.replace(PROJECT, base.revision, staged, operation)
        except (OSError, SqliteError):
            saved = self._recover_saved_write(base, staged, operation)
        else:
            saved = {"state": saved.state, "revision": saved.revision}
        if saved["state"] != "saved":
            return self._failed_save(saved["state"], original)
        require(int(saved["revision"]) == int(base.revision) + 1, "unexpected typed checkpoint revision")
        self._undo = (operation, base.bytes, original)
        self._publish(base.revision, views)
        return result

    def _recover_saved_write(self, base, candidate, operation):
        try:
            receipt = self._store.read_save_receipt(PROJECT, base.revision, candidate, operation)
            current = self._store.read(PROJECT)
        except (OSError, SqliteError, SdkError):
            return {"state": "reopen-required"}
        if receipt is None:
            if (current is not None and current.revision == base.revision
                    and current.bytes.identify() == base.bytes.identify()):
                return {"state": "save-failed"}
            return {"state": "conflict"}
        if (current is None or current.revision != receipt.revision
                or current.bytes.identify() != candidate.identify()):
            return {"state": "reopen-required"}
        return {"state": "saved", "revision": receipt.revision}

    def _failed_save(self, state, original):
        if state == "reopen-required":
            self._reopen_required = True
        self._restore(original)
        return {"status": "stale" if state == "conflict" else state}

    def undo_compare_and_set(self, catalog_revision, parameter_id, before, after):
        if self._reopen_required:
            return {"status": "reopen-required"}
        current, live = self._current()
        if current is None or self._undo is None:
            return {"status": "stale"}
        operation, original_zip, original_state = self._undo
        result = self._native.compare_and_set(catalog_revision, parameter_id, before, after)
        if result["status"] != "applied":
            return result
        try:
            restored = self._native.capture_state()
            require(restored == original_state, "inverse write did not restore the saved device state")
            state = NativeState(self.format, self.plugin_id, restored)
            views = self._project_views(original_zip.copy_bytes(), state, result["value"])
        except Exception:
            self._restore(live)
            raise
        try:
            saved = _undo(self._store, operation)
        except (OSError, SqliteError):
            saved = self._recover_saved_write(current, original_zip, f"undo:{operation}")
        if saved["state"] != "saved":
            return self._failed_save(saved["state"], live)
        require(int(saved["revision"]) == int(current.revision) + 1, "unexpected typed Undo checkpoint revision")
        self._undo = None
        self._publish(current.revision, views)
        return result
