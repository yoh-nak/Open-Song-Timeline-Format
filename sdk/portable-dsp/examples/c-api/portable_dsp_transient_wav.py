# SPDX-License-Identifier: MIT
"""Shape attacks and decays in a new mono or stereo PCM WAV."""

import argparse
from contextlib import nullcontext
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav


class _Shaper:
    def __init__(self, rate, channels, attack_db, sustain_db, trim_db):
        self.channels = channels
        self.attack, self.sustain, self.trim = attack_db, sustain_db, trim_db
        self.fast = self.slow = 0.0
        self.decay = math.exp(-1000 / (rate * 12))
        self.rise = -math.expm1(-1000 / (rate * 18))
        self.fall = -math.expm1(-1000 / (rate * 100))

    def process(self, block):
        for i in range(0, len(block), self.channels):
            peak = max(map(abs, block[i:i+self.channels]))
            self.fast = max(peak, self.fast * self.decay)
            speed = self.rise if self.fast > self.slow else self.fall
            self.slow += speed * (self.fast - self.slow)
            # Normalize by the larger envelope. The -80 dBFS floor softens
            # the response near silence without hard gating the audio.
            contrast = (self.fast - self.slow) / max(self.fast, self.slow, .0001)
            change = self.attack * max(0, contrast) + self.sustain * max(0, -contrast)
            gain = 10 ** ((self.trim + change) / 20)
            for ch in range(self.channels):
                block[i+ch] *= gain


def render(source, destination, *, attack_db=0, sustain_db=0, trim_db=0,
           block_frames=DEFAULT_BLOCK_FRAMES):
    """Return WAV statistics. Positive attack boosts hits, negative sustain shortens tails."""
    for name, value, minimum, maximum in (("attack_db", attack_db, -18, 18),
                                          ("sustain_db", sustain_db, -18, 18),
                                          ("trim_db", trim_db, -36, 0)):
        if type(value) not in (int, float) or not minimum <= value <= maximum:
            raise ValueError(f"{name} must be between {minimum} and {maximum} dB.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")

    def prepare(*, sample_rate_hz, channels, max_block_frames):
        if not 16000 <= sample_rate_hz <= 96000:
            raise ValueError("Use 16–96 kHz input.")
        return nullcontext(_Shaper(sample_rate_hz, channels, attack_db, sustain_db, trim_db))

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     measure_output_peaks=True, reject_clipping=True)
    return info | dict(attackDb=attack_db, sustainDb=sustain_db, trimDb=trim_db)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--attack-db", type=float, default=0)
    parser.add_argument("--sustain-db", type=float, default=0)
    parser.add_argument("--trim-db", type=float, default=0)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
