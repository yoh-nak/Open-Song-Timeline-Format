# SPDX-License-Identifier: MIT
"""Adjust stereo width below and above a crossover while preserving the mono sum."""

import argparse
from array import array
from contextlib import contextmanager
import json
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_delay import FixedDelay
from portable_dsp_fir import Fir
from portable_dsp_multiband_wav import _kernel


class _Imager:
    def __init__(self, lowpass, delay, half, low, high):
        self.lowpass, self.delay = lowpass, delay
        self.latency_frames = half
        self.low, self.high = low, high

    def process(self, block):
        bass = array("f", ((block[i] - block[i+1]) * .5 for i in range(0, len(block), 2)))
        self.lowpass.process(bass)
        self.delay.process(block)
        for n, low_side in enumerate(bass):
            i = 2*n
            side = (block[i] - block[i+1]) * .5
            # Add only the side change to retain exact PCM codes at unity.
            delta = (self.high - 1) * side + (self.low - self.high) * low_side
            block[i] += delta
            block[i+1] -= delta

    def drain(self, zeros):
        self.process(zeros)
        return len(zeros) // 2


def render(library, source, destination, *, crossover_hz=200, low_width=1, high_width=1,
           block_frames=DEFAULT_BLOCK_FRAMES):
    """Write a new stereo WAV. Width is a linear side multiplier, 1 for unchanged."""
    for name, value, lo, hi in (("crossover_hz", crossover_hz, 100, 47800),
                                ("low_width", low_width, 0, 2), ("high_width", high_width, 0, 2)):
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")

    @contextmanager
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        if channels != 2 or not 16000 <= sample_rate_hz <= 96000:
            raise ValueError("Use stereo audio at 16–96 kHz.")
        if crossover_hz > sample_rate_hz / 2 - 200:
            raise ValueError("Leave 200 Hz below Nyquist.")
        half = round(.010 * sample_rate_hz)
        spec = dict(sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames)
        taps = _kernel(sample_rate_hz, crossover_hz, half)
        with Fir(library, **spec, channels=1, coefficients=taps) as lowpass, FixedDelay(
                library, **spec, channels=2, delay_frames=half) as delay:
            yield _Imager(lowpass, delay, half, low_width, high_width)

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     compensate_latency=True, measure_output_peaks=True, reject_clipping=True)
    return info | dict(crossoverHz=crossover_hz, lowWidth=low_width, highWidth=high_width,
                       compensatedFrames=round(.010 * info["sampleRateHz"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--crossover-hz", type=float, default=200)
    parser.add_argument("--low-width", type=float, default=1)
    parser.add_argument("--high-width", type=float, default=1)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, RuntimeError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
