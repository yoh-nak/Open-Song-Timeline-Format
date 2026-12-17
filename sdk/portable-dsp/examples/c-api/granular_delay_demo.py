# SPDX-License-Identifier: MIT
"""Compare fixed, scattered and reversed delay on one plucked phrase."""

from pathlib import Path
import sys

from drive_demo import samples, write
from portable_dsp_granular_delay_wav import render
from wah_demo import phrase


def measure(folder):
    src = folder / "impulse.wav"
    write(src, [0]*1200 + [.5], width=3)
    peaks = {}
    for reverse in (False, True):
        dst = folder / f"impulse-{reverse}.wav"
        render(src, dst, scatter_ms=0, reverse=reverse, mix=1)
        peaks[reverse] = [(i, x) for i, x in enumerate(samples(dst)) if x]
    return peaks


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True)
    src = folder / "dry.wav"
    write(src, phrase(), width=3)
    for name, scatter, reverse in (("fixed", 0, False), ("scatter", 140, False), ("reverse", 140, True)):
        print(render(src, folder / (name + ".wav"), scatter_ms=scatter, reverse=reverse, seed=42, mix=.65))
    print("Impulse positions and amplitudes", measure(folder))
