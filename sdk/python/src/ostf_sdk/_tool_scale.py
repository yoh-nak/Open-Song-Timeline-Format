"""Draft Scale Editor additions for a host-owned score tick range."""

import re
from collections.abc import Mapping, Sequence

from . import MAX_SAFE_INTEGER, SdkError
from ._json import parse_json


def _integer(value, low, high):
    return type(value) in (int, float) and low <= value <= high and value == int(value)


def stage_draft_scale_additions(
    source: bytes, start_tick: int, end_tick: int, expected_revision: int, current_revision: int,
    existing: Sequence[Mapping[str, object]],
) -> tuple[dict, ...]:
    """Stage additions against the host's current revision and existing Scale placements."""
    if not all(_integer(value, 0, MAX_SAFE_INTEGER) for value in (expected_revision, current_revision)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected nonnegative safe revisions.")
    if expected_revision != current_revision:
        raise SdkError("SDK.STALE_ARTIFACT", "Scale selection revision changed.")
    additions = parse_draft_scale_additions(source, start_tick, end_tick)
    existing_ids = {row["id"] for row in existing}
    placements = [(row, False) for row in existing] + [(row, True) for row in additions]
    for row, added in placements:
        start, duration = row["start"], row["duration"]
        if not _integer(start, 0, MAX_SAFE_INTEGER) or not _integer(duration, 1, MAX_SAFE_INTEGER - start):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid existing Scale placement.")
        if added and row["id"] in existing_ids:
            raise SdkError("SDK.INVALID_STRUCTURE", "Scale ID already exists.")
    existing_end = addition_end = 0
    for row, added in sorted(placements, key=lambda entry: entry[0]["start"]):
        start = row["start"]
        if start < addition_end or (added and start < existing_end):
            raise SdkError("SDK.INVALID_STRUCTURE", "Scale addition overlaps another Scale.")
        end = start + row["duration"]
        if added:
            addition_end = end
        else:
            existing_end = max(existing_end, end)
    return additions


def parse_draft_scale_additions(source: bytes, start_tick: int, end_tick: int) -> tuple[dict, ...]:
    """Validate a bounded add-only payload before host staging."""
    if not (_integer(start_tick, 0, MAX_SAFE_INTEGER) and _integer(end_tick, start_tick + 1, MAX_SAFE_INTEGER)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty score tick range.")
    if len(source) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "Scale proposal exceeds 65536 bytes.")
    rows = parse_json(source, require_number_round_trip=True)
    if not isinstance(rows, list) or not rows:
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected scale additions.")
    ids: set[str] = set()
    for row in rows:
        if not isinstance(row, dict) or row.keys() != {"id", "start", "duration", "tonic", "intervals"}:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid scale addition.")
        identifier, start, duration, tonic, intervals = (row[key] for key in ("id", "start", "duration", "tonic", "intervals"))
        if (not isinstance(identifier, str) or re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", identifier) is None or identifier in ids
                or not _integer(start, start_tick, end_tick - 1) or not _integer(duration, 1, end_tick - start)
                or not isinstance(tonic, dict) or tonic.keys() != {"step", "alter"}
                or tonic["step"] not in ("A", "B", "C", "D", "E", "F", "G") or not _integer(tonic["alter"], -2, 2)
                or not isinstance(intervals, list) or not all(_integer(value, 0, 11) for value in intervals)
                or 0 not in intervals or len(set(intervals)) != len(intervals)):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid scale addition or write range.")
        ids.add(identifier)
    return tuple(rows)
