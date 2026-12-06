# SPDX-License-Identifier: MIT
"""Suppress a narrow frequency band in a PCM16 WAV with standalone Portable DSP."""

import argparse
import json
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_biquad import design_notch
from portable_dsp_filter_wav import describe_centered_biquad_wav, process_designed_biquad_wav


def describe_notch_wav():
    return describe_centered_biquad_wav(
        "portable_dsp_wav_notch", "Apply a notch filter to PCM16 and write a new WAV.", "notch",
        q_description="Positive Q. Higher values produce a narrower notch.", extra={},
    )


def process_notch_wav(library_path, source, destination, *, center_hz, quality_factor,
                      block_frames=DEFAULT_BLOCK_FRAMES):
    """Write a filtered WAV at the source sample rate and duration."""
    center_hz, quality_factor = map(float, (center_hz, quality_factor))
    result = process_designed_biquad_wav(library_path, source, destination, design=design_notch,
                                        settings={"center_hz": center_hz, "quality_factor": quality_factor},
                                        block_frames=block_frames)
    return result | {"centerHz": center_hz, "qualityFactor": quality_factor}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv == ["--describe"]:
        print(json.dumps(describe_notch_wav()))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--center-hz", type=float, required=True)
    parser.add_argument("--quality-factor", type=float, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process_notch_wav(options.library, options.source, options.destination,
                                   center_hz=options.center_hz, quality_factor=options.quality_factor,
                                   block_frames=options.block_frames)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
