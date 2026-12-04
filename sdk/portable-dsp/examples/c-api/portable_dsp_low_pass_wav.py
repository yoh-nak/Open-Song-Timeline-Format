# SPDX-License-Identifier: MIT
"""Filter a PCM16 WAV in blocks using the installed Portable DSP C low-pass."""

import argparse
from functools import partial
import json
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_wav, process_pcm16_wav
from portable_dsp_low_pass import OnePoleLowPass
from portable_dsp_native import ABI_VERSION


def describe_low_pass_wav():
    cutoff = {"type": "number", "exclusiveMinimum": 0}
    return describe_pcm16_wav(
        "portable_dsp_wav_low_pass", "Apply a one-pole low-pass to a PCM16 WAV and write a new file.",
        {"abiVersion": ABI_VERSION, "requires": "one-pole-low-pass"},
        required={"cutoffHz": cutoff | {"description": "Cutoff in hertz, below half the input sample rate."}},
        optional={}, output={"cutoffHz": cutoff, "tailFrames": {"const": 0}},
    )


def process_low_pass_wav(library_path, source, destination, *, cutoff_hz, block_frames=DEFAULT_BLOCK_FRAMES):
    cutoff_hz = float(cutoff_hz)
    result = process_pcm16_wav(
        source, destination, prepare=partial(OnePoleLowPass, library_path, cutoff_hz=cutoff_hz),
        block_frames=block_frames,
    )
    return result | {"cutoffHz": cutoff_hz}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--cutoff-hz", type=float, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    if argv == ["--describe"]:
        print(json.dumps(describe_low_pass_wav()))
        return
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process_low_pass_wav(options.library, options.source, options.destination,
                                      cutoff_hz=options.cutoff_hz, block_frames=options.block_frames)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
