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
from portable_dsp_pcm_preview import describe_pcm_plan_preview


def describe_cutoff_wav(name, description, native_feature):
    cutoff = {"type": "number", "exclusiveMinimum": 0}
    descriptor = _describe_filter_wav(
        name, description, native_feature,
        {"cutoffHz": cutoff | {"description": "Cutoff in hertz, below half the input sample rate."}},
    )
    frames = {"type": "integer", "minimum": 0}
    descriptor["inputSchema"]["properties"].update(
        startFrame=frames | {"description": "First source frame to write. Defaults to zero."},
        frameCount=frames | {"description": "Number of frames to write. Defaults to the remaining frames."},
    )
    descriptor["outputSchema"]["properties"].update(startFrame=frames, frameCount=frames)
    descriptor["outputSchema"]["dependentRequired"] = {"startFrame": ["frameCount"], "frameCount": ["startFrame"]}
    return descriptor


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


def prepare_designed_biquad(library_path, *, design, settings):
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        coefficients = design(library_path, sample_rate_hz=sample_rate_hz, **settings)
        return Biquad(library_path, sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames,
                      channels=channels, coefficients=coefficients)

    return prepare


def process_designed_biquad_wav(library_path, source, destination, *, design, settings, block_frames,
                                start_frame=None, frame_count=None):
    prepare = prepare_designed_biquad(library_path, design=design, settings=settings)
    return process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     start_frame=start_frame, frame_count=frame_count)


def describe_fixed_cutoff_preview(renderer, *, name, filter_name):
    return describe_pcm_plan_preview(renderer, name=name, plan_fields=("cutoffHz",),
                                     description=f"Measure WAV peak and RMS before and after a fixed {filter_name} filter.")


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


def run_cutoff_wav_cli(description, describe, process, argv=None, *, fixed_preview, retune=None, plan=None,
                       preview=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination", nargs="?")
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
        if argv == ["--describe-plan"]:
            print(json.dumps(plan[0]()))
            return
    parser.add_argument("--start-frame", type=int, help="First source frame to write.")
    parser.add_argument("--frame-count", type=int, help="Number of source frames to write.")
    if argv == ["--describe"]:
        print(json.dumps(describe()))
        return
    if argv == ["--describe-fixed-preview"]:
        print(json.dumps(fixed_preview[0]()))
        return
    parser.add_argument("--describe-fixed-preview", action="store_true", help="Print the fixed cutoff preview descriptor.")
    parser.add_argument("--preview", action="store_true", help="Measure the filter without writing a WAV.")
    parser.add_argument("--frames-per-window", type=int)
    parser.add_argument("--include-clipping", action="store_true")
    if preview is not None:
        if argv == ["--describe-preview"]:
            print(json.dumps(preview[0]()))
            return
        parser.add_argument("--include-input-identities", action="store_true",
                            help="Return the identities of the WAV, cutoff plan and selection.")
        parser.add_argument("--expected-input-identities", type=Path,
                            help="Require the inputIdentities JSON object returned by a preview.")
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    if retune is not None and options.describe_retune:
        parser.error("--describe-retune must be used on its own")
    if plan is not None and options.describe_plan:
        parser.error("--describe-plan must be used on its own")
    if options.describe_fixed_preview:
        parser.error("--describe-fixed-preview must be used on its own")
    measure = options.preview
    if measure and options.destination is not None:
        parser.error("--preview takes no destination")
    if not measure and options.destination is None:
        parser.error("a destination is required for rendering")
    if not measure and (options.frames_per_window is not None or options.include_clipping):
        parser.error("measurement options require --preview")
    use_plan = plan is not None and options.cutoff_plan is not None
    if preview is not None:
        if options.include_input_identities and (not measure or not use_plan):
            parser.error("--include-input-identities requires --preview and --cutoff-plan")
        if options.expected_input_identities and (measure or options.cutoff_plan is None):
            parser.error("--expected-input-identities requires rendering with --cutoff-plan")
    settings = {}
    selection = {"start_frame": options.start_frame, "frame_count": options.frame_count}
    if retune is not None and (options.change_frame is not None or options.target_cutoff_hz is not None):
        if options.change_frame is None or options.target_cutoff_hz is None:
            parser.error("--change-frame and --target-cutoff-hz must be supplied together")
        if measure:
            parser.error("Use --cutoff-plan to preview a cutoff change.")
        process = retune[1]
        settings = {"change_frame": options.change_frame, "target_cutoff_hz": options.target_cutoff_hz}
        if any(value is not None for value in selection.values()):
            parser.error("Use --cutoff-plan to combine a cutoff change with frame selection.")
    try:
        if use_plan:
            if settings:
                parser.error("--cutoff-plan cannot be combined with a single cutoff change")
            process = plan[1]
            settings = {"changes": json.loads(options.cutoff_plan.read_text(encoding="utf-8")), **selection}
        elif not settings:
            settings = selection
        if measure:
            measure_filter = fixed_preview[1]
            if use_plan:
                measure_filter = preview[1]
                settings["include_input_identities"] = options.include_input_identities
            result = measure_filter(options.library, options.source, cutoff_hz=options.cutoff_hz,
                                    block_frames=options.block_frames, frames_per_window=options.frames_per_window,
                                    include_clipping=options.include_clipping, **settings)
        else:
            if preview is not None and options.expected_input_identities:
                expected = json.loads(options.expected_input_identities.read_text(encoding="utf-8"))
                if not isinstance(expected, dict):
                    raise ValueError("Expected an inputIdentities JSON object.")
                settings["expected_input_identities"] = expected
            result = process(options.library, options.source, options.destination,
                             cutoff_hz=options.cutoff_hz, block_frames=options.block_frames, **settings)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))
