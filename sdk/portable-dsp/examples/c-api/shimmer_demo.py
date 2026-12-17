# SPDX-License-Identifier: MIT
"""Compare the same hall with and without an octave-up send."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_shimmer_wav import render


def phrase():
    for hz in (220, 329.63, 440, 554.37, 293.66, 440, 493.88, 659.25):
        for i in range(24000):
            t = i / 48000
            a = math.tau*hz*t
            env = min(1, t*120, (.5-t)*30)*math.exp(-7*t)
            yield env*(.32*math.sin(a) + .08*math.sin(3*a) + .03*math.sin(5*a))


def measure(helper, folder):
    src = folder / "probe.wav"
    write(src, (.15*math.sin(math.tau*i/120) for i in range(48000)), width=3)
    levels = {}
    for amount in (0, 100):
        dst = folder / f"probe-{amount}.wav"
        render(helper, src, dst, shimmer=amount, decay_cs=100, mix=1)
        left = samples(dst)[::2]
        levels[amount] = [amplitude(left, f, start) for start in (33600, 52800) for f in (400, 800)]
    return levels


if __name__ == "__main__":
    helper, name = sys.argv[1:]
    folder = Path(name)
    folder.mkdir(parents=True)
    print("400 / 800 Hz during input and tail", measure(helper, folder))
    src = folder / "dry.wav"
    write(src, phrase(), width=3)
    for name, amount in (("hall", 0), ("shimmer", 65), ("octave", 100)):
        print(render(helper, src, folder / (name + ".wav"), shimmer=amount))
