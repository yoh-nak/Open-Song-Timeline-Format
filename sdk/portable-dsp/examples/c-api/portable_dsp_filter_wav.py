# SPDX-License-Identifier: MIT
"""Shared WAV commands and descriptors for designed filters."""

import argparse
import json
import operator
from pathlib import Path
import sys
import wave

from pcm16_wav import (
    DEFAULT_BLOCK_FRAMES, _open_pcm_wav, describe_pcm16_or_pcm24_wav, process_pcm16_or_pcm24_wav,
    resolve_pcm_frame_range,
)
from portable_dsp_biquad import Biquad
from portable_dsp_native import ABI_VERSION
from portable_dsp_pcm_preview import describe_pcm_plan_preview, measure_pcm_plan
from portable_dsp_wav_identity import check_measurement_stamp, read_measurement_json, wav_snapshot

REJECT_CLIPPING_OPTION = {"type": "boolean", "default": False,
                          "description": "Refuse the export if any selected sample would exceed the output PCM range."}
INCLUDE_CLIPPING_OPTION = {"type": "boolean", "default": False,
                           "description": "Report the number of samples clamped on each output channel."}
CLIPPED_SAMPLES = {"type": "array", "minItems": 1, "maxItems": 2,
                   "items": {"type": "integer", "minimum": 0}}


def _filter_identity_schema(filter_name, settings):
    def object_schema(properties):
        return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}

    source = object_schema({"name": {"type": "string", "minLength": 1},
                            "byteLength": {"type": "integer", "minimum": 1},
                            "sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"}})
    frames = {"type": "integer", "minimum": 0}
    return object_schema({"source": source, "filter": {"const": filter_name},
                          **settings, "startFrame": frames, "frameCount": frames})


def describe_cutoff_wav(name, description, native_feature):
    cutoff = {"type": "number", "exclusiveMinimum": 0}
    return _describe_filter_wav(
        name, description, native_feature,
        {"cutoffHz": cutoff | {"description": "Cutoff in hertz, below half the input sample rate."}},
    )


def describe_centered_biquad_wav(name, description, native_feature, *, q_description=None, extra):
    settings = {
        "centerHz": {"type": "number", "exclusiveMinimum": 0, "description": "Center in Hz, below input Nyquist."},
    }
    if q_description is not None:
        settings["qualityFactor"] = {"type": "number", "exclusiveMinimum": 0, "description": q_description}
    return _describe_filter_wav(name, description, native_feature, settings | extra)


def _describe_filter_wav(name, description, native_feature, settings):
    frames = {"type": "integer", "minimum": 0}
    descriptor = describe_pcm16_or_pcm24_wav(
        name, description,
        {"abiVersion": ABI_VERSION, "requires": native_feature},
        required=settings, optional={
            "startFrame": frames | {"description": "First source frame to write. Defaults to zero."},
            "frameCount": frames | {"description": "Number of frames to write. Defaults to the remaining frames."},
            "rejectClipping": REJECT_CLIPPING_OPTION,
            "includeClipping": INCLUDE_CLIPPING_OPTION,
            "expectedInputIdentities": _filter_identity_schema(native_feature, settings),
        }, output=settings | {"tailFrames": {"const": 0}},
    )
    descriptor["outputSchema"]["properties"].update(startFrame=frames, frameCount=frames, clippedSamples=CLIPPED_SAMPLES)
    descriptor["outputSchema"]["dependentRequired"] = {"startFrame": ["frameCount"], "frameCount": ["startFrame"]}
    return descriptor


def prepare_designed_biquad(library_path, *, design, settings):
    def prepare(*, sample_rate_hz, max_block_frames, channels):
        coefficients = design(library_path, sample_rate_hz=sample_rate_hz, **settings)
        return Biquad(library_path, sample_rate_hz=sample_rate_hz, max_block_frames=max_block_frames,
                      channels=channels, coefficients=coefficients)

    return prepare


def _biquad_parameters(settings):
    names = {"center_hz": "centerHz", "quality_factor": "qualityFactor", "gain_db": "gainDb"}
    return {names[key]: value for key, value in settings.items()}


def process_designed_biquad_wav(library_path, source, destination, *, design, filter_name, settings, block_frames,
                                start_frame, frame_count, reject_clipping, include_clipping, expected_input_identities):
    prepare = prepare_designed_biquad(library_path, design=design, settings=settings)
    return render_fixed_filter(source, destination, prepare=prepare, filter_name=filter_name,
                                parameters=_biquad_parameters(settings), block_frames=block_frames,
                                start_frame=start_frame, frame_count=frame_count, reject_clipping=reject_clipping,
                                include_clipping=include_clipping, expected_input_identities=expected_input_identities)


