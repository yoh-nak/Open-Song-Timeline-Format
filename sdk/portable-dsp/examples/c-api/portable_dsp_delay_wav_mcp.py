# SPDX-License-Identifier: MIT
"""Expose independent Portable DSP WAV processors through local MCP stdio."""

import argparse
import asyncio
import json
import os
from pathlib import Path
import sys
import wave

from jsonschema import Draft202012Validator
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from pcm16_wav import PcmClippingError
from portable_dsp_band_pass_wav import (
    describe_band_pass_preview, describe_band_pass_wav, preview_band_pass_wav, process_band_pass_wav,
)
from portable_dsp_compressor_wav import (
    check_sidechain_curve_wav, describe_compressor_wav, describe_sidechain_curve_check, process_compressor_wav,
    check_sidechain_wav, describe_sidechain_check,
    normalize_sidechain_curve_frames,
)
from portable_dsp_delay import FixedDelay
from portable_dsp_delay_wav import describe_delay_wav, process_delay_wav
from portable_dsp_fir_wav import describe_fir_wav, process_fir_wav
from portable_dsp_gain_plan_wav import (
    check_gain_plan_wav, describe_gain_plan_check, describe_gain_plan_preview, describe_gain_plan_wav,
    preview_gain_plan_wav, process_gain_plan_wav,
)
from portable_dsp_gain_smoother import supports_gain_smoother
from portable_dsp_hard_clip_wav import describe_hard_clip_wav, process_hard_clip_wav
from portable_dsp_high_pass_wav import (
    describe_high_pass_preview, describe_high_pass_wav, preview_high_pass_wav, process_high_pass_wav,
)
from portable_dsp_high_shelf_wav import (
    describe_high_shelf_preview, describe_high_shelf_wav, preview_high_shelf_wav, process_high_shelf_wav,
)
from portable_dsp_tanh_wav import describe_tanh_wav, process_tanh_wav
from portable_dsp_low_pass_wav import (
    describe_low_pass_plan_preview, describe_low_pass_plan_wav, describe_low_pass_retune_wav, describe_low_pass_wav,
    describe_low_pass_preview, preview_low_pass_plan_wav, preview_low_pass_wav, process_low_pass_plan_wav,
    process_low_pass_retune_wav, process_low_pass_wav,
)
from portable_dsp_low_shelf_wav import (
    describe_low_shelf_preview, describe_low_shelf_wav, preview_low_shelf_wav, process_low_shelf_wav,
)
from portable_dsp_notch_wav import describe_notch_preview, describe_notch_wav, preview_notch_wav, process_notch_wav
from portable_dsp_peaking_eq_wav import (
    describe_peaking_eq_preview, describe_peaking_eq_wav, preview_peaking_eq_wav, process_peaking_eq_wav,
)
from portable_dsp_planar_chain_wav import (
    describe_planar_chain_wav, describe_planar_chain_wav_budget, describe_planar_chain_wav_preview,
    inspect_planar_chain_wav_budget, preview_planar_chain_wav, process_planar_chain_wav,
)
from portable_dsp_sample_peak_limiter_wav import describe_sample_peak_limiter_wav, process_sample_peak_limiter_wav
from portable_dsp_sine_voice import sine_event_capabilities
from portable_dsp_sine_voice_wav import (describe_sine_delay_send_wav, describe_sine_voice_pool_wav,
                                         describe_sine_voice_wav, render_sine_delay_send_wav,
                                         render_sine_voice_pool_wav, render_sine_voice_wav)
from portable_dsp_native import load_library
from portable_dsp_wav_identity import audio_name


def error_result(code):
    payload = {"errorVersion": 1, "code": code}
    return types.CallToolResult(content=[types.TextContent(type="text", text=json.dumps(payload))],
                                structuredContent=payload, isError=True)


