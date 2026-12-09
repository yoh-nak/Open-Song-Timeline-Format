"""Persist a bound reference effect chain to Production Session device slots."""

from copy import deepcopy
from sqlite3 import Error as SqliteError
from uuid import uuid4

from effect_chain_insert import insert_effect_layout
from effect_chain_remove import remove_effect_layout
from effect_chain_reorder import EffectLayoutSaveUnresolved
from global_mix_transaction import restore_mix_checkpoint
from native_plugin_state_package import LIMITS
from ostf_sdk import EfficientCheckpointRecord, SdkError, inspect_edition_ostfp
from ostf_sdk._package import (
    _inspect_ostfp_effect_removal, _stage_ostfp_effect_chain_reorder, _stage_ostfp_native_effect_insert,
    _stage_ostfp_native_effect_remove,
)


class SavedEffectLayout:
    """Reference adapter for exactly one trusted track-to-Production binding."""

    def __init__(self, store, project, layout, track_id, channel_id, device_ids, *, _restore_backends=None):
        self._store = store
        self._project = project
        self._layout = deepcopy(layout)
        self._track_id = track_id
        self._channel_id = channel_id
        self._device_ids = dict(device_ids)
        self._checkpoint = store.read(project)
        self._previous = None
        if (self._checkpoint is None or set(self._order(self._layout)) != self._device_ids.keys()
                or len(set(self._device_ids.values())) != len(self._device_ids)):
            raise ValueError("Expected a saved checkpoint and a unique device binding for every effect on the track")
        if _restore_backends is None:
            order = self._saved_order(self._layout)
            self._stage(order, order)
        else:
            self._restore_saved_track(_restore_backends)

    @classmethod
    def reopen(cls, store, project, layout, track_id, channel_id, device_ids, backends):
        """Restore bound slots and native state before creating a fresh session."""
        return cls(store, project, layout, track_id, channel_id, device_ids, _restore_backends=backends)

    def capture(self):
        return deepcopy(self._layout)

    def _order(self, layout):
        rows = [row for row in layout["instances"] if row["trackId"] == self._track_id and row["kind"] == "effect"]
        return [row["instanceId"] for row in sorted(rows, key=lambda row: row["position"])]

    def _saved_order(self, layout):
        return [self._device_ids[key] for key in self._order(layout)]

    def _restore_saved_track(self, backends):
        if backends.keys() != self._device_ids.keys():
            raise ValueError("Every saved effect requires its bound native adapter")
        opened = self._checkpoint
        package = inspect_edition_ostfp(opened.bytes.copy_bytes(), LIMITS)
        effects = [slot for slot in package.inspect_production_device_chain(self._channel_id) if slot.role == "effect"]
        ids = {device: instance for instance, device in self._device_ids.items()}
        order = [slot.device_id for slot in effects]
        if set(order) != ids.keys() or len(order) != len(ids):
            raise ValueError("The saved chain differs from its live effect bindings")
        self._stage(order, order)

        state = {}
        rows = {row["instanceId"]: row for row in self._layout["instances"] if row["instanceId"] in backends}
        positions = [rows[key]["position"] for key in self._order(self._layout)]
        for slot, position in zip(effects, positions, strict=True):
            key = ids[slot.device_id]
            native = backends[key]
            if (slot.plugin is None or slot.state_bytes is None
                    or (slot.plugin.get("format"), slot.plugin.get("pluginId")) != (native.format, native.plugin_id)):
                raise ValueError("A saved effect requires matching native identity and bound state")
            state[key] = slot.state_bytes.copy_bytes()
            rows[key].update(position=position, bypass=slot.bypass)

        def is_current():
            active = self._store.read(self._project)
            return (active is not None and active.revision == opened.revision
                    and active.bytes.identify() == opened.bytes.identify())

        result = restore_mix_checkpoint(backends, state, is_current)
        if result["status"] != "reconciled":
            raise RuntimeError(f"Cannot reopen saved effect chain: {result}")

    def _stage(self, before, after):
        source = self._checkpoint.bytes
        return _stage_ostfp_effect_chain_reorder(source.copy_bytes(), source.identify(), LIMITS,
                                                self._channel_id, before, after)

    def inspect_removal(self, track_id, before, instance_id):
        if track_id != self._track_id:
            return {"status": "unsupported"}
        if before != self._order(self._layout) or instance_id not in self._device_ids:
            return {"status": "stale"}
        base = self._checkpoint
        identity = base.bytes.identify()
        try:
            blockers = _inspect_ostfp_effect_removal(
                base.bytes.copy_bytes(), identity, LIMITS, self._channel_id,
                self._saved_order(self._layout), self._device_ids[instance_id],
            )
            active = self._store.read(self._project)
        except SdkError as error:
            if error.diagnostic.code == "SDK.UNSUPPORTED_FORMAT":
                return {"status": "unsupported"}
            return {"status": "inventory-unavailable"}
        except (OSError, SqliteError):
            return {"status": "inventory-unavailable"}
        if active is None or active.revision != base.revision or active.bytes.identify() != identity:
            return {"status": "stale"}
        return {"status": "blocked", "dependencyKinds": blockers} if blockers else {"status": "checked"}

    def _recover(self, source, operation):
        expected = self._checkpoint
        try:
            receipt = self._store.read_save_receipt(self._project, expected.revision, source, operation)
            active = self._store.read(self._project)
        except (OSError, SqliteError, SdkError) as error:
            raise EffectLayoutSaveUnresolved("Could not verify the saved effect chain") from error
        if receipt is not None and active is not None and receipt.revision == active.revision:
            if active.bytes.identify() == source.identify():
                return active.revision
        if (receipt is None and active is not None and active.revision == expected.revision
                and active.bytes.identify() == expected.bytes.identify()):
            return None
        raise EffectLayoutSaveUnresolved("Saved effect chain and active checkpoint are uncertain")

    def insert(self, expected, candidate, before_commit, instance_id, plugin, backend):
        if expected != self._layout or instance_id in self._device_ids:
            return False
        order = self._order(candidate)
        if instance_id not in order:
            return False
        at = order.index(instance_id)
        preview = {"trackId": self._track_id, "effectIndex": at}
        if at > len(self._device_ids) or insert_effect_layout(expected, preview, instance_id) != candidate:
            return False
        base = self._checkpoint.bytes
        try:
            descriptor = {"format": plugin["format"], "pluginId": plugin["pluginId"], "name": plugin["displayName"]}
            capture_state = getattr(backend, "capture_state", None)
            if not callable(capture_state):
                return False
            source = _stage_ostfp_native_effect_insert(
                base.copy_bytes(), base.identify(), LIMITS, self._channel_id, self._saved_order(expected),
                at, instance_id, descriptor, capture_state(),
            )
        except (OSError, RuntimeError, ValueError):
            return False
        return self._save(candidate, source, {**self._device_ids, instance_id: instance_id}, before_commit)

    def remove(self, expected, candidate, before_commit, instance_id):
        if (expected != self._layout or instance_id not in self._device_ids
                or candidate != remove_effect_layout(expected, self._track_id, instance_id)):
            return False
        source = self._checkpoint.bytes
        try:
            updated = _stage_ostfp_native_effect_remove(
                source.copy_bytes(), source.identify(), LIMITS, self._channel_id,
                self._saved_order(expected), self._device_ids[instance_id],
            )
        except SdkError:
            return False
        bindings = {key: device for key, device in self._device_ids.items() if key != instance_id}
        return self._save(candidate, updated, bindings, before_commit)

    def restore_removed_effect(self, expected, candidate, before_commit, instance_id):
        if expected != self._layout or self._previous is None:
            return False
        layout, source, bindings = self._previous
        if (candidate != layout or bindings.keys() - self._device_ids.keys() != {instance_id}
                or any(bindings.get(key) != device for key, device in self._device_ids.items())
                or remove_effect_layout(layout, self._track_id, instance_id) != expected):
            return False
        return self._save(candidate, source, bindings, before_commit)

    def replace(self, expected, candidate, before_commit=None):
        if expected != self._layout:
            return False
        # The confirmed inverse can restore the original ZIP and remove the inserted device binding.
        if (self._previous is not None and candidate == self._previous[0]
                and self._previous[2].keys() <= self._device_ids.keys()):
            _, source, bindings = self._previous
            return self._save(candidate, source, bindings, before_commit)
        changed = deepcopy(expected)
        positions = {row["instanceId"]: row["position"] for row in candidate["instances"]
                     if row["trackId"] == self._track_id and row["kind"] == "effect"}
        if positions.keys() != self._device_ids.keys():
            return False
        slots = [row for row in changed["instances"] if row["instanceId"] in positions]
        if {row["position"] for row in slots} != set(positions.values()) or len(slots) != len(positions):
            return False
        for row in slots:
            row["position"] = positions[row["instanceId"]]
        if changed != candidate:
            return False

        try:
            source = self._stage(self._saved_order(expected), self._saved_order(candidate))
        except SdkError:
            return False
        return self._save(candidate, source, self._device_ids, before_commit)

    def _save(self, candidate, source, bindings, before_commit):
        base = self._checkpoint
        if source.identify() == base.bytes.identify():
            return False
        operation = "effect-layout:" + uuid4().hex
        if before_commit is not None:
            before_commit()
        try:
            result = self._store.replace(self._project, base.revision, source, operation)
        except (OSError, SqliteError, SdkError):
            revision = self._recover(source, operation)
        else:
            if result.state == "conflict":
                return False
            revision = result.revision if result.state == "saved" else self._recover(source, operation)
        if revision is None:
            return False
        if revision != str(int(base.revision) + 1):
            raise EffectLayoutSaveUnresolved("Unexpected saved effect-chain revision")
        self._checkpoint = EfficientCheckpointRecord(revision, source)
        self._previous = (self._layout, base.bytes, self._device_ids)
        self._layout = deepcopy(candidate)
        self._device_ids = dict(bindings)
        return True
