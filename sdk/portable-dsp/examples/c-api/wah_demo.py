# SPDX-License-Identifier: MIT
"""Compare up and down envelope sweeps on plucked notes and two simultaneous tones."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_wah_wav import render


def phrase():
    for note, strength in zip((45, 45, 52, 55, 45, 57, 55, 52, 48, 48, 55, 60, 50, 53, 52, 45),
                              (.4, 1, .7, 1, .5, 1, .6, .8, .4, 1, .7, 1, .5, .8, .6, 1)):
        hz = 440 * 2 ** ((note-69)/12)
        for i in range(18000):
            t = i / 48000
            phase = math.tau * hz * t
            env = min(1, i/120, (18000-i)/720) * math.exp(-9*t)
            yield strength * env * .22 * sum(math.sin(n*phase) / n**.65 for n in range(1, 25))


def measure(folder):
    src = folder / "probe.wav"
    write(src, ((.004 if i < 24000 else .32) * (math.sin(math.tau*i/120) + math.sin(math.tau*i/20))
                for i in range(48000)), width=3)
    dry = samples(src)
    results = {}
    for direction in ("up", "down"):
        dst = folder / ("probe-" + direction + ".wav")
        render(src, dst, direction=direction)
        wet = samples(dst)
        results[direction] = [20*math.log10(amplitude(wet, f, start) / amplitude(dry, f, start))
                              for start in (14400, 38400) for f in (400, 2400)]
    return results


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True)
    print("400 / 2400 Hz gain in dB, quiet then loud", measure(folder))
    src = folder / "dry.wav"
    write(src, phrase(), width=3)
    for direction in ("up", "down"):
        print(render(src, folder / (direction + ".wav"), direction=direction))