def available_operations(library):
    with FixedDelay(library, sample_rate_hz=48000, max_block_frames=1, channels=1, delay_frames=1):
        pass
    operations = [(describe_delay_wav(), process_delay_wav, {
        "delay_frames": "delayFrames", "block_frames": "blockFrames", "include_tail": "includeTail",
    })]
    backend = load_library(library)
    if supports_gain_smoother(library):
        operations.append((describe_gain_plan_wav(), process_gain_plan_wav,
                           {"plan": "gainPlan", "block_frames": "blockFrames", "reject_clipping": "rejectClipping",
                            "start_frame": "startFrame", "frame_count": "frameCount",
                            "expected_input_identities": "expectedInputIdentities"}))
        operations.append((describe_gain_plan_check(), lambda _library, source, **options: check_gain_plan_wav(source, **options),
                           {"plan": "gainPlan"}))
        operations.append((describe_gain_plan_preview(), preview_gain_plan_wav,
                           {"plan": "gainPlan", "block_frames": "blockFrames", "frames_per_window": "framesPerWindow",
                            "include_clipping": "includeClipping", "start_frame": "startFrame", "frame_count": "frameCount",
                            "include_input_identities": "includeInputIdentities"}))
    for symbol, describe, processor in (
        ("portable_dsp_c_process_hard_clip", describe_hard_clip_wav, process_hard_clip_wav),
        ("portable_dsp_c_process_tanh_saturation", describe_tanh_wav, process_tanh_wav),
    ):
        if hasattr(backend, symbol):
            operations.append((describe(), processor, {
                "drive": "drive", "ceiling": "ceiling", "mix": "mix", "block_frames": "blockFrames",
            }))
    cutoff_fields = {"cutoff_hz": "cutoffHz"}
    range_fields = {"start_frame": "startFrame", "frame_count": "frameCount"}
    fixed_cutoff_fields = cutoff_fields | range_fields
    render_clipping_fields = {"reject_clipping": "rejectClipping", "include_clipping": "includeClipping"}
    fixed_render_fields = fixed_cutoff_fields | render_clipping_fields | {"expected_input_identities": "expectedInputIdentities"}
    measurement_fields = {"frames_per_window": "framesPerWindow", "include_clipping": "includeClipping"}
    preview_fields = fixed_cutoff_fields | measurement_fields | {"include_input_identities": "includeInputIdentities"}
    center_fields = {"center_hz": "centerHz", "quality_factor": "qualityFactor"} | range_fields
    center_render_fields = center_fields | render_clipping_fields | {"expected_input_identities": "expectedInputIdentities"}
    center_preview_fields = center_fields | measurement_fields | {"include_input_identities": "includeInputIdentities"}
    shelf_fields = {"center_hz": "centerHz", "gain_db": "gainDb"} | range_fields
    for processor, extra_symbols, describe, process, fields in (
        ("low_pass", (), describe_low_pass_wav, process_low_pass_wav, fixed_render_fields),
        ("low_pass", (), describe_low_pass_preview, preview_low_pass_wav, preview_fields),
        ("biquad", ("portable_dsp_c_design_first_order_high_pass",), describe_high_pass_wav, process_high_pass_wav,
         fixed_render_fields),
        ("biquad", ("portable_dsp_c_design_first_order_high_pass",), describe_high_pass_preview, preview_high_pass_wav,
         preview_fields),
        ("biquad", ("portable_dsp_c_design_peaking_eq",), describe_peaking_eq_wav, process_peaking_eq_wav,
         center_render_fields | {"gain_db": "gainDb"}),
        ("biquad", ("portable_dsp_c_design_peaking_eq",), describe_peaking_eq_preview, preview_peaking_eq_wav,
         center_preview_fields | {"gain_db": "gainDb"}),
        ("biquad", ("portable_dsp_c_design_notch",), describe_notch_wav, process_notch_wav, center_render_fields),
        ("biquad", ("portable_dsp_c_design_notch",), describe_notch_preview, preview_notch_wav, center_preview_fields),
        ("biquad", ("portable_dsp_c_design_band_pass",), describe_band_pass_wav, process_band_pass_wav, center_render_fields),
        ("biquad", ("portable_dsp_c_design_band_pass",), describe_band_pass_preview, preview_band_pass_wav,
         center_preview_fields),
        ("biquad", ("portable_dsp_c_design_low_shelf",), describe_low_shelf_wav, process_low_shelf_wav,
         shelf_fields | render_clipping_fields | {"expected_input_identities": "expectedInputIdentities"}),
        ("biquad", ("portable_dsp_c_design_low_shelf",), describe_low_shelf_preview, preview_low_shelf_wav,
         shelf_fields | measurement_fields | {"include_input_identities": "includeInputIdentities"}),
        ("biquad", ("portable_dsp_c_design_high_shelf",), describe_high_shelf_wav, process_high_shelf_wav,
         shelf_fields | render_clipping_fields | {"expected_input_identities": "expectedInputIdentities"}),
        ("biquad", ("portable_dsp_c_design_high_shelf",), describe_high_shelf_preview, preview_high_shelf_wav,
         shelf_fields | measurement_fields | {"include_input_identities": "includeInputIdentities"}),
    ):
        symbols = tuple(f"portable_dsp_c_{processor}_{name}" for name in ("create", "process", "reset", "destroy"))
        if all(hasattr(backend, symbol) for symbol in (*symbols, *extra_symbols)):
            operations.append((describe(), process, fields | {"block_frames": "blockFrames"}))
    if all(hasattr(backend, f"portable_dsp_c_low_pass_{name}") for name in
           ("create", "process", "reset", "destroy", "set_cutoff")):
        operations.append((describe_low_pass_retune_wav(), process_low_pass_retune_wav, cutoff_fields | render_clipping_fields | {
            "change_frame": "changeFrame", "target_cutoff_hz": "targetCutoffHz", "block_frames": "blockFrames",
        }))
        plan_fields = cutoff_fields | {
            "changes": "changes", "block_frames": "blockFrames", "start_frame": "startFrame", "frame_count": "frameCount",
        }
        operations.append((describe_low_pass_plan_wav(), process_low_pass_plan_wav, plan_fields | render_clipping_fields | {
            "expected_input_identities": "expectedInputIdentities",
        }))
        operations.append((describe_low_pass_plan_preview(), preview_low_pass_plan_wav, plan_fields | {
            "frames_per_window": "framesPerWindow", "include_clipping": "includeClipping",
            "include_input_identities": "includeInputIdentities",
        }))
    if all(hasattr(backend, f"portable_dsp_c_fir_{name}") for name in ("create", "process", "reset", "destroy")):
        operations.append((describe_fir_wav(), process_fir_wav, {
            "coefficients": "coefficients", "block_frames": "blockFrames", "include_tail": "includeTail",
        }))
    compressor_symbols = ("create", "process", "reset", "destroy")
    if all(hasattr(backend, f"portable_dsp_c_compressor_{name}") for name in compressor_symbols):
        compressor_fields = {
            "threshold_db": "thresholdDb", "ratio": "ratio", "knee_db": "kneeDb", "attack_frames": "attackFrames",
            "release_frames": "releaseFrames", "makeup_db": "makeupDb", "block_frames": "blockFrames",
        }
        operations.append((describe_compressor_wav(), process_compressor_wav, compressor_fields))
        if hasattr(backend, "portable_dsp_c_compressor_process_sidechain"):
            compressor_fields = compressor_fields | {
                "detector_gain_db": "detectorGainDb", "expected_input_identities": "expectedInputIdentities",
            }
            operations.append((describe_compressor_wav(sidechain=True), process_compressor_wav, compressor_fields))
            operations.append((describe_sidechain_check(),
                               lambda _library, source, **options: check_sidechain_wav(source, **options), {}))
            curve_symbols = ("create_with_curve", "process_sidechain_curve_planar")
            if all(hasattr(backend, f"portable_dsp_c_compressor_{name}") for name in curve_symbols):
                operations.append((describe_compressor_wav(sidechain=True, curve=True), process_compressor_wav,
                                   compressor_fields | {"curve_plan": "curvePlan"}))
                operations.append((describe_sidechain_curve_check(),
                                   lambda _library, source, **options: check_sidechain_curve_wav(source, **options),
                                   {"curve_plan": "curvePlan", "include_merged_events": "includeMergedEvents",
                                    "include_input_identities": "includeInputIdentities"}))
    if all(hasattr(backend, f"portable_dsp_c_sample_peak_limiter_{name}") for name in ("create", "process", "reset", "destroy")):
        operations.append((describe_sample_peak_limiter_wav(), process_sample_peak_limiter_wav, {
            "ceiling_db": "ceilingDb", "release_frames": "releaseFrames", "block_frames": "blockFrames",
        }))
    lookahead_symbols = ("create_lookahead", "latency_frames", "drain", "process", "reset", "destroy")
    if all(hasattr(backend, f"portable_dsp_c_sample_peak_limiter_{name}") for name in lookahead_symbols):
        operations.append((describe_sample_peak_limiter_wav(lookahead=True), process_sample_peak_limiter_wav, {
            "ceiling_db": "ceilingDb", "release_frames": "releaseFrames", "block_frames": "blockFrames",
            "lookahead_frames": "lookaheadFrames", "max_history_bytes": "maxHistoryBytes",
        }))
        planar_symbols = (
            *(f"low_pass_{name}" for name in ("create", "process", "reset", "destroy", "process_planar")),
            "sample_peak_limiter_process_planar", "sample_peak_limiter_drain_planar",
        )
        if all(hasattr(backend, f"portable_dsp_c_{name}") for name in planar_symbols):
            planar_biquad = all(hasattr(backend, f"portable_dsp_c_biquad_{name}") for name in
                                ("create", "process", "reset", "destroy", "process_planar"))
            low_shelf = planar_biquad and hasattr(backend, "portable_dsp_c_design_low_shelf")
            high_shelf = planar_biquad and hasattr(backend, "portable_dsp_c_design_high_shelf")
            descriptor = describe_planar_chain_wav(low_shelf=low_shelf, high_shelf=high_shelf)
            parameters = {
                "ceiling_db": "ceilingDb", "block_frames": "blockFrames",
                "lookahead_frames": "lookaheadFrames", "max_history_bytes": "maxHistoryBytes",
            }
            if low_shelf:
                parameters["low_shelf"] = "lowShelf"
            if high_shelf:
                parameters["high_shelf"] = "highShelf"
            operations.append((descriptor, process_planar_chain_wav,
                               parameters | {"expected_input_identities": "expectedInputIdentities"}))
            operations.append((describe_planar_chain_wav_preview(low_shelf=low_shelf, high_shelf=high_shelf),
                               preview_planar_chain_wav, parameters | {"include_input_identities": "includeInputIdentities"}))
            operations.append((describe_planar_chain_wav_budget(), inspect_planar_chain_wav_budget, {
                "block_frames": "blockFrames", "max_history_bytes": "maxHistoryBytes",
            }))
    if all(hasattr(backend, f"portable_dsp_c_sine_voice_{name}") for name in ("create", "render", "reset", "destroy")):
        events = sine_event_capabilities(library, backend=backend)
        operations.append((describe_sine_voice_wav(**events), render_sine_voice_wav, {
            "program": "program", "block_frames": "blockFrames", "sample_bits": "sampleBits",
        }))
        operations.append((describe_sine_delay_send_wav(**events), render_sine_delay_send_wav, {
            "program": "program", "block_frames": "blockFrames", "delay_frames": "delayFrames",
            "dry_gain": "dryGain", "send_gain": "sendGain", "sample_bits": "sampleBits",
        }))
    if all(hasattr(backend, f"portable_dsp_c_sine_voice_pool_{name}") for name in ("create", "render", "reset", "destroy")):
        events = sine_event_capabilities(library, voice_pool=True, backend=backend)
        operations.append((describe_sine_voice_pool_wav(**events), render_sine_voice_pool_wav, {
            "program": "program", "block_frames": "blockFrames",
            "max_voices": "maxVoices", "max_storage_bytes": "maxStorageBytes", "sample_bits": "sampleBits",
        }))
    return operations


