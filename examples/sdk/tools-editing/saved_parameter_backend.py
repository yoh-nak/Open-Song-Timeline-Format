"""Connect a live reference parameter adapter to one OSTFP checkpoint and Project Sync."""

from dataclasses import dataclass
from functools import partial
from uuid import uuid4
from sqlite3 import Error as SqliteError

from native_plugin_state_package import LIMITS, NativeState, fixture_binding, read_bound_states
from native_state_checkpoint import PROJECT, _prepare, _stage, _undo, require
from ostf_sdk import ProjectSyncHost, SdkError, inspect_edition_ostfp
from plugin_parameter_host import ReferencePluginSession


def _matches_checkpoint(current, expected):
    return (current is not None and current.revision == expected.revision
            and current.bytes.identify() == expected.bytes.identify())


def open_saved_plugin_session(project_id, natives, store, capture_views, allows_instance, allows_parameter, *, bindings=None):
    """Open native instances by their channel and device IDs on one durable checkpoint."""
    return _open_session(project_id, natives, store, capture_views, allows_instance, allows_parameter, bindings)


@dataclass(frozen=True)
class UnavailableEffect:
    instance_id: str
    channel_id: str
    device_id: str
    format: str
    plugin_id: str
    state_asset_id: str
    state_sha256: str
    on_unavailable: str | None


def _unavailable_effects(data, missing):
    if not missing:
        return ()
    package = inspect_edition_ostfp(data, LIMITS)
    reports = []
    for key, binding in missing.items():
        slot = next((item for item in package.inspect_production_device_chain(binding.channel_id)
                     if item.device_id == binding.device_id), None)
        if (slot is None or slot.role != "effect" or not slot.enabled or slot.bypass or slot.plugin is None
                or slot.state is None or slot.state.status != "bound" or slot.state_bytes is None):
            raise ValueError("unavailable effect requires an active saved device with bound state")
        reports.append(UnavailableEffect(key, binding.channel_id, slot.device_id, slot.plugin["format"],
                                         slot.plugin["pluginId"], slot.state.asset_id,
                                         slot.state_bytes.identify().sha256, slot.on_unavailable))
    return tuple(reports)


class _SavedSession(ReferencePluginSession):
    @property
    def unavailable_effects(self):
        """Host-only report. No parameter grant or equivalent DSP is implied."""
        return self._unavailable if not self._closed else ()

    def replace_saved_instance(self, instance_id, expected_native, replacement, *, expected_revision):
        """Reopen one saved device under new session-wide grants. Caller owns worker lifetimes."""
        with self._state.lock as outermost:
            require(outermost and not self._closed and not self._state.reopen_required
                    and self._sync is None, "saved session is busy or closed")
            natives, bindings, store, sync, capture_views, offset = self._saved
            require(type(expected_revision) is int and expected_revision == self._state.revision
                    and sync.project_revision == expected_revision, "stale session revision")
            require(instance_id in bindings and natives.get(instance_id) is expected_native,
                    "stale native device")
            require(all(replacement is not native for native in natives.values())
                    and callable(getattr(replacement, "compare_and_set", None))
                    and not getattr(replacement, "requires_reopen", False), "invalid replacement worker")
            checkpoint = store.read(PROJECT)
            require(checkpoint is not None and int(checkpoint.revision) == expected_revision + offset,
                    "stale saved checkpoint")
            archive = checkpoint.bytes.copy_bytes()
            states = read_bound_states(archive, bindings)
            missing = {key: bindings[key] for key in bindings if key not in natives}
            require(_unavailable_effects(archive, missing) == self._unavailable,
                    "unavailable device binding changed")
            require(all(not self._instances[key][1]._backend.requires_reopen
                        and native.capture_state() == states[key].data for key, native in natives.items()),
                    "live device differs from saved checkpoint")

            def still_current():
                return not self._closed and self._state.revision == expected_revision and (
                    sync.project_revision == expected_revision)

            # The sibling worker remains attached. Never restore or roll it back during handoff.
            next_session = _open_session(
                f"native-checkpoint-{uuid4().hex}", {**dict.fromkeys(bindings), **natives, instance_id: replacement},
                store, capture_views, self._allows_instance, self._allows_parameter, bindings,
                handoff=(instance_id, checkpoint, still_current))
            self._invalidate_session()
            sync.close()
            return next_session


