# SPDX-License-Identifier: MIT
"""Attenuate a loud frequency band in a mono or stereo PCM WAV."""

import argparse
from array import array
from contextlib import contextmanager
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_biquad import Biquad, design_band_pass


class _DynamicBand:
    def __init__(self, band, channels, rate, threshold, ratio, limit, attack, release):
        self.band = band
        self.channels = channels
        self.window = max(1, (rate + 50) // 100)
        self.history = array("d", [0.0]) * (self.window * channels)
        self.power = [0.0] * channels
        self.cursor = 0
        self.threshold = threshold
        self.slope = 1 - 1 / ratio
        self.limit = limit
        self.attack = -math.expm1(-1000 / (rate * attack))
        self.release = -math.expm1(-1000 / (rate * release))
        self.reduction = self.peak = 0.0

    def process(self, block):
        if self.limit == 0 or self.slope == 0:
            return
        filtered = block[:]
        self.band.process(filtered)
        for i in range(0, len(block), self.channels):
            for ch in range(self.channels):
                j = self.cursor + ch
                square = filtered[i+ch] ** 2
                self.power[ch] += square - self.history[j]
                self.history[j] = square
            self.cursor = (self.cursor + self.channels) % len(self.history)
            # Link after per-channel RMS detection so opposite polarities cannot cancel.
            power = max(self.power) / self.window
            excess = 10 * math.log10(power) - self.threshold if power > 0 else 0
            target = min(self.limit, max(0, excess) * self.slope)
            step = self.attack if target > self.reduction else self.release
            self.reduction += step * (target - self.reduction)
            self.peak = max(self.peak, self.reduction)
            # Unity-peak band pass is in phase at center. Subtract just the
            # unwanted portion, keeping the dry path and filter history intact.
            removed = 1 - 10 ** (-self.reduction / 20)
            for ch in range(self.channels):
                block[i+ch] -= removed * filtered[i+ch]


def render(library, source, destination, *, center_hz, q=4, threshold_dbfs=-24,
           ratio=4, max_cut_db=9, attack_ms=10, release_ms=100, block_frames=DEFAULT_BLOCK_FRAMES):
    """Return WAV information and the peak requested center reduction in dB."""
    if not all(math.isfinite(x) for x in (center_hz, q, threshold_dbfs, ratio, max_cut_db,
                                          attack_ms, release_ms)):
        raise ValueError("All controls must be finite.")
    if not (center_hz > 0 and 0.1 <= q <= 100 and -120 <= threshold_dbfs <= 0):
        raise ValueError("Use positive Hz, Q 0.1–100 and threshold −120 to 0 dBFS.")
    if not (1 <= ratio <= 100 and 0 <= max_cut_db <= 48):
        raise ValueError("Use ratio 1–100 and maximum cut 0–48 dB.")
    if not (0.1 <= attack_ms <= 5000 and 0.1 <= release_ms <= 5000):
        raise ValueError("Attack and release must each be 0.1–5000 ms.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Block length must be 1 to 65536 frames.")

    stats = {}

    @contextmanager
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        if not 16000 <= sample_rate_hz <= 96000 or center_hz >= sample_rate_hz / 2:
            raise ValueError("Use 16–96 kHz audio with a center frequency below Nyquist.")
        coefficients = design_band_pass(library, sample_rate_hz=sample_rate_hz,
                                        center_hz=center_hz, quality_factor=q)
        with Biquad(library, sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames,
                    channels=channels, coefficients=coefficients) as band:
            processor = _DynamicBand(band, channels, sample_rate_hz, threshold_dbfs, ratio,
                                     max_cut_db, attack_ms, release_ms)
            yield processor
            stats.update(peakReductionDb=processor.peak, detectorFrames=processor.window)

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     measure_output_peaks=True, reject_clipping=True)
    return info | stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--center-hz", required=True, type=float)
    parser.add_argument("--q", type=float, default=4)
    parser.add_argument("--threshold-dbfs", type=float, default=-24)
    parser.add_argument("--ratio", type=float, default=4)
    parser.add_argument("--max-cut-db", type=float, default=9)
    parser.add_argument("--attack-ms", type=float, default=10)
    parser.add_argument("--release-ms", type=float, default=100)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, RuntimeError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
