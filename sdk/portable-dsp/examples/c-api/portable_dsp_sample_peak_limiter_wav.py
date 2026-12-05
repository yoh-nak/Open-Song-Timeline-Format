# SPDX-License-Identifier: MIT
"""Limit a mono or stereo PCM16 WAV using the standalone Portable DSP library."""

import argparse
from functools import partial
import json
import math
import operator
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_wav, process_pcm16_wav
from portable_dsp_native import ABI_VERSION
from portable_dsp_sample_peak_limiter import SamplePeakLimiter


CEILING = {"type": "number", "minimum": -120, "maximum": 0}
RELEASE = {"type": "integer", "minimum": 0, "maximum": 16777216}


def describe_sample_peak_limiter_wav():
    """Describe processing and the PCM16 ceiling without loading a library."""
    return describe_pcm16_wav(
        "portable_dsp_wav_sample_peak_limiter",
        "Limit linked PCM16 sample peaks and write a new WAV.",
        {"abiVersion": ABI_VERSION, "requires": "sample-peak-limiter"},
        required={"ceilingDb": CEILING | {"description": "Output sample ceiling in dBFS."}},
        optional={"releaseFrames": RELEASE | {"default": 0, "description": "Release time in sample frames."}},
        output={"tailFrames": {"const": 0}, "ceilingDb": CEILING, "releaseFrames": RELEASE,
                "ceilingPcm16": {"type": "integer", "minimum": 0, "maximum": 32768}},
    )


def process_sample_peak_limiter_wav(library_path, source, destination, *, ceiling_db, release_frames=0,
                                    block_frames=DEFAULT_BLOCK_FRAMES):
    ceiling_db = float(ceiling_db)
    release_frames = operator.index(release_frames)
    if not CEILING["minimum"] <= ceiling_db <= CEILING["maximum"]:
        raise ValueError("Ceiling must be between -120 and 0 dBFS.")
    if not RELEASE["minimum"] <= release_frames <= RELEASE["maximum"]:
        raise ValueError("Release must be between 0 and 16777216 frames.")
    ceiling_pcm16 = math.floor(32768 * math.pow(10.0, ceiling_db / 20.0))
    prepare = partial(SamplePeakLimiter, library_path, ceiling_db=ceiling_db, release_frames=release_frames)
    result = process_pcm16_wav(source, destination, prepare=prepare, block_frames=block_frames,
                               sample_limit=ceiling_pcm16)
    return result | {"ceilingDb": ceiling_db, "releaseFrames": release_frames, "ceilingPcm16": ceiling_pcm16}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv == ["--describe"]:
        print(json.dumps(describe_sample_peak_limiter_wav()))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor alone.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--ceiling-db", type=float, required=True)
    parser.add_argument("--release-frames", type=int, default=0)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process_sample_peak_limiter_wav(
            options.library, options.source, options.destination, ceiling_db=options.ceiling_db,
            release_frames=options.release_frames, block_frames=options.block_frames,
        )
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
