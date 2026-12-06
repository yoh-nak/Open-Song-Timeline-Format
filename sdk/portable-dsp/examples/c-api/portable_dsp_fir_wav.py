# SPDX-License-Identifier: MIT
"""Apply a fixed FIR kernel to a PCM16 or PCM24 WAV and write a new file."""

import argparse
from functools import partial
import json
import math
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav
from portable_dsp_fir import Fir
from portable_dsp_native import ABI_VERSION


def describe_fir_wav():
    """Return the file operation descriptor without loading a native library."""
    return describe_pcm16_or_pcm24_wav(
        "portable_dsp_wav_fir", "Apply a finite impulse response to PCM16 or packed PCM24 and write a new WAV.",
        {"abiVersion": ABI_VERSION, "requires": "fixed-fir"},
        required={"coefficients": {"type": "array", "items": {"type": "number"}, "minItems": 1,
                                   "description": "Finite FIR coefficients in order of increasing sample delay."}},
        optional={"includeTail": {"type": "boolean", "default": False,
                                   "description": "Append one fewer frame than the number of coefficients for nonempty input."}},
        output={"coefficientCount": {"type": "integer", "minimum": 1}},
    )


def process_fir_wav(library_path, source, destination, *, coefficients,
                    block_frames=DEFAULT_BLOCK_FRAMES, include_tail=False):
    """Write a mono or stereo WAV and report the output frame count and kernel length."""
    kernel = tuple(coefficients)
    try:
        valid_kernel = bool(kernel) and all(type(value) in (int, float) and math.isfinite(value) for value in kernel)
    except OverflowError:
        valid_kernel = False
    if not valid_kernel:
        raise ValueError("Expected a nonempty array of finite FIR coefficients.")
    if type(include_tail) is not bool:
        raise ValueError("include_tail must be a boolean.")
    result = process_pcm16_or_pcm24_wav(
        source, destination, prepare=partial(Fir, library_path, coefficients=kernel),
        block_frames=block_frames, requested_tail_frames=len(kernel) - 1 if include_tail else 0,
    )
    return result | {"coefficientCount": len(kernel)}


def parse_coefficient_array(value):
    try:
        items = json.loads(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("Expected a JSON array of FIR coefficients.") from error
    if not isinstance(items, list):
        raise argparse.ArgumentTypeError("Expected a JSON array of FIR coefficients.")
    return items


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--coefficients-json", type=parse_coefficient_array, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--include-tail", action="store_true")
    if argv == ["--describe"]:
        print(json.dumps(describe_fir_wav()))
        return
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process_fir_wav(options.library, options.source, options.destination,
                                 coefficients=options.coefficients_json, block_frames=options.block_frames,
                                 include_tail=options.include_tail)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
