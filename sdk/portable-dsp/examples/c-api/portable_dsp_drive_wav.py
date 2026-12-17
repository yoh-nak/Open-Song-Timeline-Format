# SPDX-License-Identifier: MIT
"""Render overdrive, distortion or asymmetric fuzz to a new integer PCM WAV."""

import argparse
from array import array
from contextlib import ExitStack, contextmanager
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_biquad import Biquad, design_first_order_high_pass
from portable_dsp_hard_clip import HardClip
from portable_dsp_tanh_saturator import TanhSaturator


DRIVES = {"overdrive": 4, "distortion": 10, "fuzz": 24}


def _low_pass(rate, cutoff, q):
    # Bilinear low-pass section, normalized to unity gain at DC.
    g = math.tan(math.pi * cutoff / rate)
    norm = 1 / (1 + g / q + g * g)
    b = g * g * norm
    return b, 2*b, b, 2 * (g*g - 1) * norm, (1 - g / q + g*g) * norm


class _Drive:
    def __init__(self, channels, shaper, filters, mode, drive, mix, level):
        self.previous = [0.0] * channels
        self.shaper = shaper
        self.filters = filters
        self.mode = mode
        self.drive = drive
        self.mix = mix
        self.level = level

    def process(self, block):
        if not self.mix:
            return
        channels = len(self.previous)
        high = array("f")
        for i in range(0, len(block), channels):
            for step in range(1, 5):
                for ch, old in enumerate(self.previous):
                    high.append(old + (block[i+ch] - old) * (step / 4))
            self.previous[:] = block[i:i+channels]

        if self.mode == "fuzz":
            # Unequal clipping thresholds add even harmonics. Keep silence at zero.
            for i, x in enumerate(high):
                high[i] = x if x >= 0 else 2 * x
        self.shaper.apply(high, drive=self.drive, ceiling=1, mix=1)
        if self.mode == "fuzz":
            for i, x in enumerate(high):
                if x < 0:
                    high[i] = 0.5 * x
        for section in self.filters:
            section.process(high)
        for i in range(0, len(block), channels):
            for ch in range(channels):
                wet = high[4*i + 3*channels + ch]
                block[i+ch] = (1 - self.mix) * block[i+ch] + self.mix * self.level * wet


def render(library, source, destination, mode, *, drive=None, tone_hz=6000,
           mix=1.0, level=0.22, block_frames=DEFAULT_BLOCK_FRAMES):
    """Process one stream. Level is linear wet gain, and tone_hz is the low-pass cutoff."""
    if mode not in DRIVES:
        raise ValueError("Unknown drive mode.")
    if drive is None:
        drive = DRIVES[mode]
    if not (0 < drive <= 64 and 0 <= mix <= 1 and 0 <= level <= 1):
        raise ValueError("Expected 0 < drive <= 64, 0 <= mix <= 1 and 0 <= level <= 1.")
    if not 1 <= block_frames <= 65536:
        raise ValueError("Block length must be 1 to 65536 frames.")

    @contextmanager
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        if not 16000 <= sample_rate_hz <= 96000 or not 20 <= tone_hz < sample_rate_hz / 2:
            raise ValueError("Use 16–96 kHz PCM and a tone cutoff from 20 Hz to below Nyquist.")
        rate = 4 * sample_rate_hz
        shaper = (TanhSaturator if mode == "overdrive" else HardClip)(library)
        with ExitStack() as stack:
            # Remove DC after asymmetric shaping, then two Butterworth sections
            # for a fourth-order roll-off before taking every fourth sample.
            coefficients = [design_first_order_high_pass(library, sample_rate_hz=rate, cutoff_hz=20)]
            coefficients.extend(_low_pass(rate, tone_hz, 1 / (2 * math.cos(k * math.pi / 8)))
                                for k in (1, 3))
            filters = [stack.enter_context(Biquad(library, sample_rate_hz=rate,
                        max_block_frames=4 * max_block_frames, channels=channels, coefficients=c))
                       for c in coefficients]
            yield _Drive(channels, shaper, filters, mode, drive, mix, level)

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     measure_output_peaks=True, reject_clipping=True)
    return info | dict(mode=mode, drive=drive, toneHz=tone_hz, mix=mix, level=level)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("mode", choices=DRIVES)
    parser.add_argument("--drive", type=float)
    parser.add_argument("--tone-hz", type=float, default=6000)
    parser.add_argument("--mix", type=float, default=1)
    parser.add_argument("--level", type=float, default=0.22)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, RuntimeError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
