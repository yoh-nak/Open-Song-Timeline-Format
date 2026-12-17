# SPDX-License-Identifier: MIT
"""Render eight drum hits and measure the onset and decay separately."""

import math
from pathlib import Path
import random
import sys

from drive_demo import samples, write
from portable_dsp_transient_wav import render


def drums():
    rng = random.Random(417)
    for hz in (58, 110, 182, 92, 58, 72, 182, 110):
        for i in range(24000):
            t = i / 48000
            phase = math.tau * hz * (t + .012 * (1 - math.exp(-90*t)))
            body = .24 * math.sin(phase) * math.exp(-15*t)
            noise = rng.uniform(-1, 1) * (.14 * math.exp(-350*t) + .08 * math.exp(-23*t))
            yield (body + noise) * min(1, (24000-i)/480)


def levels(path):
    data = samples(path)
    result = []
    for start, end in ((0, 10), (120, 220)):
        region = [x for i in range(0, len(data), 24000) for x in data[i+48*start:i+48*end]]
        result.append(10 * math.log10(math.fsum(x*x for x in region) / len(region)))
    return result


def demo(folder):
    folder.mkdir(parents=True)
    source = folder / "dry.wav"
    write(source, drums(), width=3)
    dry = levels(source)
    print("dry RMS dBFS", dry)
    for name, attack, sustain in (("punch", 6, 0), ("short", 0, -9), ("soft-long", -6, 6)):
        path = folder / (name + ".wav")
        render(source, path, attack_db=attack, sustain_db=sustain)
        print(name, "onset / decay dB", [a-b for a, b in zip(levels(path), dry)])


if __name__ == "__main__":
    demo(Path(sys.argv[1]))
