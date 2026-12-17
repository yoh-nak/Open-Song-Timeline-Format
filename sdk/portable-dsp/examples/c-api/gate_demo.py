# SPDX-License-Identifier: MIT
"""Compare note tails and gaps with deterministic background hiss."""

import math
from pathlib import Path
import random
import sys

from drive_demo import samples, write
from portable_dsp_gate_wav import render


def demo(folder):
    folder.mkdir(parents=True, exist_ok=False)
    rate = 48000
    rng = random.Random(731)
    data = []
    for note in (45, 52, 57, 55, 48, 52, 50, 45):
        hz = 440 * 2 ** ((note - 69) / 12)
        for i in range(rate):
            t = i / rate
            phase = 2 * math.pi * hz * t
            envelope = min(1, 500*t) * math.exp(-7*t) * min(1, max(0, (.65-t)*100))
            data.append(envelope * (.36*math.sin(phase) + .09*math.sin(2*phase)) + rng.uniform(-.012, .012))
    source = folder / "dry.wav"
    write(source, data, rate, width=3)
    for mode in ("dry", "gate", "expander"):
        path = folder / (mode + ".wav")
        if mode != "dry":
            render(source, path, mode=mode)
        audio = samples(path)
        levels = []
        for start, end in ((50, 150), (520, 620), (850, 950)):
            region = [x for n in range(0, len(audio), rate)
                      for x in audio[n+start*48:n+end*48]]
            levels.append(round(10 * math.log10(sum(x*x for x in region) / len(region)), 2))
        print(mode, "body / tail / gap RMS dBFS", *levels)


if __name__ == "__main__":
    demo(Path(sys.argv[1]))