def describe_tool(descriptor):
    schema = descriptor["inputSchema"]
    read_only = descriptor.get("readOnly", False)
    for key in ("source", "destination"):
        if key in schema["properties"]:
            schema["properties"][key]["description"] = "WAV file name in the configured audio directory."
    if "sidechain" in schema["properties"]:
        schema["properties"]["sidechain"]["description"] = (
            "Detector WAV file name in the configured audio directory with the program's sample rate and frame count."
        )
    artifact = {
        "type": "object", "required": ["name", "mediaType"], "additionalProperties": False,
        "properties": {"name": {"type": "string", "minLength": 1}, "mediaType": {"const": "audio/wav"}},
    }
    formats = {}
    if "outputAudio" in descriptor:
        formats["output"] = descriptor["outputAudio"]
    if "audio" in descriptor and (formats or read_only):
        audio = descriptor["audio"]
        input_keys = ("container", "encoding", "encodings", "channels", "inputOnlyEncodings",
                      "extensibleValidBitsByContainerBits")
        formats["input"] = {key: audio[key] for key in input_keys if key in audio}
    output_schema = descriptor["outputSchema"]
    if not read_only:
        output_schema = {
            "type": "object", "required": ["artifact", "audioResult"], "additionalProperties": False,
            "properties": {"artifact": artifact, "audioResult": output_schema},
        }
    return types.Tool(
        name=descriptor["name"],
        description=descriptor["description"],
        _meta={"io.github.yoh-nak/portable-dsp-audio": formats} if formats else None,
        inputSchema=schema,
        outputSchema=output_schema,
        annotations=types.ToolAnnotations(
            readOnlyHint=read_only, destructiveHint=False, idempotentHint=read_only, openWorldHint=False,
        ),
    )


