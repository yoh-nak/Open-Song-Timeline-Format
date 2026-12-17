# SPDX-License-Identifier: MIT
"""Compare a normal hall, reverse hall and reverse shimmer on the same attacks."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from portable_dsp_shimmer_wav import render


def phrase():
    for hz in (220, 329.63, 293.66, 440):
        for i in range(60000):
            t = i/48000
            phase = math.tau*hz*t
            yield min(1, i/45)*math.exp(-11*t)*(.4*math.sin(phase) + .15*math.sin(3*phase))


def measure(helper, folder):
    src, dst = folder / "impulse.wav", folder / "before-hit.wav"
    write(src, [.5] + [0]*4799, width=3)
    info = render(helper, src, dst, reverse=True, shimmer=0, mix=1, decay_cs=150, pre_ms=25)
    left = samples(dst)[::2]
    hit = info["leadFrames"]
    levels = []
    for a, b in ((1000, 900), (500, 400), (125, 25)):
        region = left[hit-a*48:hit-b*48]
        levels.append(10*math.log10(math.fsum(x*x for x in region)/len(region)))
    return levels, hit-max(i for i, x in enumerate(left) if x)


if __name__ == "__main__":
    helper, name = sys.argv[1:]
    folder = Path(name)
    folder.mkdir(parents=True)
    src = folder / "dry.wav"
    write(src, phrase(), width=3)
    for name, reverse, amount in (("hall", False, 0), ("reverse", True, 0), ("rise", True, 65)):
        print(render(helper, src, folder / (name + ".wav"), reverse=reverse, shimmer=amount,
                     decay_cs=150, pre_ms=25, mix=.65))
    print("Pre-hit RMS dBFS and final gap in frames", measure(helper, folder))
