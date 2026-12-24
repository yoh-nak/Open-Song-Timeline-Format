"""Stage bounded, byte-preserving changes to direct Core Note gates."""

from collections.abc import Mapping, Sequence
import re

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._json import _remove_validated_array_member, _replace_validated_array_scalars, parse_json
from ._validation import _require_core_note_edit_extension_review, read_core_note_window


_SCORE = frozenset("format version ppq song timeline harmony tracks soundSlots lyrics resources document extensions".split())
_TRACK = frozenset("id name role instrument enabled clips trackType preferredView".split())
_CLIP = frozenset("id name start duration enabled notes".split())
_NOTE = frozenset("id start duration pitch pitchRole soundSlotId channel enabled velocity releaseVelocity probability velocityDeviation".split())


def _require_independent_notes(score):
    """Refuse document features whose references or timing this writer cannot update."""
    if score.keys() - _SCORE:
        field = min(score.keys() - _SCORE).replace("~", "~0").replace("/", "~1")
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "This Score field requires separate Note edit review.", pointer="/" + field)
    if any(value != [] for value in score["lyrics"].values()):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Note editing with saved lyrics requires separate review.", pointer="/lyrics")
    harmony = score["harmony"]
    if harmony.keys() - {"chords", "scales"} or harmony.get("scales", []) != []:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Note editing with saved scale targets requires separate review.", pointer="/harmony")
    for track_index, track in enumerate(score["tracks"]):
        track_path = f"/tracks/{track_index}"
        if track.keys() - _TRACK:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Track fields require separate Note edit review.", pointer=track_path)
        for clip_index, clip in enumerate(track["clips"]):
            clip_path = f"{track_path}/clips/{clip_index}"
            if clip.keys() - _CLIP:
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "Clip fields require separate Note edit review.", pointer=clip_path)
            for index, note in enumerate(clip["notes"]):
                if note.keys() - _NOTE:
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Note fields require separate edit review.",
                                   pointer=f"{clip_path}/notes/{index}")


def stage_core_note_edits(
    source: bytes | bytearray, changes: Mapping[str, tuple[int, int] | None], *,
    track_id: str, clip_id: str, selected_note_ids: Sequence[str], expected_sha256: str,
    max_input_bytes: int, max_checks: int,
) -> ByteSequence:
    """Stage selected Notes in one standalone Core Clip. A Source Tick pair replaces the gate, None deletes."""
    if (not isinstance(expected_sha256, str) or not re.fullmatch(r"[0-9a-f]{64}", expected_sha256)
            or not all(isinstance(key, str) and key for key in (track_id, clip_id))
            or not isinstance(selected_note_ids, Sequence) or isinstance(selected_note_ids, (str, bytes, bytearray))
            or not 1 <= len(selected_note_ids) <= 64
            or any(not isinstance(key, str) or not key for key in selected_note_ids)
            or not isinstance(changes, Mapping) or not 1 <= len(changes) <= 64):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a reviewed Core digest, selected Note IDs and gate changes.")
    selected = set(selected_note_ids)
    if len(selected) != len(selected_note_ids) or changes.keys() - selected:
        raise SdkError("SDK.INVALID_ARGUMENT", "Duplicate Note ID or change outside the selection.")
    original = ByteSequence.capture(source, max_input_bytes)
    if original.identify().sha256 != expected_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes differ from the reviewed score.")
    data = original.copy_bytes()
    read_core_note_window(data, 0, 0, max_input_bytes, max_checks, track_id, clip_id)
    score = parse_json(data)
    _require_independent_notes(score)
    track_index, track = next((index, row) for index, row in enumerate(score["tracks"]) if row["id"] == track_id)
    clip_index, clip = next((index, row) for index, row in enumerate(track["clips"]) if row["id"] == clip_id)
    path = ("tracks", track_index, "clips", clip_index, "notes")
    clip_start = int(clip["start"])
    score_end = score["timeline"].get("duration", MAX_SAFE_INTEGER)
    if type(score_end) not in (int, float) or not 0 <= score_end <= MAX_SAFE_INTEGER or int(score_end) != score_end:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid timeline duration.", pointer="/timeline/duration")
    limit = min(clip_start + int(clip["duration"]), int(score_end))
    notes = {note["id"]: (index, note) for index, note in enumerate(clip["notes"])}
    if selected - notes.keys():
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "A selected Note is absent from the reviewed Clip.")
    starts, durations, deleted, changed_ids = {}, {}, [], set()
    for identifier, gate in changes.items():
        index, note = notes[identifier]
        pointer = "/" + "/".join(map(str, (*path, index)))
        if "pitch" not in note:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected a direct pitched Note.", pointer=pointer)
        if gate is None:
            deleted.append(index)
            changed_ids.add(identifier)
            continue
        if (not isinstance(gate, tuple) or len(gate) != 2 or any(type(tick) is not int for tick in gate)
                or not clip_start <= gate[0] < gate[1] <= limit):
            raise SdkError("SDK.INVALID_ARGUMENT", "The proposed Note gate must fit in its Clip and score.", pointer=pointer)
        offset, length = gate[0] - clip_start, gate[1] - gate[0]
        if offset != note["start"]:
            starts[index] = offset
        if length != note["duration"]:
            durations[index] = length
        if index in starts or index in durations:
            changed_ids.add(identifier)
    _require_core_note_edit_extension_review(score, len(data), track_id, clip_id, changed_ids)
    if not changed_ids:
        return original
    output = original
    for field, edits in (("start", starts), ("duration", durations)):
        if edits:
            output = _replace_validated_array_scalars(output.copy_bytes(), path, field, edits, max_input_bytes)
    for index in sorted(deleted, reverse=True):
        output = _remove_validated_array_member(output.copy_bytes(), path, index, max_input_bytes)
    read_core_note_window(output.copy_bytes(), 0, 0, max_input_bytes, max_checks, track_id, clip_id)
    return output
