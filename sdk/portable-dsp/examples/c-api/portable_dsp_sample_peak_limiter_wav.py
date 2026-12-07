# SPDX-License-Identifier: MIT
"""Limit a mono or stereo PCM16 or PCM24 WAV using the standalone Portable DSP library."""

import argparse
from functools import partial
import json
import math
import operator
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav
from portable_dsp_native import ABI_VERSION
from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter, SamplePeakLimiter


CEILING = {"type": "number", "minimum": -120, "maximum": 0}
RELEASE = {"type": "integer", "minimum": 0, "maximum": 16777216}
LOOKAHEAD = {"type": "integer", "minimum": 1, "maximum": 16777216}


def describe_sample_peak_limiter_wav(*, lookahead=False):
    """Describe processing and the integer ceiling without loading a library."""
    required = {"ceilingDb": CEILING | {"description": "Output sample ceiling in dBFS."}}
    output = {"tailFrames": {"const": 0}, "ceilingDb": CEILING, "releaseFrames": RELEASE}
    operation = "sample_peak_limiter"
    backend = "sample-peak-limiter"
    description = "Limit linked PCM16 or packed PCM24 sample peaks and write a new WAV."
    if lookahead:
        operation += "_lookahead"
        backend += "-lookahead"
        description = "Limit with positive lookahead and write a latency-compensated PCM16 or PCM24 WAV."
        required |= {
            "lookaheadFrames": LOOKAHEAD | {"description": "Lookahead in sample frames."},
            "maxHistoryBytes": {"type": "integer", "minimum": 1, "description": "Native history storage byte budget."},
        }
        output["latencyFrames"] = LOOKAHEAD | {"description": "Startup delay removed from the file."}
    descriptor = describe_pcm16_or_pcm24_wav(
        f"portable_dsp_wav_{operation}", description, {"abiVersion": ABI_VERSION, "requires": backend},
        required=required,
        optional={"releaseFrames": RELEASE | {"default": 0, "description": "Release time in sample frames."}},
        output=output,
    )
    schema = descriptor["outputSchema"]
    schema["properties"].update({
        "ceilingPcm16": {"type": "integer", "minimum": 0, "maximum": 32768},
        "ceilingPcm24": {"type": "integer", "minimum": 0, "maximum": 8388608},
    })
    schema["if"] = {"required": ["sampleBits"]}
    schema["then"] = {"required": ["ceilingPcm24"], "not": {"required": ["ceilingPcm16"]}}
    schema["else"] = {"required": ["ceilingPcm16"], "not": {"required": ["ceilingPcm24"]}}
    return descriptor


def pcm_sample_ceilings(ceiling_db):
    """Convert a finite dBFS ceiling to the greatest allowed PCM16 and PCM24 magnitudes."""
    if not CEILING["minimum"] <= ceiling_db <= CEILING["maximum"]:
        raise ValueError("Ceiling must be between -120 and 0 dBFS.")
    ceiling_linear = math.pow(10.0, ceiling_db / 20.0)
    return math.floor(32768 * ceiling_linear), math.floor(8388608 * ceiling_linear)


def process_sample_peak_limiter_wav(library_path, source, destination, *, ceiling_db, release_frames=0,
                                    block_frames=DEFAULT_BLOCK_FRAMES, lookahead_frames=None, max_history_bytes=None):
    ceiling_db = float(ceiling_db)
    release_frames = operator.index(release_frames)
    ceiling_pcm16, ceiling_pcm24 = pcm_sample_ceilings(ceiling_db)
    if not RELEASE["minimum"] <= release_frames <= RELEASE["maximum"]:
        raise ValueError("Release must be between 0 and 16777216 frames.")
    if (lookahead_frames is None) != (max_history_bytes is None):
        raise ValueError("Supply both positive lookahead frames and a history byte budget.")
    settings = {"ceiling_db": ceiling_db, "release_frames": release_frames}
    report = {"ceilingDb": ceiling_db, "releaseFrames": release_frames}
    if lookahead_frames is not None:
        lookahead_frames = operator.index(lookahead_frames)
        settings |= {"lookahead_frames": lookahead_frames, "max_history_bytes": max_history_bytes}
        prepare = partial(LookaheadSamplePeakLimiter, library_path, **settings)
        report["latencyFrames"] = lookahead_frames
    else:
        prepare = partial(SamplePeakLimiter, library_path, **settings)
    result = process_pcm16_or_pcm24_wav(
        source, destination, prepare=prepare, block_frames=block_frames,
        sample_limit_pcm16=ceiling_pcm16, sample_limit_pcm24=ceiling_pcm24,
        compensate_latency=lookahead_frames is not None,
    )
    if result.get("sampleBits") == 24:
        report["ceilingPcm24"] = ceiling_pcm24
    else:
        report["ceilingPcm16"] = ceiling_pcm16
    return result | report


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv in (["--describe"], ["--describe-lookahead"]):
        print(json.dumps(describe_sample_peak_limiter_wav(lookahead=argv == ["--describe-lookahead"])))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    descriptors = parser.add_mutually_exclusive_group()
    descriptors.add_argument("--describe", action="store_true", help="Print the JSON descriptor alone.")
    descriptors.add_argument("--describe-lookahead", action="store_true", help="Print the compensated lookahead descriptor alone.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--ceiling-db", type=float, required=True)
    parser.add_argument("--release-frames", type=int, default=0)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--lookahead-frames", type=int, help="Positive lookahead compensated in the output.")
    parser.add_argument("--max-history-bytes", type=int, help="Maximum bytes for native lookahead history.")
    options = parser.parse_args(argv)
    if options.describe or options.describe_lookahead:
        parser.error("A descriptor flag must be used on its own")
    try:
        result = process_sample_peak_limiter_wav(
            options.library, options.source, options.destination, ceiling_db=options.ceiling_db,
            release_frames=options.release_frames, block_frames=options.block_frames,
            lookahead_frames=options.lookahead_frames, max_history_bytes=options.max_history_bytes,
        )
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
