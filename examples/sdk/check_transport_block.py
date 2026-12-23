# SPDX-License-Identifier: MIT
"""Compare the public playback-frame planner to a sample-by-sample host."""

from itertools import product
import sys
from pathlib import Path

if len(sys.argv) > 1:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))

from ostf_sdk import SdkError
from ostf_sdk.core import TransportBlock, plan_transport_block


def expected(position, length, count, playing, loop):
    reached = []
    wrap = loop if loop is not None and position < loop[1] else None
    for _ in range(count):
        if not playing or position == length:
            reached.append(None)
            continue
        reached.append(position)
        position += 1
        if wrap and position == wrap[1]:
            position = wrap[0]
    return reached, position, playing and position < length


def frames(block):
    return [frame for start, count in block.spans for frame in range(start, start + count)] + [None] * block.silence_frames


def main():
    if not __debug__:
        raise RuntimeError("Assertions are required")

    cases = 0
    for length in range(8):
        loops = [None] + [(a, b) for a in range(length) for b in range(a + 1, length + 1)]
        for position, count, playing, loop in product(range(length + 1), range(12), (False, True), loops):
            args = {"loop": loop, "max_spans": 32}
            block = plan_transport_block(position, length, count, playing=playing, **args)
            result = frames(block), block.next_frame, block.playing
            assert result == expected(position, length, count, playing, loop)

            first = plan_transport_block(position, length, count // 2, playing=playing, **args)
            second = plan_transport_block(first.next_frame, length, count - count // 2, playing=first.playing, **args)
            assert (frames(first) + frames(second), second.next_frame, second.playing) == result
            cases += 1

    # The same controlled block is played, stopped and restarted from an explicit seek.
    first = plan_transport_block(3, 20, 7, playing=True, loop=(4, 8), max_spans=4)
    assert first == TransportBlock(((3, 5), (4, 2)), 0, 6, True)
    assert plan_transport_block(first.next_frame, 20, 4, playing=False, loop=(4, 8), max_spans=4) == (
        TransportBlock((), 4, 6, False))
    assert plan_transport_block(8, 20, 2, playing=True, loop=(4, 8), max_spans=4) == (
        TransportBlock(((8, 2),), 0, 10, True))
    assert plan_transport_block(0, 2**53-1, 2**53-1, playing=True, max_spans=1) == (
        TransportBlock(((0, 2**53-1),), 0, 2**53-1, False))

    valid = dict(position_frame=0, total_frames=4, block_frames=3, playing=True, loop=(0, 1), max_spans=4)
    refusals = [
        ({"position_frame": 5}, "SDK.INVALID_ARGUMENT"),
        ({"total_frames": 2**53}, "SDK.INVALID_ARGUMENT"),
        ({"block_frames": -1}, "SDK.INVALID_ARGUMENT"),
        ({"playing": 1}, "SDK.INVALID_ARGUMENT"),
        ({"loop": (1, 1)}, "SDK.INVALID_ARGUMENT"),
        ({"loop": (0, 5)}, "SDK.INVALID_ARGUMENT"),
        ({"loop": (False, 1)}, "SDK.INVALID_ARGUMENT"),
        ({"max_spans": 0}, "SDK.INVALID_ARGUMENT"),
        ({"max_spans": 4097}, "SDK.INVALID_ARGUMENT"),
        ({"max_spans": 2}, "SDK.RESOURCE_LIMIT"),
    ]
    for patch, code in refusals:
        try:
            plan_transport_block(**{**valid, **patch})
        except SdkError as error:
            assert error.diagnostic.code == code
        else:
            raise AssertionError(f"Expected {code} for {patch}")
    print(f"{cases} transport cases including block partitions, 4 explicit checks and {len(refusals)} refusals")


if __name__ == "__main__":
    main()
