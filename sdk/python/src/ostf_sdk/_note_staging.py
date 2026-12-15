"""Scoped, byte-preserving insertion into an empty standalone Core Clip."""

from collections.abc import Sequence
from dataclasses import dataclass
import re

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError
from ._json import _append_validated_array_members, parse_json
from ._validation import read_core_note_window


@dataclass(frozen=True, slots=True)
class CoreNotePlacement:
    """A pitched Note with caller-assigned ID and integer Source Tick boundaries."""

    id: str
    start_tick: int
    end_tick_exclusive: int
    pitch: int


def stage_core_note_placements(
    source: bytes | bytearray, notes: Sequence[CoreNotePlacement], *, track_id: str, clip_id: str,
    expected_sha256: str, max_input_bytes: int, max_checks: int,
) -> ByteSequence:
    """Stage up to 64 nonoverlapping pitched Notes in one empty enabled melodic Clip."""
    if (not isinstance(notes, Sequence) or not 1 <= len(notes) <= 64
            or not isinstance(track_id, str) or not track_id or not isinstance(clip_id, str) or not clip_id
            or not isinstance(expected_sha256, str) or not re.fullmatch(r"[0-9a-f]{64}", expected_sha256)):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a note batch, Track and Clip IDs, and a reviewed Core SHA-256.")
    requested = tuple(notes)
    original = ByteSequence.capture(source, max_input_bytes)
    if original.identify().sha256 != expected_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "Core bytes differ from the reviewed score.")
    data = original.copy_bytes()
    read_core_note_window(data, 0, 0, max_input_bytes, max_checks, track_id, clip_id)
    score = parse_json(data)
    track_index, track = next((i, row) for i, row in enumerate(score["tracks"]) if row["id"] == track_id)
    clip_index, clip = next((i, row) for i, row in enumerate(track["clips"]) if row["id"] == clip_id)
    if (track.get("trackType") != "melodic" or track.get("enabled") is False or clip.get("enabled") is False
            or clip["notes"] != [] or any(group.get("trackId") == track_id for group in score.get("takeGroups", []))):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected an enabled, empty Clip in an enabled melodic Track without Take Groups.")
    clip_start = int(clip["start"])
    clip_end = clip_start + int(clip["duration"])
    song_end = score["timeline"].get("duration", MAX_SAFE_INTEGER)
    if type(song_end) not in (int, float) or not 0 <= song_end <= MAX_SAFE_INTEGER or int(song_end) != song_end:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid timeline duration.")
    limit = min(clip_end, int(song_end))
    ids = {note["id"] for owner in score["tracks"] for row in owner.get("clips", []) for note in row["notes"]}
    occupied = sorted((int(row["start"] + note["start"]), int(row["start"] + note["start"]) + int(note["duration"]))
                      for row in track["clips"] for note in row["notes"])
    existing = 0
    previous_end = clip_start
    additions = []
    for note in requested:
        if (not isinstance(note, CoreNotePlacement) or not isinstance(note.id, str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", note.id, re.ASCII)
                or type(note.pitch) is not int or not 0 <= note.pitch <= 127
                or type(note.start_tick) is not int or type(note.end_tick_exclusive) is not int
                or not previous_end <= note.start_tick < note.end_tick_exclusive <= limit):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected ordered, disjoint Notes within the selected Clip and score.")
        if note.id in ids:
            raise SdkError("SDK.INVALID_ARGUMENT", "A candidate Note ID is already in use.")
        while existing < len(occupied) and occupied[existing][0] < note.end_tick_exclusive:
            if occupied[existing][1] > note.start_tick:
                raise SdkError("SDK.INVALID_ARGUMENT", "A candidate overlaps a saved Note on the target Track.")
            existing += 1
        ids.add(note.id)
        previous_end = note.end_tick_exclusive
        additions.append({"id": note.id, "start": note.start_tick - clip_start,
                          "duration": note.end_tick_exclusive - note.start_tick, "pitch": note.pitch})
    output = _append_validated_array_members(data, ("tracks", track_index, "clips", clip_index, "notes"),
                                             additions, max_input_bytes)
    read_core_note_window(output.copy_bytes(), clip_start, clip_end, max_input_bytes, max_checks, track_id, clip_id)
    return output
