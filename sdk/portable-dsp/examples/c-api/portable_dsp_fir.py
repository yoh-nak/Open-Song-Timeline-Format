# SPDX-License-Identifier: MIT
"""Apply a fixed FIR kernel through the standalone Portable DSP C ABI."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream


class Fir(PreparedPlanarStream):
    """Own one prepared FIR with a shared kernel and per-channel input history."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels, coefficients):
        values = tuple(coefficients)
        if not values:
            raise ValueError("Expected at least one FIR coefficient.")
        kernel = (ctypes.c_double * len(values))(*values)
        super().__init__(library_path, name="FIR", symbol="fir", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=((ctypes.POINTER(ctypes.c_double), kernel), (ctypes.c_size_t, len(values))))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with Fir(sys.argv[1], sample_rate_hz=48000, max_block_frames=2, channels=1,
             coefficients=(0.5, 0.25, -0.125)) as fir:
        impulse = array("f", [1])
        tail = array("f", [0, 0])
        fir.process(impulse)
        fir.process(tail)
        print([*impulse, *tail])
