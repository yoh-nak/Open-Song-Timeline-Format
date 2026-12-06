# SPDX-License-Identifier: MIT
"""Shared WAV commands and descriptors for designed filters."""

import argparse
import json
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_wav, process_pcm16_or_pcm24_wav
from portable_dsp_biquad import Biquad
from portable_dsp_native import ABI_VERSION


def describe_cutoff_wav(name, description, native_feature):
    cutoff = {"type": "number", "exclusiveMinimum": 0}
    return _describe_filter_wav(
        name, description, native_feature,
        {"cutoffHz": cutoff | {"description": "Cutoff in hertz, below half the input sample rate."}},
    )


def describe_centered_biquad_wav(name, description, native_feature, *, q_description, extra):
    settings = {
        "centerHz": {"type": "number", "exclusiveMinimum": 0, "description": "Center in Hz, below input Nyquist."},
        "qualityFactor": {"type": "number", "exclusiveMinimum": 0, "description": q_description},
    } | extra
    return _describe_filter_wav(name, description, native_feature, settings)


def _describe_filter_wav(name, description, native_feature, settings):
    extensible = sys.version_info >= (3, 12)
    if extensible:
        description += " Also accepts WAVE_FORMAT_EXTENSIBLE 24-in-32 PCM and writes packed PCM24."
    descriptor = describe_pcm16_wav(
        name, description,
        {"abiVersion": ABI_VERSION, "requires": native_feature},
        required=settings, optional={}, output=settings | {"tailFrames": {"const": 0}},
    )
    audio = {"container": "riff-wave", "encoding": "pcm-s16le",
             "encodings": ["pcm-s16le", "pcm-s24le"], "channels": [1, 2]}
    descriptor["audio"].update(audio | {"sampleFormats": ["pcm16", "pcm24"]})
    descriptor["outputAudio"] = audio
    formats = "PCM16 or packed PCM24"
    descriptor["outputSchema"]["properties"]["sampleBits"] = {"const": 24}
    if extensible:
        descriptor["audio"]["sampleFormats"].append("pcm24-in-32")
        descriptor["audio"]["inputOnlyEncodings"] = ["pcm-s24-in-s32le"]
        descriptor["outputSchema"]["properties"]["sourceContainerBits"] = {"const": 32}
        formats = "PCM16, packed PCM24 or 24-in-32 PCM"
    descriptor["inputSchema"]["properties"]["source"]["description"] = f"Input {formats} WAV path."
    return descriptor


def process_designed_biquad_wav(library_path, source, destination, *, design, settings, block_frames):
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        coefficients = design(library_path, sample_rate_hz=sample_rate_hz, **settings)
        return Biquad(library_path, sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames,
                      channels=channels, coefficients=coefficients)

    return process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames)


def run_centered_wav_cli(description, describe, process, argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv == ["--describe"]:
        print(json.dumps(describe()))
        return
    parser = argparse.ArgumentParser(description=description)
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
        result = process(options.library, options.source, options.destination,
                         center_hz=options.center_hz, quality_factor=options.quality_factor,
                         block_frames=options.block_frames)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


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
