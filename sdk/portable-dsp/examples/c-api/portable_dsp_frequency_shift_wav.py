# SPDX-License-Identifier: MIT
"""Translate frequencies by a signed offset in Hz in a new PCM WAV."""

import argparse
from contextlib import contextmanager
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_delay import FixedDelay
from portable_dsp_fir import Fir


def _hilbert(half):
    """Odd-symmetric Hilbert transformer with a centered Blackman window."""
    def tap(n):
        if n % 2 == 0:
            return 0.0
        angle = math.pi * n / half
        window = .42 + .5 * math.cos(angle) + .08 * math.cos(2 * angle)
        return 2 * window / (math.pi * n)

    return [tap(n) for n in range(-half, half + 1)]


class _Shifter:
    def __init__(self, hilbert, delay, half, channels, step, mix, trim):
        self.hilbert, self.delay = hilbert, delay
        self.latency_frames = half
        self.channels, self.step = channels, step
        self.mix, self.trim = mix, trim
        self.frame = -half  # Output frame zero starts at phase zero after compensation.

    def process(self, block):
        quadrature = block[:]
        self.hilbert.process(quadrature)
        self.delay.process(block)
        for i in range(0, len(block), self.channels):
            angle = math.tau * ((self.frame * self.step) % 1)
            real = 1 + self.mix * (math.cos(angle) - 1)
            imag = self.mix * math.sin(angle)
            for ch in range(self.channels):
                j = i + ch
                block[j] = self.trim * (real * block[j] - imag * quadrature[j])
            self.frame += 1

    def drain(self, zeros):
        self.process(zeros)
        return len(zeros) // self.channels


def render(library, source, destination, *, shift_hz, mix=1, trim_db=0,
           block_frames=DEFAULT_BLOCK_FRAMES):
    """Return WAV statistics. Translation can fold across DC or Nyquist."""
    for name, value, lo, hi in (("shift_hz", shift_hz, -48000, 48000),
                                ("mix", mix, 0, 1), ("trim_db", trim_db, -36, 0)):
        if type(value) not in (float, int) or not lo <= value <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")

    @contextmanager
    def prepare(*, sample_rate_hz, channels, max_block_frames):
        rate = sample_rate_hz
        if not 16000 <= rate <= 96000 or abs(shift_hz) >= rate / 2:
            raise ValueError("Use 16–96 kHz audio and an absolute shift below Nyquist.")
        half = round(.010 * rate)
        spec = dict(sample_rate_hz=rate, channels=channels, max_block_frames=max_block_frames)
        with Fir(library, **spec, coefficients=_hilbert(half)) as hilbert, FixedDelay(
                library, **spec, delay_frames=half) as delay:
            yield _Shifter(hilbert, delay, half, channels, shift_hz/rate, mix, 10**(trim_db/20))

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     compensate_latency=True, measure_output_peaks=True, reject_clipping=True)
    return info | dict(shiftHz=shift_hz, mix=mix, trimDb=trim_db,
                       compensatedFrames=round(.010 * info["sampleRateHz"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--shift-hz", type=float, required=True)
    parser.add_argument("--mix", type=float, default=1)
    parser.add_argument("--trim-db", type=float, default=0)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, RuntimeError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
