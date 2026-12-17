# SPDX-License-Identifier: MIT
"""Imprint synthesized vowel shapes on a bright chord and measure band transfer."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_vocoder_wav import render


def tracks():
    vowels = ((750, 1200), (300, 2250), (350, 850), (500, 1850), (550, 950), (750, 1200))
    for (first, second), root in zip(vowels, (110, 110, 98, 98, 82.41, 110)):
        weights = [sum(math.exp(-.5*((125*n-f)/110)**2) for f in (first, second, 2900))
                   for n in range(1, 27)]
        for i in range(36000):
            t = i / 48000
            envelope = min(1, t*28, max(0, (.65-t)*12))
            voice = .105*envelope*sum(w*math.sin(math.tau*125*n*t)
                                      for n, w in enumerate(weights, 1))
            chord = sum(2*((t*root*r) % 1)-1 for r in (1, 1.5, 2.5))
            yield .12*chord*min(1, t*100, (.75-t)*100), voice


def measure(library, folder):
    carrier, key, out = (folder / f"probe-{n}.wav" for n in ("carrier", "key", "out"))
    write(carrier, (.16*(math.sin(math.tau*i/96)+math.sin(math.tau*i/24))
                    for i in range(48000)), width=3)
    write(key, (.25*math.sin(math.tau*i/(96 if i < 24000 else 24)) for i in range(48000)))
    render(library, carrier, key, out)
    data = samples(out)
    return [[amplitude(data, hz, start) for hz in (500, 2000)] for start in (14400, 38400)]


if __name__ == "__main__":
    library, name = sys.argv[1:]
    folder = Path(name)
    folder.mkdir(parents=True)
    print("500 / 2000 Hz peak amplitude", measure(library, folder), flush=True)
    carrier, key = folder / "chord.wav", folder / "vowels.wav"
    chord, voice = zip(*tracks())
    write(carrier, chord, width=3)
    write(key, voice, width=3)
    print(render(library, carrier, key, folder / "vocoder.wav"))
    print(render(library, carrier, key, folder / "blend.wav", mix=.75))