def _open_session(project_id, natives, store, capture_views, allows_instance, allows_parameter, bindings,
                  *, handoff=None):
    natives = dict(natives)
    if bindings is None and any(native is None for native in natives.values()):
        raise ValueError("missing workers require explicit saved device bindings")
    bindings = ({key: fixture_binding(native.format) for key, native in natives.items()}
                if bindings is None else dict(bindings))
    require(natives and bindings.keys() == natives.keys()
            and len({binding.device_id for binding in bindings.values()}) == len(natives),
            "each live instance needs a distinct saved device binding")
    missing = {key: binding for key, binding in bindings.items() if natives[key] is None}
    natives = {key: native for key, native in natives.items() if native is not None}
    require(len({id(native) for native in natives.values()}) == len(natives),
            "each loaded device needs its own worker")
    checkpoint = store.read(PROJECT)
    require(checkpoint is not None, "no saved multi-device checkpoint to open")
    if handoff:
        target, expected, still_current = handoff
        require(_matches_checkpoint(checkpoint, expected), "saved checkpoint changed before handoff")
    archive = checkpoint.bytes.copy_bytes()

    unavailable = _unavailable_effects(archive, missing)

    def saved_states(data):
        if _unavailable_effects(data, missing) != unavailable:
            raise ValueError("unavailable effect changed, reopen the saved project")
        states = read_bound_states(data, bindings)
        if any((states[key].format, states[key].plugin_id) != (native.format, native.plugin_id)
               for key, native in natives.items()):
            raise ValueError("saved device identity differs from the live instance")
        return states

    def project_views(data, _changed=None, value=None, *, active=None):
        states = saved_states(data)
        require(all(native.capture_state() == states[key].data for key, native in natives.items()),
                "live native device state differs from the checkpoint being projected")
        gains = {key: value if key == active else SavedParameterBackend._native_value(native)
                 for key, native in natives.items()}
        return capture_views(data, gains)

    states = saved_states(archive)
    previous = []
    sync = None
    try:
        for key, native in natives.items():
            if handoff and key != target:
                continue
            previous.append((native, native.capture_state()))
            SavedParameterBackend._restore_native(native, states[key].data)
        sync = ProjectSyncHost(project_id, project_views(archive))
        backends = {key: SavedParameterBackend(native, store, sync, partial(project_views, active=key),
                                               storage_revision=int(checkpoint.revision), binding=bindings[key])
                    for key, native in natives.items()}
        session = _SavedSession(
            project_id, backends, allows_instance, allows_parameter,
            reconcile_checkpoint=partial(_reconcile_devices, store, sync, int(checkpoint.revision) - sync.project_revision,
                                         natives, backends, saved_states, project_views),
        )
        session._unavailable = unavailable
        session._saved = natives, bindings, store, sync, capture_views, int(checkpoint.revision) - sync.project_revision
        if handoff:
            session._instances[target][1]._validate_backend_catalog()
        require(_matches_checkpoint(store.read(PROJECT), checkpoint) and (not handoff or still_current()),
                "saved multi-device checkpoint changed during open")
    except Exception:
        if sync is not None:
            sync.close()
        for native, state in reversed(previous):
            SavedParameterBackend._restore_native(native, state)
        raise
    return session, sync


def _reconcile_devices(store, sync, offset, natives, backends, saved_states, project_views, expected_revision):
    if any(backend.requires_reopen for backend in backends.values()):
        return {"status": "reopen-required"}
    checkpoint = store.read(PROJECT)
    if checkpoint is None or sync.project_revision != expected_revision:
        return {"status": "stale"}
    revision = int(checkpoint.revision) - offset
    if revision == expected_revision:
        return {"status": "unchanged", "revision": revision}
    if revision != expected_revision + 1:
        return {"status": "reopen-required"}

    archive = checkpoint.bytes.copy_bytes()
    try:
        states = saved_states(archive)
    except (ValueError, SdkError):
        return {"status": "unsupported"}
    changed = []
    status = "stale"
    try:
        for key, native in natives.items():
            before = native.capture_state()
            if before != states[key].data:
                changed.append((native, before))
                SavedParameterBackend._restore_native(native, states[key].data)
        views = project_views(archive)
        if _matches_checkpoint(store.read(PROJECT), checkpoint):
            sync.publish_committed(expected_revision, views)
            for backend in backends.values():
                backend._undo = None
            return {"status": "reconciled", "revision": revision}
    except (OSError, RuntimeError, SqliteError, SdkError, ValueError):
        status = "reload-failed"

    rollback_failed = False
    for native, before in reversed(changed):
        try:
            SavedParameterBackend._restore_native(native, before)
        except (OSError, RuntimeError, SdkError):
            rollback_failed = True
    if rollback_failed:
        for backend in backends.values():
            backend._reopen_required = True
        sync.close()
        return {"status": "reopen-required", "sessionClosed": True}
    return {"status": status}


