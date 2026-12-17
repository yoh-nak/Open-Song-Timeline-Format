# SPDX-License-Identifier: MIT
"""Reduce amplitude resolution and hold samples in a new PCM WAV, without resampling."""

import argparse
from contextlib import nullcontext
import json
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav, quantize_pcm_samples


class _Crusher:
    def __init__(self, channels, scale, step, period, mix):
        self.held = [0.0] * channels
        self.scale = scale
        self.step = step
        self.period = period
        self.phase = period  # Capture frame zero, then carry the remainder across blocks.
        self.mix = mix

    def process(self, block):
        if self.mix == 0:
            return
        channels = len(self.held)
        for i in range(0, len(block), channels):
            if self.phase >= self.period:
                self.phase -= self.period
                current = block[i:i+channels]
                if self.scale is None:
                    self.held[:] = current
                else:
                    codes = quantize_pcm_samples(current, self.scale, self.scale)
                    self.held[:] = [code / self.scale for code in codes]
            for ch, value in enumerate(self.held):
                block[i+ch] += self.mix * (value - block[i+ch])
            self.phase += self.step


def render(source, destination, *, bits=None, hold_frames=None, update_hz=None,
           mix=1.0, block_frames=DEFAULT_BLOCK_FRAMES):
    """Capture both channels together. Omitted bits preserve the captured sample values."""
    if bits is not None and (type(bits) is not int or not 2 <= bits <= 24):
        raise ValueError("Bits must be an integer from 2 to 24.")
    if hold_frames is not None and update_hz is not None:
        raise ValueError("Choose hold_frames or update_hz.")
    for name, value in (("hold_frames", hold_frames), ("update_hz", update_hz)):
        if value is not None and (type(value) is not int or value < 1):
            raise ValueError(f"{name} must be a positive integer.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Block length must be 1 to 65536 frames.")
    if type(mix) not in (int, float) or not 0 <= mix <= 1:
        raise ValueError("Mix must be between zero and one.")
    if bits is None and hold_frames is None and update_hz is None:
        raise ValueError("Specify a bit depth, hold length or update frequency.")
    scale = None if bits is None else 1 << (bits - 1)

    def prepare(*, sample_rate_hz, max_block_frames, channels):
        if update_hz is not None and update_hz > sample_rate_hz:
            raise ValueError("The update frequency exceeds the source sample rate.")
        step, period = (update_hz, sample_rate_hz) if update_hz else (1, hold_frames or 1)
        return nullcontext(_Crusher(channels, scale, step, period, mix))

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     measure_output_peaks=True, reject_clipping=True)
    return info | dict(bits=bits, holdFrames=None if update_hz else hold_frames or 1,
                       updateHz=update_hz, mix=mix)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--bits", type=int)
    timing = parser.add_mutually_exclusive_group()
    timing.add_argument("--hold-frames", type=int)
    timing.add_argument("--update-hz", type=int)
    parser.add_argument("--mix", type=float, default=1)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