async def serve(library, directory):
    tools = {}
    for descriptor, processor, parameters in available_operations(library):
        tool = describe_tool(descriptor)
        tools[tool.name] = (tool, processor, parameters, Draft202012Validator(tool.inputSchema))
    server = Server("portable-dsp-wav-delay")

    @server.list_tools()
    async def list_tools():
        return [entry[0] for entry in tools.values()]

    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        if name not in tools:
            return error_result("unknown_tool")
        tool, processor, parameters, validation = tools[name]
        if not validation.is_valid(arguments):
            return error_result("invalid_request")
        file_fields = [key for key in ("source", "sidechain", "destination") if key in arguments]
        if not all(audio_name(arguments[key]) for key in file_fields):
            return error_result("invalid_audio_name")
        paths = {key: directory / arguments[key] for key in file_fields}
        destination = paths.get("destination")
        try:
            for key in ("source", "sidechain"):
                if key not in paths:
                    continue
                source = paths[key]
                if source.is_symlink() or source.resolve().parent != directory:
                    return error_result("invalid_audio_name")
                if not source.is_file():
                    return error_result("input_open")
            if destination is not None and os.path.lexists(destination):
                return error_result("output_open")
            options = {"sidechain": paths["sidechain"]} if "sidechain" in paths else {}
            for key, field in parameters.items():
                schema = tool.inputSchema["properties"][field]
                if field not in arguments and "default" not in schema:
                    continue
                value = arguments[field] if field in arguments else schema["default"]
                # JSON Schema counts 1.0 as an integer. Native frame parameters require an int.
                if schema["type"] == "integer":
                    value = int(value)
                elif field == "curvePlan":
                    value = normalize_sidechain_curve_frames(value)
                elif field == "gainPlan":
                    dimensions = {name: int(value[name]) for name in ("sampleRateHz", "channels", "frames")
                                  if name in value}
                    value = value | dimensions | {"events": [
                        event | {"frame": int(event["frame"]), "rampFrames": int(event["rampFrames"])}
                        for event in value["events"]
                    ]}
                options[key] = value
            positional = [paths[key] for key in ("source", "destination") if key in paths]
            result = await asyncio.to_thread(processor, library, *positional, **options)
        except FileExistsError:
            return error_result("output_open")
        except (EOFError, wave.Error):
            return error_result("invalid_wave")
        except PcmClippingError:
            return error_result("clipping_detected")
        except ValueError:
            return error_result("invalid_input")
        except (ArithmeticError, MemoryError, RuntimeError):
            return error_result("processing_failed")
        except OSError:
            return error_result("local_io_error")
        if destination is None:
            return result
        return {"artifact": {"name": destination.name, "mediaType": "audio/wav"}, "audioResult": result}

    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Installed Portable DSP C shared library")
    parser.add_argument("audio_directory", type=Path, help="Trusted existing directory for WAV files")
    options = parser.parse_args()
    try:
        library = options.library.resolve(strict=True)
        directory = options.audio_directory.resolve(strict=True)
        if not directory.is_dir():
            raise NotADirectoryError("Expected an existing audio directory.")
        asyncio.run(serve(library, directory))
    except (OSError, RuntimeError, ValueError, MemoryError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
