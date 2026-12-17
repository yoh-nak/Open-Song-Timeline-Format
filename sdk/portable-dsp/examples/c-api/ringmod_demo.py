# SPDX-License-Identifier: MIT
"""Compare fixed and swept carriers on the same plucked phrase."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_ringmod_wav import render
from wah_demo import phrase


def measure(folder):
    src, dst = folder / "tone.wav", folder / "sidebands.wav"
    write(src, (.5 * math.sin(math.tau * i / 48) for i in range(4800)), width=3)
    render(src, dst, carrier_hz=250)
    wet = samples(dst)
    return {hz: amplitude(wet, hz, 0) for hz in (250, 750, 1000, 1250)}


def demo(folder):
    folder.mkdir(parents=True)
    source, carrier = folder / "dry.wav", folder / "carrier.wav"
    write(source, phrase(), width=3)
    count = len(samples(source))
    # Linear chirp from 40 to 640 Hz over the entire phrase.
    write(carrier, (.95 * math.sin(math.tau * (40 + 300*i/count) * i/48000)
                    for i in range(count)), width=3)
    render(source, folder / "metal.wav", carrier_hz=317)
    render(source, folder / "blend.wav", carrier_hz=317, mix=.5)
    render(source, folder / "sweep.wav", carrier_wav=carrier)
    print("Hz / peak amplitude", measure(folder))


if __name__ == "__main__":
    demo(Path(sys.argv[1]))
