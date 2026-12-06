# SPDX-License-Identifier: MIT
"""Use the standalone Portable DSP compressor from Python."""

from array import array
import ctypes
import operator
from pathlib import Path
import sys

from portable_dsp_native import PreparedPlanarStream


class _Settings(ctypes.Structure):
    _fields_ = [
        ("threshold_db", ctypes.c_double),
        ("ratio", ctypes.c_double),
        ("knee_db", ctypes.c_double),
        ("attack_frames", ctypes.c_size_t),
        ("release_frames", ctypes.c_size_t),
        ("makeup_db", ctypes.c_double),
    ]


class Compressor(PreparedPlanarStream):
    """Own a linked input-detector compressor for both Float32 layouts."""

    def __init__(self, library_path, *, sample_rate_hz, max_block_frames, channels,
                 threshold_db=0, ratio=1, knee_db=0, attack_frames=0, release_frames=0, makeup_db=0):
        attack_frames = operator.index(attack_frames)
        release_frames = operator.index(release_frames)
        if not (0 <= attack_frames <= 16777216 and 0 <= release_frames <= 16777216):
            raise ValueError("Attack and release must be between 0 and 16777216 frames.")
        settings = _Settings(threshold_db, ratio, knee_db, attack_frames, release_frames, makeup_db)
        super().__init__(library_path, name="compressor", symbol="compressor", sample_rate_hz=sample_rate_hz,
                         max_block_frames=max_block_frames, channels=channels,
                         settings=((ctypes.POINTER(_Settings), ctypes.byref(settings)),))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    with Compressor(sys.argv[1], sample_rate_hz=48000, max_block_frames=2, channels=2, ratio=2) as compressor:
        samples = array("f", [4, -2, 0.5, -2])
        compressor.process(samples)
        print(list(samples))
