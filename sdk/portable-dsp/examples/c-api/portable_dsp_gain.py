# SPDX-License-Identifier: MIT
"""Call the standalone Portable DSP gain C ABI with the Python standard library."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import ABI_VERSION, float_storage, load_library


class FixedGain:
    """Load a specific shared library and scale caller-owned Float32 samples."""

    def __init__(self, library_path):
        self._library = load_library(library_path)
        self._process = self._library.portable_dsp_c_process_gain
        self._process.argtypes = [ctypes.POINTER(ctypes.c_float), ctypes.c_size_t, ctypes.c_float]
        self._process.restype = ctypes.c_int32

    def apply(self, samples, linear_gain):
        """Apply gain in place to a writable, aligned, contiguous 1-D Float32 buffer."""
        count, storage = float_storage(samples)
        status = self._process(storage, count, ctypes.c_float(linear_gain))
        if status == 1:
            raise ValueError("Expected a finite Float32 gain.")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    gain = FixedGain(sys.argv[1])
    samples = array("f", [0.5, -0.5, 1, -0.25])
    gain.apply(samples, 0.5)
    print(list(samples))
