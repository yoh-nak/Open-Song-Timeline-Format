# SPDX-License-Identifier: MIT
"""Run a low-pass and lookahead limiter on separate stereo buffers."""

import argparse
from array import array
from contextlib import contextmanager
import json
from math import isfinite

from portable_dsp_low_pass import OnePoleLowPass
from portable_dsp_native import positive_size
from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter


DEFAULT_LOOKAHEAD_FRAMES = 2
DEFAULT_MAX_HISTORY_BYTES = 1024


@contextmanager
def prepare_planar_chain(library_path, *, sample_rate_hz, max_block_frames, channels, ceiling_db=0,
                         lookahead_frames=DEFAULT_LOOKAHEAD_FRAMES, max_history_bytes=DEFAULT_MAX_HISTORY_BYTES):
    stream = {"sample_rate_hz": sample_rate_hz, "max_block_frames": max_block_frames, "channels": channels}
    with OnePoleLowPass(library_path, cutoff_hz=sample_rate_hz / 4, **stream) as low_pass, LookaheadSamplePeakLimiter(
        library_path, ceiling_db=ceiling_db, lookahead_frames=lookahead_frames, max_history_bytes=max_history_bytes,
        release_frames=3, **stream,
    ) as limiter:
        if not (low_pass.supports_planar and limiter.supports_planar and limiter.supports_planar_drain):
            raise RuntimeError("This example requires planar low-pass, limiting and tail draining.")
        yield low_pass, limiter


def render_planar_chain(library_path, left, right, *, block_frames=4):
    """Return a 48 kHz stereo clip with the limiter's startup latency removed."""
    block_frames = positive_size(block_frames)
    rendered_left, rendered_right = array("f", left), array("f", right)
    if len(rendered_left) != len(rendered_right):
        raise ValueError("The stereo channels must have the same number of frames.")
    if not all(isfinite(sample) for plane in (rendered_left, rendered_right) for sample in plane):
        raise ValueError("The input channels must contain finite Float32 samples.")

    with prepare_planar_chain(library_path, sample_rate_hz=48000, max_block_frames=block_frames, channels=2) as (
        low_pass, limiter,
    ):
        latency_frames = limiter.latency_frames

        with memoryview(rendered_left) as left_view, memoryview(rendered_right) as right_view:
            for start in range(0, len(left_view), block_frames):
                end = start + block_frames
                with left_view[start:end] as left_block, right_view[start:end] as right_block:
                    planes = (left_block, right_block)
                    low_pass.process_planar(planes)
                    limiter.process_planar(planes)

        # Only the limiter has a fixed pending tail. Its drain already holds filtered audio.
        tail_capacity = min(block_frames, latency_frames)
        tail_left, tail_right = array("f", [0]) * tail_capacity, array("f", [0]) * tail_capacity
        while written := limiter.drain_planar((tail_left, tail_right)):
            rendered_left.extend(tail_left[:written])
            rendered_right.extend(tail_right[:written])
        del rendered_left[:latency_frames]
        del rendered_right[:latency_frames]
    return rendered_left, rendered_right


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library_path")
    parser.add_argument("--block-frames", type=int, default=4)
    args = parser.parse_args()
    left, right = render_planar_chain(
        args.library_path, (0, .5, 4, -4, .25, 0, 0), (.25, -.25, 0, 1, -.5, 0, 0),
        block_frames=args.block_frames,
    )
    peak = max(abs(sample) for plane in (left, right) for sample in plane)
    print(json.dumps({"sampleRateHz": 48000, "frames": len(left), "peakLinear": peak,
                      "left": list(left), "right": list(right)}))


if __name__ == "__main__":
    main()
