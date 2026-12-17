# SPDX-License-Identifier: MIT
"""Create an RMS-matched drive comparison and measure 500 Hz harmonics."""

import math
from pathlib import Path
import sys
import tempfile
import wave

from portable_dsp_drive_wav import DRIVES, render


def write(path, values, rate=48000, channels=1, width=2):
    with path.open("xb") as file, wave.open(file, "wb") as out:
        out.setparams((channels, width, rate, 0, "NONE", ""))
        scale = 1 << (width * 8 - 1)
        out.writeframes(b"".join(round(x * scale).to_bytes(width, "little", signed=True) for x in values))


def samples(path):
    with wave.open(str(path)) as stream:
        data = stream.readframes(stream.getnframes())
        width = stream.getsampwidth()
        scale = 1 << (width * 8 - 1)
        return [int.from_bytes(data[i:i+width], "little", signed=True) / scale
                for i in range(0, len(data), width)]


def riff():
    for note, beats in [(40, 1), (40, 1), (43, 2), (45, 1), (47, 1), (50, 2),
                        (47, 1), (45, 1), (43, 2), (40, 4)]:
        hz = 440 * 2 ** ((note - 69) / 12)
        frames = 14400 * beats
        for i in range(frames):
            t = i / 48000
            env = min(1, i / 100, (frames - i) / 1200) * math.exp(-3 * t)
            angle = math.tau * hz * t
            yield 0.23 * env * (math.sin(angle) + 0.35 * math.sin(2 * angle) +
                                0.18 * math.sin(3 * angle) + 0.1 * math.sin(5 * angle))


def rms(path):
    data = samples(path)
    return math.sqrt(sum(x*x for x in data) / len(data))


def harmonics(path):
    # Discard the first 0.5 s and measure 250 complete cycles.
    data = samples(path)[24000:48000]
    def magnitude(k):
        return abs(sum(x * complex(math.cos(math.tau*k*i/96), math.sin(math.tau*k*i/96))
                       for i, x in enumerate(data)))
    fundamental = magnitude(1)
    return [20 * math.log10(max(1e-8, magnitude(k) / fundamental)) for k in (2, 3, 5)]


if __name__ == "__main__":
    library, folder = sys.argv[1:]
    directory = Path(folder)
    directory.mkdir()
    dry = directory / "dry.wav"
    write(dry, riff())
    target = rms(dry)
    with tempfile.TemporaryDirectory() as temp:
        tone = Path(temp) / "tone.wav"
        write(tone, (0.25 * math.sin(math.tau * i / 96) for i in range(48000)))
        for mode in DRIVES:
            trial = Path(temp) / (mode + ".wav")
            render(library, dry, trial, mode)
            level = 0.22 * target / rms(trial)
            output = directory / (mode + ".wav")
            render(library, dry, output, mode, level=level)
            measured = Path(temp) / (mode + "-tone.wav")
            render(library, tone, measured, mode)
            print(mode, "wet level", level, "RMS delta dB", 20 * math.log10(rms(output) / target),
                  "H2/H3/H5 dBc", harmonics(measured))