class SavedParameterBackend:
    """A serialized reference adapter for one device in an open project."""

    def __init__(self, native, store, sync, project_views, *, storage_revision=1, binding=None):
        self.format = native.format
        self.plugin_id = native.plugin_id
        self._native = native
        self._store = store
        self._sync = sync
        self._project_views = project_views
        self._binding = fixture_binding(native.format) if binding is None else binding
        self._revision_offset = storage_revision - sync.project_revision
        self._undo = None
        self._reopen_required = False

    def snapshot(self):
        return self._native.snapshot()

    @property
    def requires_reopen(self):
        return self._reopen_required

    @classmethod
    def reopen(cls, native, store, instance_id, project_views, *, binding=None):
        """Open the latest stored project under a fresh Project Sync instance ID."""
        checkpoint = store.read(PROJECT)
        require(checkpoint is not None, "no saved parameter checkpoint to reopen")
        archive = checkpoint.bytes.copy_bytes()
        binding = fixture_binding(native.format) if binding is None else binding
        state = cls._device_state(archive, native, binding)
        require(state is not None, "the saved checkpoint does not identify one matching native device")
        previous = native.capture_state()
        try:
            cls._restore_native(native, state.data)
            sync = ProjectSyncHost(instance_id, project_views(archive, state, cls._native_value(native)))
            require(_matches_checkpoint(store.read(PROJECT), checkpoint), "saved parameter checkpoint changed during reopen")
        except Exception:
            cls._restore_native(native, previous)
            raise
        return cls(native, store, sync, project_views, storage_revision=int(checkpoint.revision), binding=binding), sync

    @staticmethod
    def _device_state(archive, native, binding):
        state = read_bound_states(archive, {"target": binding})["target"]
        return state if (state.format, state.plugin_id) == (native.format, native.plugin_id) else None

    def _current(self):
        checkpoint = self._store.read(PROJECT)
        if checkpoint is None or int(checkpoint.revision) != self._sync.project_revision + self._revision_offset:
            return None, None
        state = self._device_state(checkpoint.bytes.copy_bytes(), self._native, self._binding)
        if state is None or state.data != self._native.capture_state():
            return None, None
        return checkpoint, state.data

    def _restore(self, state):
        self._restore_native(self._native, state)

    def _rollback_write(self, original):
        try:
            self._restore(original)
        except (OSError, RuntimeError, SqliteError, SdkError, ValueError):
            self._reopen_required = True
            self._sync.close()
            return {"status": "reopen-required", "sessionClosed": True}

    @staticmethod
    def _restore_native(native, state):
        require(native.restore_state(state) and native.capture_state() == state,
                "native state could not be rolled back")

    @staticmethod
    def _native_value(native):
        return next(p["value"] for p in native.snapshot()["parameters"] if p["id"] == native.parameter_id)

    def _publish(self, previous, views):
        revision = int(previous) - self._revision_offset
        published = self._sync.publish_committed(revision, views)
        require(published == revision + 1, "published revision differs from the saved checkpoint")

    def reconcile_checkpoint(self, expected_revision):
        """Reload and publish one externally committed successor."""
        if self._reopen_required:
            return {"status": "reopen-required"}
        checkpoint = self._store.read(PROJECT)
        if checkpoint is None or self._sync.project_revision != expected_revision:
            return {"status": "stale"}
        revision = int(checkpoint.revision) - self._revision_offset
        if revision == expected_revision:
            return {"status": "unchanged", "revision": revision}
        if revision != expected_revision + 1:
            return {"status": "reopen-required"}
        archive = checkpoint.bytes.copy_bytes()
        state = self._device_state(archive, self._native, self._binding)
        if state is None:
            return {"status": "unsupported"}
        previous = self._native.capture_state()
        try:
            self._restore(state.data)
            value = self._native_value(self._native)
            views = self._project_views(archive, state, value)
            if not _matches_checkpoint(self._store.read(PROJECT), checkpoint):
                self._restore(previous)
                return {"status": "stale"}
            self._publish(expected_revision + self._revision_offset, views)
        except Exception:
            self._restore(previous)
            raise
        self._undo = None
        return {"status": "reconciled", "revision": revision, "value": value}

    def write_with_commit_guard(self, catalog_revision, parameter_id, before, after, *, undo, before_commit):
        write = self.undo_compare_and_set if undo else self.compare_and_set
        return write(catalog_revision, parameter_id, before, after, before_commit=before_commit)

    def compare_and_set(self, catalog_revision, parameter_id, before, after, *, before_commit=None):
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
            staged = _stage(base, replacement, self._binding)
            views = self._project_views(staged.copy_bytes(), replacement, result["value"])
            operation = f"typed:{self.format}:{base.revision}:{staged.identify().sha256}"
            if before_commit is not None:
                before_commit()
            _prepare(self._store, base, staged, operation)
            if before_commit is not None:
                before_commit()
        except BaseException as error:
            # The plug-in already changed, but the project checkpoint has not committed.
            failure = self._rollback_write(original)
            if failure is not None and isinstance(error, Exception):
                return failure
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
        if (failure := self._rollback_write(original)) is not None:
            return failure
        return {"status": "stale" if state == "conflict" else state}

    def undo_compare_and_set(self, catalog_revision, parameter_id, before, after, *, before_commit=None):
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
            if before_commit is not None:
                before_commit()
        except BaseException as error:
            failure = self._rollback_write(live)
            if failure is not None and isinstance(error, Exception):
                return failure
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
