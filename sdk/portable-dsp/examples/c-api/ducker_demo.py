# SPDX-License-Identifier: MIT
"""Compare a lead over chords before and after fixed-depth ducking."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from portable_dsp_ducker_wav import render


def tracks():
    for chord, melody in (((48, 52, 55), (72, 76)), ((45, 48, 52), (76, 79)),
                          ((41, 45, 48), (77, 76)), ((43, 47, 50), (74, 72))):
        for i in range(96000):
            t = i / 48000
            def tone(note):
                return math.sin(math.tau * 440 * 2 ** ((note-69)/12) * t)
            bed = .105 * sum(tone(n) for n in chord) * min(1, t*30, (2-t)*10)
            lead = 0
            for note, start in zip(melody, (.3, .8)):
                x = t - start
                if 0 <= x < .45:
                    lead = .16 * (tone(note) + .25*tone(note+12)) * min(1, x*100, (.45-x)*100)
            yield bed, lead


def demo(folder):
    folder.mkdir(parents=True)
    bed, key, wet = (folder / name for name in ("bed.wav", "key.wav", "ducked.wav"))
    music, lead = zip(*tracks())
    write(bed, music, width=3)
    write(key, lead)
    print(render(bed, key, wet))
    dry, ducked, melody = map(samples, (bed, wet, key))
    for name, track in (("before", dry), ("after", ducked)):
        write(folder / (name + ".wav"), (x+y for x, y in zip(track, melody, strict=True)), width=3)
    for a, b in ((100, 200), (400, 600), (760, 790), (1400, 1450), (1700, 1900)):
        def energy(data):
            return math.fsum(x*x for i in range(0, len(data), 96000) for x in data[i+48*a:i+48*b])
        print(a, b, "ms", round(10*math.log10(energy(ducked)/energy(dry)), 3), "dB")


if __name__ == "__main__":
    demo(Path(sys.argv[1]))
