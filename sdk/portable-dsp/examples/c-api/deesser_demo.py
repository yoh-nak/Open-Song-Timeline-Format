# SPDX-License-Identifier: MIT
"""Compare a synthetic voiced sound with bursts of hiss and measure two tones."""

import math
from pathlib import Path
import random
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_deesser_wav import render


def phrase():
    rng = random.Random(731)
    for hz in (165, 196, 220, 196, 147, 165):
        history = [0.0] * 5
        for n in range(38400):
            t = n / 48000
            phase = math.tau * hz * t
            voice = .19 * math.sin(phase) + .1 * math.sin(3*phase) + .045 * math.sin(7*phase)
            noise = rng.uniform(-1, 1)
            history = [noise] + history[:4]
            shaped = history[0] + history[1] - history[3] - history[4]
            hiss = .17 * shaped * max(0, min(1, (t-.2)*100, (.36-t)*50))
            yield min(1, t*50, (.8-t)*10) * (voice + hiss)


def measure(library, folder):
    source, target = folder / "probe.wav", folder / "probe-wet.wav"
    write(source, ((.42 if n < 14400 else .08) * math.sin(math.tau*250*n/48000)
                   + .08 * math.sin(math.tau*6500*n/48000) for n in range(28800)), width=3)
    render(library, source, target)
    dry, wet = samples(source), samples(target)
    return [20 * math.log10(amplitude(wet, hz, start) / amplitude(dry, hz, start))
            for start in (7200, 21600) for hz in (250, 6500)]


if __name__ == "__main__":
    library, name = sys.argv[1:]
    folder = Path(name)
    folder.mkdir(parents=True)
    write(folder / "dry.wav", phrase(), width=3)
    for output in ("wet", "removed"):
        print(render(library, folder / "dry.wav", folder / (output + ".wav"), listen=output == "removed"))
    print("250 / 6500 Hz, strong then weak fundamental, dB", measure(library, folder))
