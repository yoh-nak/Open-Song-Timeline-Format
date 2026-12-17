# SPDX-License-Identifier: MIT
"""Lower a program WAV by a fixed depth while a separate key WAV is active."""

import argparse
from contextlib import contextmanager
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav_with_sidechain


class _Ducker:
    supports_sidechain = True

    def __init__(self, rate, channels, threshold, depth, attack, hold, release):
        self.channels = channels
        self.threshold = 10 ** (threshold / 20)
        self.depth = depth
        self.hold = math.ceil(rate * hold / 1000)
        self.attack = depth / max(1, math.ceil(rate * attack / 1000))
        self.release = depth / max(1, math.ceil(rate * release / 1000))
        self.remaining = 0
        self.cut = self.peak = 0.0

    def process_sidechain(self, samples, detection, *, detector_channels):
        for frame, i in enumerate(range(0, len(samples), self.channels)):
            j = frame * detector_channels
            active = max(map(abs, detection[j:j+detector_channels])) >= self.threshold
            if active:
                self.remaining = self.hold
            if active or self.remaining:
                if not active:
                    self.remaining -= 1
                self.cut = min(self.depth, self.cut + self.attack)
            else:
                self.cut = max(0.0, self.cut - self.release)
            self.peak = max(self.peak, self.cut)
            gain = 10 ** (-self.cut / 20)
            for ch in range(self.channels):
                samples[i+ch] *= gain


def render(source, detector, destination, *, threshold_dbfs=-30, depth_db=12, attack_ms=5,
           hold_ms=100, release_ms=250, block_frames=DEFAULT_BLOCK_FRAMES):
    """Return WAV statistics and peak cut. The key never enters the output mix."""
    for name, value, lo, hi in (("threshold_dbfs", threshold_dbfs, -120, 0),
                                ("depth_db", depth_db, 0, 96), ("attack_ms", attack_ms, 0, 10000),
                                ("hold_ms", hold_ms, 0, 10000), ("release_ms", release_ms, 0, 10000)):
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")

    stats = {}

    @contextmanager
    def prepare(*, sample_rate_hz, channels, max_block_frames):
        processor = _Ducker(sample_rate_hz, channels, threshold_dbfs, depth_db,
                            attack_ms, hold_ms, release_ms)
        yield processor
        stats.update(peakReductionDb=processor.peak, holdFrames=processor.hold)

    info = process_pcm16_or_pcm24_wav_with_sidechain(
        source, detector, destination, prepare=prepare, block_frames=block_frames)
    return info | stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("detector")
    parser.add_argument("destination")
    for name, default in (("threshold-dbfs", -30), ("depth-db", 12), ("attack-ms", 5),
                          ("hold-ms", 100), ("release-ms", 250)):
        parser.add_argument("--" + name, type=float, default=default)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
