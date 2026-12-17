# SPDX-License-Identifier: MIT
"""Compress three linked-stereo frequency bands in a new PCM WAV."""

import argparse
from array import array
from contextlib import ExitStack, contextmanager
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_compressor import Compressor
from portable_dsp_delay import FixedDelay
from portable_dsp_fir import Fir


# Threshold dBFS, ratio, attack ms, release ms, in low/mid/high order.
DEFAULTS = ((-20, 3, 10, 120), (-18, 2, 5, 90), (-24, 3, 2, 60))


def _kernel(rate, cutoff, half):
    """Symmetric Hann-windowed sinc with unity DC gain."""
    def tap(n):
        if n == 0:
            return 2 * cutoff / rate
        window = 0.5 + 0.5 * math.cos(math.pi * n / half)
        return window * math.sin(math.tau * cutoff * n / rate) / (math.pi * n)

    values = [tap(n) for n in range(-half, half + 1)]
    total = math.fsum(values)
    return [x / total for x in values]


class _ThreeBand:
    def __init__(self, splitters, delay, compressors, channels, latency):
        self.splitters = splitters
        self.delay = delay
        self.compressors = compressors
        self.channels = channels
        self.latency_frames = latency

    def process(self, block):
        low, upper = block[:], block[:]
        self.splitters[0].process(low)
        self.splitters[1].process(upper)
        self.delay.process(block)
        mid = array("f", (u - l for u, l in zip(upper, low)))
        high = array("f", (x - u for x, u in zip(block, upper)))
        # Add only the change to the time-aligned dry path. A unity curve
        # therefore reconstructs every PCM code without summation roundoff.
        delta = array("d", [0]) * len(block)
        for band, compressor in zip((low, mid, high), self.compressors):
            before = band[:]
            compressor.process(band)
            for i, sample in enumerate(band):
                delta[i] += sample - before[i]
        for i, change in enumerate(delta):
            block[i] += change

    def drain(self, zeros):
        self.process(zeros)
        return len(zeros) // self.channels


def render(library, source, destination, *, crossovers=(300, 3000), bands=DEFAULTS,
           block_frames=DEFAULT_BLOCK_FRAMES):
    """Render with two crossover frequencies in Hz and three independent compressor curves."""
    low, high = crossovers
    if not (200 <= low and low + 200 <= high and math.isfinite(high)):
        raise ValueError("Start at 200 Hz or higher and separate the crossovers by at least 200 Hz.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Block length must be 1 to 65536 frames.")
    bands = tuple(tuple(band) for band in bands)
    if len(bands) != 3:
        raise ValueError("Supply low, mid and high settings.")
    for threshold, ratio, attack, release in bands:
        if not (-96 <= threshold <= 0 and 1 <= ratio <= 20 and
                0 <= attack <= 5000 and 0 <= release <= 5000):
            raise ValueError("Use −96 to 0 dBFS, ratio 1–20 and 0–5000 ms attack and release.")

    @contextmanager
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        rate = sample_rate_hz
        if not 16000 <= rate <= 96000 or high > rate / 2 - 200:
            raise ValueError("Use 16–96 kHz audio and leave 200 Hz below Nyquist.")
        half = round(0.006 * rate)
        spec = dict(sample_rate_hz=rate, max_block_frames=max_block_frames, channels=channels)
        with ExitStack() as stack:
            splitters = [stack.enter_context(Fir(library, **spec, coefficients=_kernel(rate, hz, half)))
                         for hz in (low, high)]
            delay = stack.enter_context(FixedDelay(library, **spec, delay_frames=half))
            compressors = [stack.enter_context(Compressor(
                library, **spec, threshold_db=db, ratio=ratio,
                attack_frames=round(rate * attack / 1000), release_frames=round(rate * release / 1000)))
                for db, ratio, attack, release in bands]
            yield _ThreeBand(splitters, delay, compressors, channels, half)

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     compensate_latency=True, measure_output_peaks=True, reject_clipping=True)
    return info | dict(crossoversHz=[low, high], bands=bands,
                       compensatedFrames=round(0.006 * info["sampleRateHz"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--crossovers", nargs=2, type=float, default=(300, 3000), metavar=("LOW_HZ", "HIGH_HZ"))
    for name, settings in zip(("low", "mid", "high"), DEFAULTS):
        parser.add_argument("--" + name, nargs=4, type=float, default=settings,
                            metavar=("DBFS", "RATIO", "ATTACK_MS", "RELEASE_MS"))
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    args = parser.parse_args()
    try:
        print(json.dumps(render(args.library, args.source, args.destination, crossovers=args.crossovers,
                                bands=(args.low, args.mid, args.high), block_frames=args.block_frames)))
    except (ValueError, RuntimeError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
