# SPDX-License-Identifier: MIT
"""Create a dry/wet phrase and measure the same EQ with stepped sines."""

import math
from pathlib import Path
import sys
import wave

from portable_dsp_parametric_eq_wav import render

BANDS = [(250, 1, -6), (3000, 1.2, 5)]
RATE = 48000


def write(path, values):
    with path.open("xb") as file, wave.open(file, "wb") as out:
        out.setparams((1, 2, RATE, 0, "NONE", ""))
        out.writeframes(b"".join(round(x * 32768).to_bytes(2, "little", signed=True) for x in values))


def phrase():
    for hz in (220, 330, 440, 523.25, 493.88, 330, 261.63, 220):
        for i in range(24000):
            t = i / RATE
            envelope = min(1, t * 250, (0.5 - t) * 50) * math.exp(-5 * t)
            yield 0.12 * envelope * sum(math.sin(math.tau * hz * k * t) / k for k in range(1, 21))


def measure(library, directory):
    frequencies = [50, 100, 150, 200, 250, 350, 500, 750, 1000, 1500, 2000, 2500,
                   3000, 3500, 4000, 5000, 7000, 10000, 15000, 20000]
    source, result = directory / "tones.wav", directory / "filtered.wav"
    write(source, (0.125 * math.sin(math.tau * hz * i / RATE) for hz in frequencies for i in range(RATE // 5)))
    render(library, source, result, BANDS)

    def energy(stream):
        data = stream.readframes(RATE // 5)[RATE // 5:]
        return sum(int.from_bytes(data[i:i+2], "little", signed=True) ** 2 for i in range(0, len(data), 2))

    with wave.open(str(source)) as dry, wave.open(str(result)) as wet:
        for hz in frequencies:
            yield hz, 10 * math.log10(energy(wet) / energy(dry))


def plot(points):
    def x(hz):
        return 60 + 610 * math.log(hz / 50, 400)

    yield '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 300">'
    yield '<rect width="720" height="300" fill="#102033"/>'
    yield '<g fill="#eef6ff" font-family="sans-serif" font-size="15">'
    yield '<text x="24" y="29">Portable DSP   /   Parametric EQ    ·    48 kHz PCM16</text>'
    for db in range(-6, 7, 3):
        y = 150 - db * 14
        yield f'<path d="M60 {y}H670" stroke="#46627a"/><text x="18" y="{y+5}">{db}</text>'
    yield '<text x="15" y="54">dB</text>'
    for hz in (50, 100, 250, 500, 1000, 3000, 10000, 20000):
        yield f'<text x="{x(hz):.1f}" y="273" text-anchor="middle">{hz}</text>'
    yield '<text x="686" y="273">Hz</text>'
    coords = " ".join(f"{x(hz):.1f},{150-14*db:.1f}" for hz, db in points)
    yield f'<polyline points="{coords}" fill="none" stroke="#54dfce" stroke-width="3"/>'
    for hz, db in points:
        yield f'<circle cx="{x(hz):.1f}" cy="{150-14*db:.1f}" r="3" fill="#fff"/>'
    yield '</g></svg>'


if __name__ == "__main__":
    library, folder = sys.argv[1:]
    directory = Path(folder)
    directory.mkdir()
    write(directory / "dry.wav", phrase())
    print(render(library, directory / "dry.wav", directory / "wet.wav", BANDS))
    readings = list(measure(library, directory))
    print([(hz, round(db, 3)) for hz, db in readings])
    (directory / "eq-response.svg").write_text("\n".join(plot(readings)) + "\n", encoding="utf-8")
