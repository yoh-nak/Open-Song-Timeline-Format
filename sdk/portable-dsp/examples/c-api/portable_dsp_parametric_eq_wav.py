# SPDX-License-Identifier: MIT
"""Render one to eight parametric bell bands in a single WAV pass."""

import argparse
from contextlib import ExitStack, contextmanager
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav
from portable_dsp_biquad import Biquad, design_peaking_eq


class _Cascade:
    def __init__(self, stages):
        self.stages = stages

    def process(self, block):
        for stage in self.stages:
            stage.process(block)


def render(library, source, destination, bands, *, block_frames=DEFAULT_BLOCK_FRAMES):
    """Apply ordered (Hz, Q, dB) triples, retaining independent history per channel."""
    bands = tuple(bands)
    if not 1 <= len(bands) <= 8:
        raise ValueError("Specify one to eight bands.")

    @contextmanager
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        with ExitStack() as stack:
            stages = []
            for index, (hz, q, db) in enumerate(bands, 1):
                if not (0 < hz < sample_rate_hz / 2 and 0 < q < math.inf and math.isfinite(db)):
                    raise ValueError(f"Band {index} requires 0 < Hz < Nyquist, positive Q and finite dB.")
                coefficients = design_peaking_eq(library, sample_rate_hz=sample_rate_hz,
                                                 center_hz=hz, quality_factor=q, gain_db=db)
                if db != 0:
                    stages.append(stack.enter_context(Biquad(
                        library, sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames,
                        channels=channels, coefficients=coefficients)))
            yield _Cascade(stages)

    return process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     measure_output_peaks=True, reject_clipping=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--band", action="append", nargs=3, type=float, required=True, metavar=("HZ", "Q", "DB"))
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    args = parser.parse_args()
    try:
        print(json.dumps(render(args.library, args.source, args.destination, args.band,
                                block_frames=args.block_frames)))
    except (ValueError, RuntimeError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
