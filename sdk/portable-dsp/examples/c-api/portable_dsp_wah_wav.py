# SPDX-License-Identifier: MIT
"""Sweep a resonant band with the input envelope in a new mono or stereo WAV."""

import argparse
from contextlib import nullcontext
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav


class _Wah:
    def __init__(self, rate, channels, low, high, q, floor, ceiling, attack, release, down, mix):
        self.channels = channels
        self.base = math.pi * low / rate
        self.span = math.log(high / low)
        self.k = 1 / q
        self.floor, self.range_db = floor, ceiling - floor
        self.attack = -math.expm1(-1000 / (rate * attack))
        self.release = -math.expm1(-1000 / (rate * release))
        self.down, self.mix = down, mix
        self.power = 0.0
        self.s1, self.s2 = [0.0]*channels, [0.0]*channels

    def process(self, block):
        if not self.mix:
            return
        for i in range(0, len(block), self.channels):
            # Link the detector before filtering, never the audio paths.
            square = max(x*x for x in block[i:i+self.channels])
            speed = self.attack if square > self.power else self.release
            self.power += speed * (square - self.power)
            level = 10 * math.log10(max(self.power, 1e-20))
            position = min(1, max(0, (level - self.floor) / self.range_db))
            if self.down:
                position = 1 - position
            # Trapezoidal state-variable filter, unity band gain at center.
            g = math.tan(self.base * math.exp(self.span * position))
            a = 1 / (1 + g * (g + self.k))
            for ch in range(self.channels):
                x = block[i+ch]
                band = a * (self.s1[ch] + g * (x - self.s2[ch]))
                low = self.s2[ch] + g * band
                self.s1[ch] = 2 * band - self.s1[ch]
                self.s2[ch] = 2 * low - self.s2[ch]
                block[i+ch] = x + self.mix * (self.k * band - x)


def render(source, destination, *, low_hz=400, high_hz=2400, q=3, floor_dbfs=-36,
           ceiling_dbfs=-15, attack_ms=5, release_ms=65, direction="up", mix=.75,
           block_frames=DEFAULT_BLOCK_FRAMES):
    """Map a linked power envelope to a logarithmic frequency sweep. Return WAV statistics."""
    for name, value, lo, hi in (("low_hz", low_hz, 20, 43200), ("high_hz", high_hz, 20, 43200),
                                ("q", q, .5, 20), ("floor_dbfs", floor_dbfs, -120, 0),
                                ("ceiling_dbfs", ceiling_dbfs, -120, 0), ("mix", mix, 0, 1),
                                ("attack_ms", attack_ms, .1, 5000), ("release_ms", release_ms, .1, 5000)):
        if type(value) not in (float, int) or not lo <= value <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")
    if low_hz >= high_hz or floor_dbfs >= ceiling_dbfs or direction not in ("up", "down"):
        raise ValueError("Use ascending frequency and level bounds and direction up or down.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")

    def prepare(*, sample_rate_hz, channels, max_block_frames):
        if not 16000 <= sample_rate_hz <= 96000 or high_hz > .45 * sample_rate_hz:
            raise ValueError("Use 16–96 kHz audio and high_hz at most 45% of the sample rate.")
        return nullcontext(_Wah(sample_rate_hz, channels, low_hz, high_hz, q, floor_dbfs,
                                ceiling_dbfs, attack_ms, release_ms, direction == "down", mix))

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     measure_output_peaks=True, reject_clipping=True)
    return info | dict(lowHz=low_hz, highHz=high_hz, direction=direction, mix=mix)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--direction", choices=("up", "down"), default="up")
    for key, default in (("low-hz", 400), ("high-hz", 2400), ("q", 3), ("floor-dbfs", -36),
                         ("ceiling-dbfs", -15), ("attack-ms", 5), ("release-ms", 65), ("mix", .75)):
        parser.add_argument("--" + key, type=float, default=default)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
