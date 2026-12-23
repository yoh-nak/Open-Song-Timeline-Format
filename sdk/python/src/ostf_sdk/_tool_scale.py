"""Draft harmony scale additions for a host-owned score tick range."""

import json
import re
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._core import CoreInspection, _inspect_core_value
from ._json import _append_validated_array_members, parse_json

@dataclass(frozen=True, slots=True)
class DraftCoreScaleOutput:
    original: ByteSequence
    output: ByteSequence
    inspection: CoreInspection


@dataclass(frozen=True, slots=True)
class DraftScaleContext:
    original: ByteSequence
    ppq: int
    start_tick: int
    end_tick: int
    chords: tuple[dict, ...]
    scales: tuple[dict, ...]


def _overlapping(rows, kind, start_tick, end_tick):
    ids = set()
    result = []
    for row in rows:
        placement = row if isinstance(row, dict) else {}
        identifier, start, duration = (placement.get(key) for key in ("id", "start", "duration"))
        if (not isinstance(identifier, str) or not identifier or identifier in ids
                or not _integer(start, 0, MAX_SAFE_INTEGER) or not _integer(duration, 1, MAX_SAFE_INTEGER - start)):
            raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid or ambiguous {kind} placement.")
        ids.add(identifier)
        if start < end_tick and start_tick < start + duration:
            result.append(row)
    return tuple(result)


def _check_fresh_scale_ids(root, additions):
    # Reserve Core IDs and references without interpreting opaque extension payloads.
    proposed = {row["id"] for row in additions}
    pending = [root]
    while pending:
        value = pending.pop()
        if isinstance(value, dict):
            if isinstance(value.get("id"), str) and value["id"] in proposed:
                raise SdkError("SDK.INVALID_STRUCTURE", "Scale ID already used in the Score.")
            pending.extend(child for key, child in value.items()
                           if key != "extensions" and isinstance(child, (dict, list)))
        elif isinstance(value, list):
            pending.extend(child for child in value if isinstance(child, (dict, list)))


def read_draft_scale_context(source: bytes, max_byte_length: int, start_tick: int, end_tick: int) -> DraftScaleContext:
    """Read intersecting Core harmony placements in their authored order."""
    if not (_integer(start_tick, 0, MAX_SAFE_INTEGER) and _integer(end_tick, start_tick + 1, MAX_SAFE_INTEGER)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty score tick range.")
    original = ByteSequence.capture(source, max_byte_length)
    value = parse_json(original.copy_bytes())
    version = value.get("version") if isinstance(value, dict) else None
    if version not in ("5.4.0", "6.0.0-draft.1", "6.0.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0, 6.0.0-draft.1 or 6.0.0.")
    inspection = _inspect_core_value(original, value, version)

    harmony = value["harmony"]
    return DraftScaleContext(original, inspection.ppq, start_tick, end_tick,
                             _overlapping(harmony["chords"], "Chord", start_tick, end_tick),
                             _overlapping(harmony["scales"], "Scale", start_tick, end_tick))


def encode_draft_scale_context(context: DraftScaleContext) -> bytes:
    """Encode only the public revision 1 request fields for IScaleProposal."""
    payload = json.dumps({
        "ppq": context.ppq, "startTick": context.start_tick, "endTick": context.end_tick,
        "chords": context.chords, "scales": context.scales,
    }, ensure_ascii=False, separators=(",", ":")).encode("utf-8", errors="backslashreplace")
    if len(payload) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "Scale context exceeds 65536 bytes.")
    return payload


def write_draft_core_scale_additions(
    source: bytes, expected_identity: ArtifactIdentity, max_byte_length: int,
    start_tick: int, end_tick: int, proposal: bytes,
) -> DraftCoreScaleOutput:
    """Build a standalone Score with only the selected Scale array extended."""
    original = ByteSequence.capture(source, max_byte_length)
    if original.identify() != expected_identity:
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes changed since the Scale selection.")
    data = original.copy_bytes()
    value = parse_json(data)
    version = value.get("version") if isinstance(value, dict) else None
    if version not in ("5.4.0", "6.0.0-draft.1", "6.0.0"):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Core 5.4.0, 6.0.0-draft.1 or 6.0.0.")
    _inspect_core_value(original, value, version)
    harmony = value.get("harmony")
    existing = harmony.get("scales") if isinstance(harmony, dict) else None
    if not isinstance(existing, list) or any(not isinstance(row, dict) or not isinstance(row.get("id"), str) for row in existing):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected existing Scale placements.")
    additions = _check_scale_placements(parse_draft_scale_additions(proposal, start_tick, end_tick), existing)
    _overlapping(harmony["chords"], "Chord", start_tick, end_tick)
    _check_fresh_scale_ids(value, additions)
    output = _append_validated_array_members(data, ("harmony", "scales"), additions, max_byte_length)
    return DraftCoreScaleOutput(original, output, _inspect_core_value(output, parse_json(output.copy_bytes()), version))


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
    return _check_scale_placements(parse_draft_scale_additions(source, start_tick, end_tick), existing)


def _check_scale_placements(additions, existing):
    if not isinstance(existing, Sequence) or isinstance(existing, (str, bytes, bytearray)):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected existing Scale placements.")
    existing_ids: set[str] = set()
    for row in existing:
        identifier = row.get("id") if isinstance(row, Mapping) else None
        if not isinstance(identifier, str) or not identifier or identifier in existing_ids:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid or ambiguous existing Scale ID.")
        existing_ids.add(identifier)
    placements = [(row, False) for row in existing] + [(row, True) for row in additions]
    for row, added in placements:
        start, duration = row.get("start"), row.get("duration")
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
    additions = []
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
        additions.append({"id": identifier, "start": int(start), "duration": int(duration),
                          "tonic": {"step": tonic["step"], "alter": int(tonic["alter"])},
                          "intervals": [int(value) for value in intervals]})
    return tuple(additions)