def describe_centered_preview(renderer, *, name, effect, accepts_gain=False, accepts_quality_factor=True):
    fields = ["centerHz"]
    if accepts_quality_factor:
        fields.append("qualityFactor")
    if accepts_gain:
        fields.append("gainDb")
    return _describe_filter_preview(renderer, name=name, fields=fields,
                                    description=f"Measure WAV peak and RMS before and after {effect}.")


def preview_designed_biquad_wav(library_path, source, *, design, filter_name, settings, block_frames,
                                start_frame, frame_count, frames_per_window, include_clipping, include_input_identities):
    prepare = prepare_designed_biquad(library_path, design=design, settings=settings)
    return preview_fixed_filter(source, prepare=prepare, filter_name=filter_name, parameters=_biquad_parameters(settings),
                                 block_frames=block_frames, frames_per_window=frames_per_window,
                                 include_clipping=include_clipping, start_frame=start_frame, frame_count=frame_count,
                                 include_input_identities=include_input_identities)


def describe_fixed_cutoff_preview(renderer, *, name, filter_name):
    return _describe_filter_preview(renderer, name=name, fields=("cutoffHz",),
                                    description=f"Measure WAV peak and RMS before and after a fixed {filter_name} filter.")


def _describe_filter_preview(renderer, *, name, fields, description):
    descriptor = describe_pcm_plan_preview(renderer, name=name, plan_fields=fields, description=description)
    descriptor["inputSchema"]["properties"]["includeInputIdentities"] = {"type": "boolean", "default": False}
    descriptor["outputSchema"]["properties"]["inputIdentities"] = renderer["inputSchema"]["properties"]["expectedInputIdentities"]
    return descriptor


def _filter_identity(source, filter_name, parameters, first, count):
    return {"source": source, "filter": filter_name, **parameters, "startFrame": first, "frameCount": count}


def render_fixed_filter(source, destination, *, prepare, filter_name, parameters, block_frames,
                        start_frame, frame_count, expected_input_identities, reject_clipping, include_clipping):
    inspect_staged = None
    if expected_input_identities is not None:
        source = Path(source)
        stamp, identity = wav_snapshot(source)
        with _open_pcm_wav(source, (2, 3, 4)) as (wav, _, _, _):
            first, count = resolve_pcm_frame_range(wav.getnframes(), start_frame, frame_count)
        if (expected_input_identities != _filter_identity(identity, filter_name, parameters, first, count)
                or any(type(expected_input_identities[key]) is bool for key in (*parameters, "startFrame", "frameCount"))):
            raise ValueError("The WAV, filter, parameters or frame range does not match the preview input identities.")

        def inspect_staged(_output):
            check_measurement_stamp(source, stamp, operation="fixed filter render")

    result = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                        start_frame=start_frame, frame_count=frame_count, inspect_staged=inspect_staged,
                                        reject_clipping=reject_clipping, include_clipping=include_clipping)
    return result | parameters


def preview_fixed_filter(source, *, prepare, filter_name, parameters, block_frames, frames_per_window,
                         include_clipping, start_frame, frame_count, include_input_identities):
    source = Path(source)
    snapshot = wav_snapshot(source) if include_input_identities else None
    result = measure_pcm_plan(source, prepare=prepare, block_frames=operator.index(block_frames),
                              frames_per_window=frames_per_window, include_clipping=include_clipping,
                              start_frame=start_frame, frame_count=frame_count)
    if snapshot is not None:
        stamp, identity = snapshot
        check_measurement_stamp(source, stamp, operation="fixed filter preview")
        result["inputIdentities"] = _filter_identity(
            identity, filter_name, parameters, result.get("startFrame", 0), result.get("frameCount", result["sourceFrames"]),
        )
    return result


