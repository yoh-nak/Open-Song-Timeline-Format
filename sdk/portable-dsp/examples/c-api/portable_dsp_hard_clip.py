# SPDX-License-Identifier: MIT
"""Apply independent Portable DSP hard clipping through Python ctypes."""

from array import array
import ctypes
from pathlib import Path
import sys

from portable_dsp_native import float_storage, load_library


class HardClip:
    """Clip a caller-owned Float32 buffer and mix it with the dry input."""

    def __init__(self, library_path):
        self._library = load_library(library_path)
        try:
            self._process = self._library.portable_dsp_c_process_hard_clip
        except AttributeError as error:
            raise RuntimeError("The loaded Portable DSP library does not expose the hard clip API.") from error
        self._process.argtypes = [ctypes.POINTER(ctypes.c_float), ctypes.c_size_t,
                                  ctypes.c_float, ctypes.c_float, ctypes.c_float]
        self._process.restype = ctypes.c_int32

    def apply(self, samples, *, drive=1, ceiling=1, mix=1):
        """Change writable contiguous Float32 samples in place."""
        count, storage = float_storage(samples)
        status = self._process(storage, count, drive, ceiling, mix)
        if status == 1:
            raise ValueError("Expected finite samples, drive in [0, 64], ceiling in (0, 16] and mix in [0, 1].")
        if status != 0:
            raise RuntimeError(f"Unexpected Portable DSP status {status}.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    clip = HardClip(sys.argv[1])
    samples = array("f", [-1, 1, -.25, .25, -.125, .125])
    clip.apply(samples, drive=2, ceiling=.5, mix=.5)
    print(list(samples))
