# SPDX-License-Identifier: MIT
"""Call the Portable DSP one-pole low-pass from an independent Python application."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream


class OnePoleLowPass(PreparedPlanarStream):
    """Own one prepared low-pass stream for interleaved or planar Float32 blocks."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels, cutoff_hz):
        super().__init__(library_path, name="low-pass", symbol="low_pass", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=((ctypes.c_double, cutoff_hz),))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with OnePoleLowPass(sys.argv[1], sample_rate_hz=48000, max_block_frames=2, channels=2, cutoff_hz=12000) as low_pass:
        for block in (array("f", [1, 0]), array("f", [0, 0, 0, 0])):
            low_pass.process(block)
            print([round(value, 6) for value in block])