def run_centered_wav_cli(description, describe, process, argv=None, *, preview, accepts_gain=False,
                         accepts_quality_factor=True):
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv == ["--describe"]:
        print(json.dumps(describe()))
        return
    if argv == ["--describe-preview"]:
        print(json.dumps(preview[0]()))
        return
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("--describe", action="store_true", help="Print the JSON descriptor without loading a library.")
    parser.add_argument("--describe-preview", action="store_true", help="Print the read-only preview descriptor.")
    parser.add_argument("library")
    parser.add_argument("source")
    parser.add_argument("destination", nargs="?")
    parser.add_argument("--center-hz", type=float, required=True)
    if accepts_quality_factor:
        parser.add_argument("--quality-factor", type=float, required=True)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--start-frame", type=int, help="First source frame to write.")
    parser.add_argument("--frame-count", type=int, help="Number of source frames to write.")
    parser.add_argument("--reject-clipping", action="store_true", help="Fail instead of clamping during export.")
    parser.add_argument("--include-clipping", action="store_true", help="Report clamped samples by output channel.")
    parser.add_argument("--preview", action="store_true", help="Measure the filter without writing a WAV.")
    parser.add_argument("--frames-per-window", type=int)
    parser.add_argument("--include-input-identities", action="store_true")
    parser.add_argument("--expected-input-identities", type=Path)
    if accepts_gain:
        parser.add_argument("--gain-db", type=float, required=True)
    options = parser.parse_args(argv)
    if options.describe:
        parser.error("--describe must be used on its own")
    if options.describe_preview:
        parser.error("--describe-preview must be used on its own")
    if options.preview and (options.destination is not None or options.reject_clipping or options.expected_input_identities):
        parser.error("Exclude the destination and render-only options when using --preview.")
    if not options.preview and (options.destination is None or options.frames_per_window is not None
                                or options.include_input_identities):
        parser.error("Rendering requires a destination. Measurement windows and identity capture require --preview.")
    settings = {"center_hz": options.center_hz, "block_frames": options.block_frames, "start_frame": options.start_frame,
                "frame_count": options.frame_count, "include_clipping": options.include_clipping}
    if accepts_quality_factor:
        settings["quality_factor"] = options.quality_factor
    if accepts_gain:
        settings["gain_db"] = options.gain_db
    try:
        if options.preview:
            result = preview[1](options.library, options.source, frames_per_window=options.frames_per_window,
                                include_input_identities=options.include_input_identities, **settings)
        else:
            expected = read_measurement_json(options.expected_input_identities) if options.expected_input_identities else None
            if options.expected_input_identities and not isinstance(expected, dict):
                raise ValueError("Expected an inputIdentities JSON object.")
            result = process(options.library, options.source, options.destination,
                             reject_clipping=options.reject_clipping, expected_input_identities=expected, **settings)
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
    parser.add_argument("--reject-clipping", action="store_true", help="Fail instead of clamping during export.")
    parser.add_argument("--include-input-identities", action="store_true",
                        help="Return the identities of the WAV, filter settings and selection.")
    parser.add_argument("--expected-input-identities", type=Path,
                        help="Require the inputIdentities JSON object returned by a preview.")
    if preview is not None:
        if argv == ["--describe-preview"]:
            print(json.dumps(preview[0]()))
            return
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
    if not measure and (options.frames_per_window is not None or options.include_input_identities):
        parser.error("measurement options require --preview")
    if measure and options.expected_input_identities:
        parser.error("--expected-input-identities requires rendering")
    if measure and options.reject_clipping:
        parser.error("Use --include-clipping during preview and --reject-clipping during rendering.")
    use_plan = plan is not None and options.cutoff_plan is not None
    settings = {}
    selection = {"start_frame": options.start_frame, "frame_count": options.frame_count}
    if retune is not None and (options.change_frame is not None or options.target_cutoff_hz is not None):
        if options.change_frame is None or options.target_cutoff_hz is None:
            parser.error("--change-frame and --target-cutoff-hz must be supplied together")
        if measure:
            parser.error("Use --cutoff-plan to preview a cutoff change.")
        process = retune[1]
        settings = {"change_frame": options.change_frame, "target_cutoff_hz": options.target_cutoff_hz}
        if options.expected_input_identities or any(value is not None for value in selection.values()):
            parser.error("Use --cutoff-plan to combine a cutoff change with frame selection or input identities.")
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
            result = measure_filter(options.library, options.source, cutoff_hz=options.cutoff_hz,
                                    block_frames=options.block_frames, frames_per_window=options.frames_per_window,
                                    include_clipping=options.include_clipping,
                                    include_input_identities=options.include_input_identities, **settings)
        else:
            if options.expected_input_identities:
                expected = read_measurement_json(options.expected_input_identities)
                if not isinstance(expected, dict):
                    raise ValueError("Expected an inputIdentities JSON object.")
                settings["expected_input_identities"] = expected
            result = process(options.library, options.source, options.destination,
                             cutoff_hz=options.cutoff_hz, block_frames=options.block_frames,
                             reject_clipping=options.reject_clipping, include_clipping=options.include_clipping, **settings)
    except (OSError, ArithmeticError, ValueError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))
