# SPDX-License-Identifier: MIT
"""Compare stereo bass and upper voices, then measure side gain and mono error."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from dynamic_eq_demo import amplitude
from portable_dsp_imager_wav import render


def loop():
    for root, third in ((36, 4), (33, 3), (29, 4), (31, 4)):
        hz = 440 * 2 ** ((root - 69) / 12)
        for i in range(72000):
            t = i / 48000
            phase = math.tau * hz * t
            env = min(1, 100*t, 20*(1.5-t))
            pulse = t % .375
            pluck = min(1, 150*pulse) * math.exp(-9*pulse)
            bass = .22 * math.sin(phase)
            mid = bass + .13 * pluck * math.sin(phase * 8)
            side = .10 * math.cos(phase)
            for semitones, pan in ((third, -1), (7, 1)):
                voice = (.06 + .09*pluck) * math.sin(phase * 8 * 2**(semitones/12))
                mid += voice * .6
                side += pan * voice * .45
            yield env * (mid + side)
            yield env * (mid - side)


def measure(library, folder):
    def tones():
        for i in range(14400):
            phase = math.tau * i / 48000
            mid = .18 * math.sin(440*phase)
            side = .12 * (math.sin(60*phase) + math.sin(2000*phase))
            yield mid + side
            yield mid - side

    src, dst = folder / "probe.wav", folder / "probe-wide.wav"
    write(src, tones(), channels=2, width=3)
    render(library, src, dst, low_width=0, high_width=1.5)
    dry, wet = samples(src), samples(dst)
    a, b = [[(l-r)/2 for l, r in zip(x[::2], x[1::2])] for x in (dry, wet)]
    gains = [20*math.log10(amplitude(b, f, 4800) / amplitude(a, f, 4800)) for f in (60, 2000)]
    error = max(abs(sum(dry[i:i+2])-sum(wet[i:i+2]))/2 for i in range(0, len(dry), 2))
    return (*gains, error)


if __name__ == "__main__":
    lib, name = sys.argv[1:]
    folder = Path(name)
    folder.mkdir(parents=True)
    print("60 Hz / 2 kHz side gain dB, maximum mono error", measure(lib, folder))
    write(folder / "dry.wav", loop(), channels=2, width=3)
    for output, low, high in (("wide", 0, 1.5), ("narrow", 0, .5), ("mono", 0, 0)):
        print(render(lib, folder / "dry.wav", folder / (output + ".wav"), low_width=low, high_width=high))
