# SPDX-License-Identifier: MIT
"""Compare frequency translation with two-sided ring modulation."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_frequency_shift_wav import render
from portable_dsp_ringmod_wav import render as ring
from wah_demo import phrase


def measure(library, folder):
    source = folder / "probe.wav"
    write(source, (.2 * (math.sin(math.tau*i/48) + math.sin(math.tau*i/30))
                   for i in range(9600)), width=3)
    results = {}
    for shift in (-200, 200):
        dst = folder / f"probe{shift}.wav"
        render(library, source, dst, shift_hz=shift)
        wet = samples(dst)
        results[shift] = {hz: amplitude(wet, hz, 2400) for hz in (800, 1000, 1200, 1400, 1600, 1800)}
    return results


if __name__ == "__main__":
    library, name = sys.argv[1:]
    folder = Path(name)
    folder.mkdir(parents=True)
    print(measure(library, folder))
    source = folder / "dry.wav"
    write(source, (.5*x for x in phrase()), width=3)
    for label, shift in (("up", 75), ("down", -75)):
        print(render(library, source, folder / (label + ".wav"), shift_hz=shift))
    ring(source, folder / "ring.wav", carrier_hz=75)
