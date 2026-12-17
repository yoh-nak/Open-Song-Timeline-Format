# SPDX-License-Identifier: MIT
"""Separate simultaneous bass, keys and bell attacks in time."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_spectral_delay_wav import render


def phrase():
    for root in (110, 130.81, 146.83, 164.81, 98, 130.81, 123.47, 110):
        for i in range(36000):
            t = i/48000
            a = math.tau*root*t
            bass = .23*math.sin(a)*math.exp(-7*t)
            keys = (.12*math.sin(8*a) + .09*math.sin(12*a))*math.exp(-11*t)
            bell = .09*(math.sin(36*a) + .5*math.sin(47*a))*math.exp(-15*t)
            yield min(1, i/120, (36000-i)/480)*(bass + keys + bell)


def measure(helper, folder):
    src, dst = folder / "probe.wav", folder / "probe-delay.wav"
    tones = (200, 1200, 4800)
    write(src, (.15*sum(math.sin(math.tau*f*i/48000) for f in tones) for i in range(7200)), width=3)
    render(helper, src, dst)
    audio = samples(dst)
    return [[amplitude(audio, f, start) for f in tones] for start in (1200, 8400, 15600)]


if __name__ == "__main__":
    helper, name = sys.argv[1:]
    folder = Path(name)
    folder.mkdir(parents=True)
    print(measure(helper, folder))
    source = folder / "dry.wav"
    write(source, phrase(), width=3)
    for label, delays in (("rising", (0, 150, 300)), ("falling", (300, 150, 0))):
        print(render(helper, source, folder / (label + ".wav"), delays_ms=delays))
