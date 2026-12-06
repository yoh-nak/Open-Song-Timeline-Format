# SPDX-License-Identifier: MIT
"""Boost or cut a frequency band in a PCM16 WAV with standalone Portable DSP."""

import argparse
import json
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_wav, process_pcm16_wav
from portable_dsp_biquad import Biquad, design_peaking_eq
from portable_dsp_native import ABI_VERSION


def describe_peaking_eq_wav():
    settings = {
        "centerHz": {"type": "number", "exclusiveMinimum": 0, "description": "Center in Hz, below input Nyquist."},
        "qualityFactor": {"type": "number", "exclusiveMinimum": 0, "description": "Audio EQ Cookbook peaking Q."},
        "gainDb": {"type": "number", "description": "Signed gain at the center in dB. Zero produces bypass."},
    }
    return describe_pcm16_wav(
        "portable_dsp_wav_peaking_eq", "Apply a bell EQ to PCM16 and write a new WAV.",
        {"abiVersion": ABI_VERSION, "requires": "peaking-eq"},
        required=settings, optional={}, output=settings | {"tailFrames": {"const": 0}},
    )


def process_peaking_eq_wav(library_path, source, destination, *, center_hz, quality_factor, gain_db,
                           block_frames=DEFAULT_BLOCK_FRAMES):
    """Filter a new WAV at the source sample rate without extending its duration."""
    center_hz, quality_factor, gain_db = map(float, (center_hz, quality_factor, gain_db))

    def prepare(*, sample_rate_hz, max_block_frames, channels):
        coefficients = design_peaking_eq(library_path, sample_rate_hz=sample_rate_hz, center_hz=center_hz,
                                         quality_factor=quality_factor, gain_db=gain_db)
        return Biquad(library_path, sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames,
                      channels=channels, coefficients=coefficients)

    result = process_pcm16_wav(source, destination, prepare=prepare, block_frames=block_frames)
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
