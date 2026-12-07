# SPDX-License-Identifier: MIT
"""Run the standalone planar filter and limiter on a PCM WAV."""

import argparse
from contextlib import contextmanager
from functools import partial
import json
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_planar_chain import prepare_planar_chain


CEILING_DB = -6


class _WavChain:
    """Bridge the WAV reader's interleaved blocks to the planar processors."""

    def __init__(self, low_pass, limiter, channels):
        self.low_pass = low_pass
        self.limiter = limiter
        self.channels = channels
        self.latency_frames = limiter.latency_frames

    def process(self, block):
        planes = tuple(block[channel::self.channels] for channel in range(self.channels))
        self.low_pass.process_planar(planes)
        self.limiter.process_planar(planes)
        self._interleave(block, planes)

    def drain(self, block):
        planes = tuple(block[channel::self.channels] for channel in range(self.channels))
        written = self.limiter.drain_planar(planes)
        self._interleave(block, planes)
        return written

    def _interleave(self, block, planes):
        for channel, plane in enumerate(planes):
            block[channel::self.channels] = plane


@contextmanager
def _prepare_wav_chain(library_path, *, sample_rate_hz, max_block_frames, channels):
    with prepare_planar_chain(
        library_path, sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames, channels=channels,
        ceiling_db=CEILING_DB,
    ) as (low_pass, limiter):
        yield _WavChain(low_pass, limiter, channels)


def process_planar_chain_wav(library_path, source, destination, *, block_frames=DEFAULT_BLOCK_FRAMES):
    """Write a new latency-compensated WAV at the source sample rate."""
    ceiling = 10 ** (CEILING_DB / 20)
    report = process_pcm16_or_pcm24_wav(
        source, destination, prepare=partial(_prepare_wav_chain, library_path),
        block_frames=block_frames, compensate_latency=True, measure_output_peaks=True,
        sample_limit_pcm16=int(32768 * ceiling), sample_limit_pcm24=int(8388608 * ceiling),
    )
    return report | {"ceilingDb": CEILING_DB}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    args = parser.parse_args()
    try:
        report = process_planar_chain_wav(args.library, args.source, args.destination, block_frames=args.block_frames)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
