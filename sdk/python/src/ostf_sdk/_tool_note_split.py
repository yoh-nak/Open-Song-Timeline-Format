"""Read-only validation for draft Note Splitter proposals."""

import re
from collections.abc import Mapping, Sequence

from . import MAX_SAFE_INTEGER, SdkError
from ._json import parse_json


def _integer(value, low, high):
    return type(value) in (int, float) and low <= value <= high and value == int(value)


def stage_draft_note_splits(
    source: bytes, selected_notes: Sequence[Mapping[str, object]], expected_revision: int, current_revision: int,
    reserved_ids: Sequence[str], new_note_ids: Sequence[str],
) -> tuple[dict, ...]:
    """Assign host-provided IDs to a proposal at the same project revision."""
    if not all(_integer(value, 0, MAX_SAFE_INTEGER) for value in (expected_revision, current_revision)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative safe revisions.")
    if expected_revision != current_revision:
        raise SdkError("SDK.STALE_ARTIFACT", "Note split selection revision changed.")
    groups = [group for group in parse_draft_note_splits(source, selected_notes) if group["strokes"]]
    if len(new_note_ids) != sum(len(group["strokes"]) - 1 for group in groups):
        raise SdkError("SDK.INVALID_ARGUMENT", "Incorrect number of new Note IDs.")
    occupied = set(reserved_ids) | {note["noteId"] for note in selected_notes}
    for identifier in new_note_ids:
        if (not isinstance(identifier, str) or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier) is None
                or identifier in occupied):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid or occupied new Note ID.")
        occupied.add(identifier)
    fresh = iter(new_note_ids)
    return tuple({"sourceNoteId": group["noteId"], "notes": tuple(
        {**stroke, "noteId": next(fresh) if index else group["noteId"]}
        for index, stroke in enumerate(group["strokes"])
    )} for group in groups)


def parse_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]]) -> tuple[dict, ...]:
    """Check proposed strokes against host-owned selected Note intervals."""
    if len(source) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "Note split proposal exceeds 65536 bytes.")
    selected: dict[str, tuple[int, int]] = {}
    for note in selected_notes:
        identifier, start, end = note.get("noteId"), note.get("startTick"), note.get("endTick")
        if (not isinstance(identifier, str) or not identifier or identifier in selected
                or not _integer(start, 0, MAX_SAFE_INTEGER) or not _integer(end, start + 1, MAX_SAFE_INTEGER)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Invalid or duplicate selected Note interval.")
        selected[identifier] = int(start), int(end)
    groups = parse_json(source, require_number_round_trip=True)
    if not isinstance(groups, list):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a Note split array.")
    seen: set[str] = set()
    result = []
    for row in groups:
        if (not isinstance(row, dict) or row.keys() != {"noteId", "strokes"}
                or not isinstance(row["noteId"], str) or not isinstance(row["strokes"], list) or row["noteId"] in seen):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or duplicate Note split group.")
        identifier = row["noteId"]
        if identifier not in selected:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Note split is outside the selection.")
        seen.add(identifier)
        cursor, limit = selected[identifier]
        strokes = []
        for stroke in row["strokes"]:
            if not isinstance(stroke, dict) or stroke.keys() != {"startTick", "endTick", "velocity"}:
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid Note split stroke.")
            start, end, velocity = stroke["startTick"], stroke["endTick"], stroke["velocity"]
            if not (_integer(start, cursor, limit - 1) and _integer(end, start + 1, limit) and _integer(velocity, 1, 127)):
                raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or overlapping Note split stroke.")
            cursor = int(end)
            strokes.append({"startTick": int(start), "endTick": cursor, "velocity": int(velocity)})
        result.append({"noteId": identifier, "strokes": tuple(strokes)})
    return tuple(result)
