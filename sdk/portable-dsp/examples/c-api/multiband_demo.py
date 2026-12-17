# SPDX-License-Identifier: MIT
"""Audition a bass, keys and bright percussion loop and measure independent cuts."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_multiband_wav import render

NAMES = ("low", "mid", "high")
TONES = (100, 1000, 6000)
UNITY = (-24, 1, 5, 80)
CUT = (-24, 4, 5, 80)


def settings(active):
    return tuple(CUT if name in active else UNITY for name in NAMES)


def loop():
    for beat, bass in enumerate((110, 110, 130.81, 146.83, 98, 98, 82.41, 110)):
        for i in range(24000):
            t = i / 48000
            a = math.tau * t * bass
            env = min(1, i / 120, (24000 - i) / 1500)
            low = (0.36 if beat % 3 == 0 else 0.12) * math.sin(a) * math.exp(-3*t)
            mid = (0.17 if beat % 3 == 1 else 0.05) * (math.sin(5*a) + math.sin(6*a)) * math.exp(-4*t)
            tick = (i % 12000) / 48000
            high = (0.11 if beat % 3 == 2 else 0.045) * math.exp(-36*tick) * min(1, tick*2000)
            high *= sum(math.sin(math.tau * f * tick) for f in (4721, 6211, 8521))
            yield env * (low + mid + high)


def measure(library, directory):
    source = directory / "tones.wav"
    write(source, (sum(0.25 * math.sin(math.tau * f * i / 48000) for f in TONES) for i in range(24000)))
    dry = samples(source)
    rows = []
    for band in NAMES:
        target = directory / (band + "-tones.wav")
        render(library, source, target, bands=settings([band]))
        wet = samples(target)
        row = [20 * math.log10(amplitude(wet, hz, 14400) / amplitude(dry, hz, 14400)) for hz in TONES]
        print(band, [round(value, 4) for value in row], "dB at", TONES, "Hz")
        rows.append(row)
    return rows


if __name__ == "__main__":
    library, folder = sys.argv[1:]
    directory = Path(folder)
    directory.mkdir()
    source = directory / "dry.wav"
    write(source, loop())
    for band in NAMES:
        render(library, source, directory / (band + ".wav"), bands=settings([band]))
    print(render(library, source, directory / "all.wav", bands=settings(NAMES)))
    measure(library, directory)
