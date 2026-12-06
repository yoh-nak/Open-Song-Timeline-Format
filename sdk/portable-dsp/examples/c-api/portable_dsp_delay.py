# SPDX-License-Identifier: MIT
"""Own one Portable DSP fixed delay from Python using only the standard library."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream, positive_size


class FixedDelay(PreparedPlanarStream):
    """Own one stream. Use a context manager or explicitly close the handle."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels, delay_frames):
        super().__init__(library_path, name="delay", symbol="delay", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=((ctypes.c_size_t, positive_size(delay_frames)),))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with FixedDelay(sys.argv[1], sample_rate_hz=48000, max_block_frames=3, channels=2, delay_frames=2) as delay:
        for block in (array("f", [1, -1]), array("f", [2, -2, 3, -3, 4, -4])):
            delay.process(block)
            print(list(block))
