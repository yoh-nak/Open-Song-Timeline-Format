"""Persist a bound reference effect chain to Production Session device slots."""

from copy import deepcopy
from sqlite3 import Error as SqliteError
from uuid import uuid4

from effect_chain_reorder import EffectLayoutSaveUnresolved
from native_plugin_state_package import LIMITS
from ostf_sdk import EfficientCheckpointRecord, SdkError
from ostf_sdk._package import _stage_ostfp_effect_chain_reorder


class SavedEffectLayout:
    """Reference adapter for exactly one trusted track-to-Production binding."""

    def __init__(self, store, project, layout, track_id, channel_id, device_ids):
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
        order = self._saved_order(self._layout)
        self._stage(order, order)

    def capture(self):
        return deepcopy(self._layout)

    def _order(self, layout):
        rows = [row for row in layout["instances"] if row["trackId"] == self._track_id and row["kind"] == "effect"]
        return [row["instanceId"] for row in sorted(rows, key=lambda row: row["position"])]

    def _saved_order(self, layout):
        return [self._device_ids[key] for key in self._order(layout)]

    def _stage(self, before, after):
        source = self._checkpoint.bytes
        return _stage_ostfp_effect_chain_reorder(source.copy_bytes(), source.identify(), LIMITS,
                                                self._channel_id, before, after)

    def _recover(self, source, operation):
        expected = self._checkpoint
        try:
            receipt = self._store.read_save_receipt(self._project, expected.revision, source, operation)
            active = self._store.read(self._project)
        except (OSError, SqliteError, SdkError) as error:
            raise EffectLayoutSaveUnresolved("Could not verify saved effect order") from error
        if receipt is not None and active is not None and receipt.revision == active.revision:
            if active.bytes.identify() == source.identify():
                return active.revision
        if (receipt is None and active is not None and active.revision == expected.revision
                and active.bytes.identify() == expected.bytes.identify()):
            return None
        raise EffectLayoutSaveUnresolved("Saved effect order and active checkpoint are uncertain")

    def replace(self, expected, candidate, before_commit=None):
        if expected != self._layout:
            return False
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

        base = self._checkpoint
        try:
            source = self._stage(self._saved_order(expected), self._saved_order(candidate))
        except SdkError:
            return False
        # Forward reorders stage a new archive. The inverse can use the exact prior archive.
        if self._previous is not None and candidate == self._previous[0]:
            source = self._previous[1]
        if source.identify() == base.bytes.identify():
            return False
        operation = "effect-order:" + uuid4().hex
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
            raise EffectLayoutSaveUnresolved("Unexpected saved effect-order revision")
        self._checkpoint = EfficientCheckpointRecord(revision, source)
        self._previous = (deepcopy(expected), base.bytes)
        self._layout = deepcopy(candidate)
        return True
