# SPDX-License-Identifier: MIT
"""Compare static and dynamic cuts on a phrase with alternating bright notes."""

import math
from pathlib import Path
import sys

from drive_demo import samples, write
from portable_dsp_dynamic_eq_wav import render
from portable_dsp_parametric_eq_wav import render as fixed_eq


def phrase():
    for i, hz in enumerate((220, 261.63, 329.63, 293.66, 220, 196, 246.94, 220)):
        for n in range(30000):
            t = n / 48000
            envelope = min(1, n / 480, (30000 - n) / 2400) * math.exp(-2*t)
            phase = math.tau * hz * t
            ring = (0.32 if i in (1, 3, 6) else 0.023) * math.sin(math.tau * 2000 * t)
            yield envelope * (0.22 * math.sin(phase) + 0.08 * math.sin(2 * phase) + ring)


def amplitude(data, hz, start, count=4800):
    window = data[start:start+count]
    return 2 * abs(sum(x * complex(math.cos(math.tau*hz*i/48000), math.sin(math.tau*hz*i/48000))
                       for i, x in enumerate(window))) / count


def measure(library, folder):
    source = folder / "probe.wav"
    target = folder / "probe-eq.wav"
    write(source, (0.15 * math.sin(math.tau*i/192) +
                   (0.32 if 24000 <= i < 72000 else 0.025) * math.sin(math.tau*i/48)
                   for i in range(120000)))
    print(render(library, source, target, center_hz=1000))
    dry, wet = samples(source), samples(target)
    result = {}
    for start in (14400, 57600, 110400):
        for hz in (250, 1000):
            gain = 20 * math.log10(amplitude(wet, hz, start) / amplitude(dry, hz, start))
            result[start, hz] = gain
            print(start / 48000, "s", hz, "Hz", round(gain, 4), "dB")
    return result


if __name__ == "__main__":
    library, folder = sys.argv[1:]
    directory = Path(folder)
    directory.mkdir()
    source = directory / "dry.wav"
    write(source, phrase())
    print(render(library, source, directory / "dynamic.wav", center_hz=2000, q=5))
    fixed_eq(library, source, directory / "static.wav", [(2000, 5, -9)])
    measure(library, directory)
