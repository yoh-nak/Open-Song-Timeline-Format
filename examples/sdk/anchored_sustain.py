"""Create the two listening examples for the guide's time-warp anchors.

At 48 kHz, a 6000-frame interval of 440 Hz contains 55 cycles. Inserting
two copies delays the release by 250 ms and preserves the original attack
and release waveforms.
"""
import argparse
import math
import struct
import wave
from pathlib import Path


SAMPLE_RATE = 48000
FREQUENCY = 440
ANCHOR = 12000


def make_source() -> tuple[int, ...]:
    samples = []
    for frame in range(2 * ANCHOR):
        attack = min(1.0, frame / 240)
        release = min(1.0, (2 * ANCHOR - 1 - frame) / 2400)
        phase = 2 * math.pi * FREQUENCY * frame / SAMPLE_RATE
        samples.append(round(12000 * attack * release * math.sin(phase)))
    return tuple(samples)


def write_wave(path: Path, samples: tuple[int, ...]) -> None:
    with wave.open(str(path), "wb") as output:
        output.setparams((1, 2, SAMPLE_RATE, 0, "NONE", "not compressed"))
        output.writeframes(struct.pack(f"<{len(samples)}h", *samples))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new directory for the two WAV files")
    args = parser.parse_args()
    original = make_source()
    # Repeat two identical 6000-frame steady intervals (55 cycles each).
    steady = original[6000:ANCHOR]
    extended = original[:ANCHOR] + steady + steady + original[ANCHOR:]
    args.directory.mkdir()
    write_wave(args.directory / "source.wav", original)
    write_wave(args.directory / "extended.wav", extended)
