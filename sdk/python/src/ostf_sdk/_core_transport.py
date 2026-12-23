"""Host-independent transport planning on the playback frame clock."""

from dataclasses import dataclass

from . import MAX_SAFE_INTEGER, SdkError


@dataclass(frozen=True, slots=True)
class TransportBlock:
    """Playback spans (start frame, frame count), then silence and the next state."""

    spans: tuple[tuple[int, int], ...]
    silence_frames: int
    next_frame: int
    playing: bool


def plan_transport_block(
    position_frame: int, total_frames: int, block_frames: int, *,
    playing: bool, loop: tuple[int, int] | None = None, max_spans: int,
) -> TransportBlock:
    """Plan a finite block starting at a host-selected playback frame."""
    if (any(type(v) is not int or not 0 <= v <= MAX_SAFE_INTEGER
            for v in (position_frame, total_frames, block_frames))
            or position_frame > total_frames or type(playing) is not bool
            or type(max_spans) is not int or not 1 <= max_spans <= 4096):
        raise SdkError("SDK.INVALID_ARGUMENT", "Invalid transport frame, playback state or span budget.")
    if loop is not None and (not isinstance(loop, tuple) or len(loop) != 2
                             or any(type(v) is not int for v in loop)
                             or not 0 <= loop[0] < loop[1] <= total_frames):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty half-open loop within the playback range.",
                       pointer="/loop")

    if not playing or position_frame == total_frames:
        return TransportBlock((), block_frames, position_frame, False)

    # An explicit seek to or beyond the loop end bypasses the loop. Arriving
    # at that boundary through playback always wraps, even at a block end.
    active_loop = loop is not None and position_frame < loop[1]
    end = loop[1] if active_loop else total_frames
    spans = []
    remaining = block_frames
    position = position_frame
    while remaining and position < end:
        if len(spans) == max_spans:
            raise SdkError("SDK.RESOURCE_LIMIT", "Transport block exceeds the requested span budget.",
                           pointer="/maxSpans")
        count = min(remaining, end - position)
        spans.append((position, count))
        position += count
        remaining -= count
        if active_loop and position == end:
            position = loop[0]
    return TransportBlock(tuple(spans), remaining, position, position < total_frames)
