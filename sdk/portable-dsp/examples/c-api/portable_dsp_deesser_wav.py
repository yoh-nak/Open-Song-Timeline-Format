# SPDX-License-Identifier: MIT
"""Reduce strong sibilant bands or audition the removed signal in a new WAV."""

import argparse
from contextlib import contextmanager
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_delay import FixedDelay
from portable_dsp_fir import Fir
from portable_dsp_multiband_wav import _kernel


class _DeEsser:
    def __init__(self, band, delay, channels, rate, half, threshold, relative, limit, listen):
        self.band, self.delay = band, delay
        self.channels, self.latency_frames = channels, half
        self.threshold, self.relative, self.limit = threshold, relative, limit
        self.listen = listen
        self.full = [0.0] * channels
        self.power = [0.0] * channels
        self.detect, self.attack, self.release = (
            -math.expm1(-1000 / (rate * ms)) for ms in (3, 1, 50))
        self.cut = self.peak = 0.0

    def process(self, block):
        band = block[:]
        self.band.process(band)
        self.delay.process(block)
        for i in range(0, len(block), self.channels):
            target = 0.0
            for c in range(self.channels):
                self.full[c] += self.detect * (block[i+c] ** 2 - self.full[c])
                self.power[c] += self.detect * (band[i+c] ** 2 - self.power[c])
                # Test both conditions on the same channel before stereo linking.
                if self.power[c] > 0 and self.full[c] > 0:
                    level = 10 * math.log10(self.power[c])
                    share = level - 10 * math.log10(self.full[c])
                    target = max(target, min(level - self.threshold, share - self.relative))
            target = min(self.limit, target)
            self.cut += (self.attack if target > self.cut else self.release) * (target - self.cut)
            self.peak = max(self.peak, self.cut)
            fraction = 1 - 10 ** (-self.cut / 20)
            for c in range(self.channels):
                removed = fraction * band[i+c]
                block[i+c] = removed if self.listen else block[i+c] - removed

    def drain(self, zeros):
        self.process(zeros)
        return len(zeros) // self.channels


def render(library, source, destination, *, low_hz=4500, high_hz=9500, threshold_dbfs=-32,
           relative_db=-12, max_cut_db=8, listen=False, block_frames=DEFAULT_BLOCK_FRAMES):
    """Return WAV statistics and peak requested attenuation. Listen exports only the cut."""
    for value, lo, hi in ((low_hz, 1000, 47500), (high_hz, 1500, 47500),
                          (threshold_dbfs, -120, 0), (relative_db, -60, 0), (max_cut_db, 0, 24)):
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError(f"Expected a number in [{lo}, {hi}].")
    if high_hz - low_hz < 500:
        raise ValueError("Use a band at least 500 Hz wide.")
    if type(listen) is not bool or type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use a boolean listen flag and 1 to 65536 frames.")

    stats = {}

    @contextmanager
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        rate = sample_rate_hz
        if not 16000 <= rate <= 96000 or high_hz > rate / 2 - 500:
            raise ValueError("Use 16–96 kHz input and leave 500 Hz below Nyquist.")
        half = round(.002 * rate)
        taps = [h - l for h, l in zip(_kernel(rate, high_hz, half), _kernel(rate, low_hz, half))]
        spec = dict(sample_rate_hz=rate, max_block_frames=max_block_frames, channels=channels)
        with Fir(library, **spec, coefficients=taps) as band, FixedDelay(
                library, **spec, delay_frames=half) as delay:
            effect = _DeEsser(band, delay, channels, rate, half, threshold_dbfs,
                               relative_db, max_cut_db, listen)
            yield effect
            stats.update(peakReductionDb=effect.peak, compensatedFrames=half, listen=listen)

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     compensate_latency=True, measure_output_peaks=True, reject_clipping=True)
    return info | stats


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--listen", action="store_true")
    for key, default in (("low-hz", 4500), ("high-hz", 9500), ("threshold-dbfs", -32),
                         ("relative-db", -12), ("max-cut-db", 8)):
        parser.add_argument("--" + key, type=float, default=default)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, RuntimeError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
