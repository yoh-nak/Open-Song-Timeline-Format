"""Stage value changes to existing MIDI events in a reviewed Core selection."""

from collections.abc import Mapping, Sequence
import re

from . import ByteSequence, SdkError
from ._json import _array_item_token, _array_value_tokens, _object_field_token, parse_json
from ._validation import _MIDI_DATA_RANGES, read_core_midi_event_window


_VALUE_FIELDS = {
    "controlChange": "value",
    "programChange": "program",
    "pitchBend": "value14",
    "channelPressure": "value",
    "polyPressure": "value",
}


def stage_core_midi_event_values(
    source: bytes | bytearray, changes: Mapping[str, tuple[int, int]], *,
    track_id: str, clip_id: str, start_tick: int, end_tick: int,
    selected_event_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int,
) -> ByteSequence:
    """Stage MIDI value changes as event ID to (before, after) pairs within a reviewed selection."""
    if (not isinstance(expected_sha256, str) or not re.fullmatch(r"[0-9a-f]{64}", expected_sha256)
            or not isinstance(selected_event_ids, Sequence) or isinstance(selected_event_ids, (str, bytes))
            or not 1 <= len(selected_event_ids) <= 1024
            or any(not isinstance(key, str) or not key for key in selected_event_ids)
            or not isinstance(changes, Mapping) or not 1 <= len(changes) <= 1024):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a reviewed Core digest, selected event IDs and value changes.")
    selected = set(selected_event_ids)
    if len(selected) != len(selected_event_ids) or changes.keys() - selected:
        raise SdkError("SDK.INVALID_ARGUMENT", "Duplicate selected MIDI event or change outside the selection.")

    original = ByteSequence.capture(source, max_input_bytes)
    if original.identify().sha256 != expected_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes differ from the reviewed score.")
    data = original.copy_bytes()
    points = read_core_midi_event_window(data, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)
    by_id = {point.id: point for point in points}
    if selected - by_id.keys():
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "A selected MIDI event is absent from the reviewed range.")

    score = parse_json(data)
    track_index, track = next((i, row) for i, row in enumerate(score["tracks"]) if row["id"] == track_id)
    clip_index, clip = next((i, row) for i, row in enumerate(track["clips"]) if row["id"] == clip_id)
    indices = {row["id"]: i for i, row in enumerate(clip["midiEvents"])}
    replacements: dict[int, tuple[str, int]] = {}
    for event_id, pair in changes.items():
        point = by_id[event_id]
        index = indices[event_id]
        pointer = f"/tracks/{track_index}/clips/{clip_index}/midiEvents/{index}"
        if point.type not in _VALUE_FIELDS:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "This MIDI event kind has no editable value in this operation.",
                           pointer=pointer)
        field = _VALUE_FIELDS[point.type]
        low, high = _MIDI_DATA_RANGES[point.type][field]
        pointer += "/" + field
        if (not isinstance(pair, tuple) or len(pair) != 2
                or any(type(value) is not int or not low <= value <= high for value in pair)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected two integers in the MIDI value range.", pointer=pointer)
        before, after = pair
        if getattr(point, field) != before:
            raise SdkError("SDK.STALE_ARTIFACT", "The saved MIDI value differs from the proposal.", pointer=pointer)
        if before != after:
            replacements[index] = field, after
    if not replacements:
        return original

    extensions = score.get("extensions")
    if isinstance(extensions, dict):
        for namespace, extension in extensions.items():
            if isinstance(extension, dict) and extension.get("status") == "current":
                dependencies = extension.get("dependencies")
                if not isinstance(dependencies, dict) or dependencies.get("scope") != "none":
                    key = namespace.replace("~", "~0").replace("/", "~1")
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", "MIDI edit requires review of this Core extension.",
                                   pointer=f"/extensions/{key}")

    decoded = data.decode("utf-8")
    track_token = _array_item_token(decoded, _object_field_token(decoded, 0, "tracks"), track_index)
    clip_token = _array_item_token(decoded, _object_field_token(decoded, track_token.start(), "clips"), clip_index)
    opening = _object_field_token(decoded, clip_token.start(), "midiEvents")
    fragments = []
    cursor = 0
    for index, item in enumerate(_array_value_tokens(decoded, opening)):
        if index in replacements:
            field, value = replacements[index]
            token = _object_field_token(decoded, item.start(), field)
            fragments.extend((decoded[cursor:token.start()], str(value)))
            cursor = token.end()
    fragments.append(decoded[cursor:])
    return ByteSequence.capture("".join(fragments).encode("utf-8"), max_input_bytes)
