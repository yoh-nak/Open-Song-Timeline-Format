# SPDX-License-Identifier: MIT
"""Compare the same mono arpeggio at center and with two pan settings."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from portable_dsp_autopan_wav import render


def phrase():
    for root in (48, 45, 41, 43):
        for step in (0, 7, 12, 16 if root != 45 else 15, 19, 12, 7, 12):
            hz = 440 * 2 ** ((root + step - 69) / 12)
            for i in range(12000):
                t = i / 48000
                angle = math.tau * hz * t
                env = min(1, t*250, (.25-t)*100) * math.exp(-6*t)
                yield env * (.32*math.sin(angle) + .08*math.sin(2*angle) + .04*math.sin(3*angle))


def measure(folder):
    src, dst = folder / "probe.wav", folder / "probe-pan.wav"
    write(src, [.5]*96001, width=3)
    render(src, dst, bpm=120, beats=4)
    data = samples(dst)
    pairs = list(zip(data[::2], data[1::2]))
    print("L/R at half-second intervals", pairs[::24000])
    print("maximum absolute power error", max(abs(l*l+r*r-.25) for l, r in pairs))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True)
    src = folder / "arp.wav"
    write(src, phrase(), width=3)
    for name, beats, depth in (("center", 4, 0), ("sweep", 4, 1), ("pulse", 1, .55)):
        print(render(src, folder / (name + ".wav"), bpm=120, beats=beats, depth=depth))
    measure(folder)
