# SPDX-License-Identifier: MIT
"""Boost or cut a band in a PCM16 or packed PCM24 WAV with standalone Portable DSP."""

import argparse
import json
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES
from portable_dsp_biquad import design_peaking_eq
from portable_dsp_filter_wav import describe_centered_biquad_wav, process_designed_biquad_wav


def describe_peaking_eq_wav():
    return describe_centered_biquad_wav(
        "portable_dsp_wav_peaking_eq", "Apply a bell EQ to a PCM16 or packed PCM24 WAV.", "peaking-eq",
        q_description="Audio EQ Cookbook peaking Q.",
        extra={"gainDb": {"type": "number", "description": "Signed gain at the center in dB. Zero produces bypass."}},
    )


def process_peaking_eq_wav(library_path, source, destination, *, center_hz, quality_factor, gain_db,
                           block_frames=DEFAULT_BLOCK_FRAMES):
    """Filter a new WAV at the source sample rate without extending its duration."""
    center_hz, quality_factor, gain_db = map(float, (center_hz, quality_factor, gain_db))

    result = process_designed_biquad_wav(library_path, source, destination, design=design_peaking_eq,
                                        settings={"center_hz": center_hz, "quality_factor": quality_factor, "gain_db": gain_db},
                                        block_frames=block_frames)
    return result | {"centerHz": center_hz, "qualityFactor": quality_factor, "gainDb": gain_db}


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv == ["--describe"]:
        print(json.dumps(describe_peaking_eq_wav()))
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--center-hz", type=float, required=True)
    parser.add_argument("--quality-factor", type=float, required=True)
    parser.add_argument("--gain-db", type=float, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    try:
        result = process_peaking_eq_wav(options.library, options.source, options.destination,
                                        center_hz=options.center_hz, quality_factor=options.quality_factor,
                                        gain_db=options.gain_db, block_frames=options.block_frames)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
