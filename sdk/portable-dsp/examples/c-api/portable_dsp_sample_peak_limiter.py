# SPDX-License-Identifier: MIT
"""Use zero-lookahead sample-peak limiting from standalone Python."""

from array import array
import ctypes
import operator
from pathlib import Path
import sys

from portable_dsp_native import PreparedStream


class SamplePeakLimiter(PreparedStream):
    """Own a linked limiter for writable interleaved native Float32 blocks."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels,
                 ceiling_db=0, release_frames=0):
        release_frames = operator.index(release_frames)
        if not 0 <= release_frames <= 16777216:
            raise ValueError("Release must be between 0 and 16777216 frames.")
        super().__init__(
            library_path, name="sample-peak limiter", symbol="sample_peak_limiter",
            sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames, channels=channels,
            settings=((ctypes.c_double, ceiling_db), (ctypes.c_size_t, release_frames)),
        )


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with SamplePeakLimiter(sys.argv[1], sample_rate_hz=48000, max_block_frames=2,
                           channels=2, release_frames=2) as limiter:
        samples = array("f", [2, -4, 0.25, -0.5])
        limiter.process(samples)
        print(list(samples))
