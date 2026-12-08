# SPDX-License-Identifier: MIT
"""Shared WAV commands and descriptors for designed filters."""

import argparse
import json
from pathlib import Path
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, describe_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav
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
    return describe_pcm16_or_pcm24_wav(
        name, description,
        {"abiVersion": ABI_VERSION, "requires": native_feature},
        required=settings, optional={}, output=settings | {"tailFrames": {"const": 0}},
    )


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


def run_cutoff_wav_cli(description, describe, process, argv=None, *, retune=None, plan=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--cutoff-hz", type=float, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    if retune is not None:
        parser.add_argument("--describe-retune", action="store_true", help="Print the retune descriptor.")
        parser.add_argument("--change-frame", type=int)
        parser.add_argument("--target-cutoff-hz", type=float)
        if argv == ["--describe-retune"]:
            print(json.dumps(retune[0]()))
            return
    if plan is not None:
        parser.add_argument("--describe-plan", action="store_true", help="Print the cutoff plan descriptor.")
        parser.add_argument("--cutoff-plan", type=Path, help="JSON array of cutoff changes by source frame.")
        parser.add_argument("--start-frame", type=int, help="First source frame to write with --cutoff-plan.")
        parser.add_argument("--frame-count", type=int, help="Number of source frames to write with --cutoff-plan.")
        if argv == ["--describe-plan"]:
            print(json.dumps(plan[0]()))
            return
    if argv == ["--describe"]:
        print(json.dumps(describe()))
        return
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    if retune is not None and options.describe_retune:
        parser.error("--describe-retune must be used on its own")
    if plan is not None and options.describe_plan:
        parser.error("--describe-plan must be used on its own")
    if (plan is not None and options.cutoff_plan is None
            and (options.start_frame is not None or options.frame_count is not None)):
        parser.error("--start-frame and --frame-count require --cutoff-plan")
    settings = {}
    if retune is not None and (options.change_frame is not None or options.target_cutoff_hz is not None):
        if options.change_frame is None or options.target_cutoff_hz is None:
            parser.error("--change-frame and --target-cutoff-hz must be supplied together")
        process = retune[1]
        settings = {"change_frame": options.change_frame, "target_cutoff_hz": options.target_cutoff_hz}
    try:
        if plan is not None and options.cutoff_plan is not None:
            if settings:
                parser.error("--cutoff-plan cannot be combined with a single cutoff change")
            process = plan[1]
            settings = {"changes": json.loads(options.cutoff_plan.read_text(encoding="utf-8")),
                        "start_frame": options.start_frame, "frame_count": options.frame_count}
        result = process(options.library, options.source, options.destination,
                         cutoff_hz=options.cutoff_hz, block_frames=options.block_frames, **settings)
    except (OSError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))
