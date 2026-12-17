# SPDX-License-Identifier: MIT
"""Overlap short forward or reversed slices of a mono or stereo WAV."""

import argparse
from array import array
from contextlib import nullcontext
import json
import math
import random
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, _open_pcm_wav, process_pcm16_or_pcm24_wav


class _GranularDelay:
    def __init__(self, channels, delay, hop, scatter, reverse, seed, mix, tail):
        self.channels, self.delay, self.hop = channels, delay, hop
        self.scatter, self.reverse, self.mix = scatter, reverse, mix
        self.history = array("f", [0.0]) * ((tail + 1) * channels)
        self.cursor = self.age = 0
        self.rng = random.Random(seed)
        self.current = self.rng.randrange(scatter + 1)
        self.fade = [math.sin(math.pi * (i + .5) / (2 * hop))**2 for i in range(hop)]

    def process(self, block):
        if self.mix == 0:
            return
        size = len(self.history)
        for i in range(0, len(block), self.channels):
            if self.age == 0:
                self.previous = self.current
                self.current = self.rng.randrange(self.scatter + 1)
            # A reversed grain reads from end to start as the write head advances.
            offset = self.delay + (2*self.age - (2*self.hop-1) if self.reverse else 0)
            newer = (self.cursor - (offset + self.current)*self.channels) % size
            older = (self.cursor - (offset + self.previous + (2*self.hop if self.reverse else 0))
                     * self.channels) % size
            weight = self.fade[self.age]
            for ch in range(self.channels):
                dry = block[i+ch]
                self.history[self.cursor+ch] = dry
                a, b = self.history[older+ch], self.history[newer+ch]
                wet = a + weight * (b-a)
                block[i+ch] = dry + self.mix * (wet-dry)
            self.cursor = (self.cursor + self.channels) % size
            self.age = (self.age + 1) % self.hop


def render(source, destination, *, delay_ms=300, grain_ms=100, scatter_ms=60, reverse=False,
           seed=0, mix=.5, block_frames=DEFAULT_BLOCK_FRAMES):
    """Return WAV statistics including the maximum delay tail and actual grain size."""
    for name, value, lo, hi in (("delay_ms", delay_ms, 0, 3000), ("grain_ms", grain_ms, 5, 500),
                                ("scatter_ms", scatter_ms, 0, 1000), ("mix", mix, 0, 1)):
        if type(value) not in (int, float) or not lo <= value <= hi:
            raise ValueError(f"{name} must be between {lo} and {hi}.")
    if type(seed) is not int or not 0 <= seed < 2**32 or type(reverse) is not bool:
        raise ValueError("Use an unsigned 32-bit seed and a boolean reverse flag.")
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Use 1 to 65536 frames.")
    with _open_pcm_wav(source, (2, 3, 4)) as (_, _, _, rate):
        if not 16000 <= rate <= 96000:
            raise ValueError("Use 16–96 kHz input.")
    delay = round(rate * delay_ms / 1000)
    hop = round(rate * grain_ms / 2000)
    scatter = round(rate * scatter_ms / 1000)
    extra = 2*hop-1 if reverse else 0
    if delay < extra:
        raise ValueError("For reverse playback use a delay at least as long as the grain.")
    tail = delay + scatter + extra if mix else 0

    def prepare(*, sample_rate_hz, channels, max_block_frames):
        if sample_rate_hz != rate:
            raise ValueError("Sample rate changed while opening input.")
        return nullcontext(_GranularDelay(channels, delay, hop, scatter, reverse, seed, mix, tail))

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     requested_tail_frames=tail, measure_output_peaks=True, reject_clipping=True)
    return info | dict(delayFrames=delay, grainFrames=2*hop, scatterFrames=scatter,
                       reverse=reverse, seed=seed, mix=mix)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--reverse", action="store_true")
    parser.add_argument("--seed", type=int, default=0)
    for name, default in (("delay-ms", 300), ("grain-ms", 100), ("scatter-ms", 60), ("mix", .5)):
        parser.add_argument("--" + name, type=float, default=default)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
