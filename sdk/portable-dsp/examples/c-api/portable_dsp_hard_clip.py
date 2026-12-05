# SPDX-License-Identifier: MIT
"""Apply independent Portable DSP hard clipping through Python ctypes."""

from array import array
from pathlib import Path
import sys

from portable_dsp_native import StatelessSaturation


class HardClip(StatelessSaturation):
    """Clip a caller-owned Float32 buffer and mix it with the dry input."""

    def __init__(self, library_path):
        super().__init__(library_path, symbol="portable_dsp_c_process_hard_clip", name="hard clip")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {Path(sys.argv[0]).name} SHARED_LIBRARY")
    clip = HardClip(sys.argv[1])
    samples = array("f", [-1, 1, -.25, .25, -.125, .125])
    clip.apply(samples, drive=2, ceiling=.5, mix=.5)
    print(list(samples))
