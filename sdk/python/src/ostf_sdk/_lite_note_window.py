from dataclasses import dataclass

from . import SdkError, _require_count
from ._lite import expand_lite_bytes


@dataclass(frozen=True, slots=True)
class LiteWindowNote:
    id: str
    clip_id: str
    start_tick: int
    end_tick: int
    pitch: int
    velocity: int | None = None


def read_lite_note_window(
    source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_events: int,
) -> list[LiteWindowNote]:
    """Read full note gates intersecting [start_tick, end_tick) in 960-PPQ song coordinates."""
    _require_count(start_tick, "start_tick")
    _require_count(end_tick, "end_tick")
    if end_tick < start_tick:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an ordered, nonnegative source-tick window.")
    core = expand_lite_bytes(source, max_input_bytes, max_events).core
    result = []
    if start_tick == end_tick or not core["tracks"]:
        return result
    for clip in core["tracks"][0]["clips"]:
        if clip["start"] >= end_tick:
            break
        if clip["start"] + clip["duration"] <= start_tick:
            continue
        for note in clip["notes"]:
            start = clip["start"] + note["start"]
            end = start + note["duration"]
            if start < end_tick and end > start_tick:
                result.append(LiteWindowNote(note["id"], clip["id"], start, end, note["pitch"], note.get("velocity")))
    return result
