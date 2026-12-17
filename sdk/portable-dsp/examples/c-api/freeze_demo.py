# SPDX-License-Identifier: MIT
"""Sustain one chord after the source stops, or blend it with the next chord."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_freeze_wav import render


def chords():
    for notes in ((220, 277.18, 329.63), (196, 246.94, 293.66)):
        for i in range(72000):
            t = i / 48000
            env = min(1, t*60, max(0, (.85-t)*8)) * math.exp(-2*t)
            yield env * sum(.14*math.sin(math.tau*f*t) + .04*math.sin(math.tau*2*f*t) for f in notes)


def measure(helper, folder):
    src, dst = folder / "probe.wav", folder / "held.wav"
    write(src, (.25*math.sin(math.tau*440*i/48000) + .125*math.cos(math.tau*1230*i/48000)
                for i in range(24000)), width=3)
    render(helper, src, dst, start_frame=12000, hold_ms=2000)
    wet = samples(dst)
    return [[amplitude(wet, f, start) for f in (440, 1230)] for start in (4800, 48000, 96000)]


if __name__ == "__main__":
    helper, name = sys.argv[1:]
    folder = Path(name)
    folder.mkdir(parents=True)
    source = folder / "dry.wav"
    write(source, chords(), width=3)
    for label, mix in (("freeze", 1), ("blend", .55)):
        print(render(helper, source, folder / (label + ".wav"), start_frame=14400,
                     hold_ms=4000, fade_ms=150, mix=mix))
    print("440 / 1230 Hz amplitudes", measure(helper, folder))
