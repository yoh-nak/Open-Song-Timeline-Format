# SPDX-License-Identifier: MIT
"""Shared PCM16 command and descriptor for cutoff-based filters."""

import argparse
import json
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_wav
from portable_dsp_native import ABI_VERSION


def describe_cutoff_wav(name, description, native_feature):
    cutoff = {"type": "number", "exclusiveMinimum": 0}
    return describe_pcm16_wav(
        name, description, {"abiVersion": ABI_VERSION, "requires": native_feature},
        required={"cutoffHz": cutoff | {"description": "Cutoff in hertz, below half the input sample rate."}},
        optional={}, output={"cutoffHz": cutoff, "tailFrames": {"const": 0}},
    )


def run_cutoff_wav_cli(description, describe, process, argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--cutoff-hz", type=float, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    if argv == ["--describe"]:
        print(json.dumps(describe()))
        return
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process(options.library, options.source, options.destination,
                         cutoff_hz=options.cutoff_hz, block_frames=options.block_frames)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))
