"""Byte-preserving standalone Core output for scoped tool velocity changes."""

from collections.abc import Sequence
from dataclasses import dataclass

from . import ByteSequence, SdkError
from ._core import CoreInspection, _inspect_core_value
from ._json import _rewrite_validated_note_velocities, parse_json


@dataclass(frozen=True, slots=True)
class DraftVelocityChange:
    note_id: str
    before: int | None
    after: int


@dataclass(frozen=True, slots=True)
class DraftCoreVelocityOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection


def _velocity(value: object) -> bool:
    return type(value) in (int, float) and 1 <= value <= 127 and value == int(value)


def parse_draft_velocity_changes(source: bytes) -> tuple[DraftVelocityChange, ...]:
    """Decode only the proposed changes. Selection and project identity belong to the host."""
    if len(source) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "Velocity proposal exceeds 65536 bytes.")
    rows = parse_json(source, require_number_round_trip=True)
    if not isinstance(rows, list) or not rows:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a nonempty velocity change array.")
    seen: set[str] = set()
    changes: list[DraftVelocityChange] = []
    for row in rows:
        if (not isinstance(row, dict) or row.keys() != {"noteId", "before", "after"}
                or not isinstance(row["noteId"], str) or not row["noteId"] or row["noteId"] in seen
                or not (row["before"] is None or _velocity(row["before"])) or not _velocity(row["after"])):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid velocity change or duplicate Note ID.")
        seen.add(row["noteId"])
        changes.append(DraftVelocityChange(row["noteId"], None if row["before"] is None else int(row["before"]), int(row["after"])))
    return tuple(changes)


def write_draft_core_note_velocities(
    source: bytes | bytearray, max_byte_length: int, *, track_id: str, clip_id: str,
    selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange],
) -> DraftCoreVelocityOutput:
    """Prepare standalone Core output for selected notes directly owned by a Clip."""
    original = ByteSequence.capture(source, max_byte_length)
    data = original.copy_bytes()
    root = parse_json(data)
    version = root.get("version") if isinstance(root, dict) else None
    if version not in ("5.4.0", "6.0.0-draft.1"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0 or 6.0.0-draft.1.")
    _inspect_core_value(original, root, version)

    def unique_index(rows, identifier):
        found = [index for index, row in enumerate(rows) if isinstance(row, dict) and row.get("id") == identifier]
        if len(found) != 1:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Missing or ambiguous Clip owner.")
        return found[0]

    track_index = unique_index(root["tracks"], track_id)
    clips = root["tracks"][track_index].get("clips")
    if not isinstance(clips, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected Track clips.")
    clip_index = unique_index(clips, clip_id)
    notes = clips[clip_index].get("notes")
    if not isinstance(notes, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected direct Clip Notes.")
    note_indices = {}
    for index, note in enumerate(notes):
        if not isinstance(note, dict) or not isinstance(note.get("id"), str) or not note["id"]:
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected valid direct Clip Note IDs.")
        velocity = note.get("velocity")
        deviation = note.get("velocityDeviation", 0)
        if (note["id"] in note_indices or ("velocity" in note and not _velocity(velocity)) or
                ("velocityDeviation" in note and (type(deviation) is not float or not deviation.is_integer()
                                                 or velocity is None or not _velocity(velocity + deviation)))):
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected unique Note IDs and valid velocity fields.")
        note_indices[note["id"]] = index
    selected = set(selected_note_ids)
    if not selected or len(selected) != len(selected_note_ids) or selected - note_indices.keys():
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected unique selected Note IDs in the Clip.")
    if not changes:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected at least one velocity change.")
    updates = {}
    for change in changes:
        if change.note_id not in selected or note_indices[change.note_id] in updates:
            raise SdkError("SDK.INVALID_ARGUMENT", "Change is outside selection or repeats a Note.")
        index = note_indices[change.note_id]
        note = notes[index]
        if type(change.before) is bool or note.get("velocity") != change.before:
            raise SdkError("SDK.STALE_ARTIFACT", "Original velocity has changed.")
        if not _velocity(change.after) or not _velocity(change.after + note.get("velocityDeviation", 0)):
            raise SdkError("SDK.INVALID_STRUCTURE", "Velocity or retained deviation endpoint is out of range.")
        updates[index] = (change.before, int(change.after))
    output = _rewrite_validated_note_velocities(data, track_index, clip_index, updates, max_byte_length)
    return DraftCoreVelocityOutput(original, output, _inspect_core_value(output, parse_json(output.copy_bytes()), version))
