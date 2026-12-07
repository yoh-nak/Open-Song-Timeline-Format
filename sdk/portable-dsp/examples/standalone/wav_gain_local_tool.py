# SPDX-License-Identifier: MIT
"""Expose WAV gain as a local JSON tool with a caller-selected audio directory."""

import argparse
import json
import ntpath
from pathlib import Path, PureWindowsPath
import stat
import sys

from wav_gain_client import ToolError, discover, invoke_operation, render
from wav_preview import PEAK_COMPARISON_VERSION, compare_peaks, read_rms, rms_difference, sample_bits


INSPECTION_FLAGS = {
    "includeDcOffset": ("--include-dc-offset", "Include the signed mean linear amplitude for each channel."),
    "includeCrestFactor": ("--include-crest-factor", "Include the sample peak divided by RMS for each channel."),
    "includePcm16Limits": ("--include-pcm16-limits", "Count samples at each PCM16 limit for each channel."),
    "includeStereoSimilarity": ("--include-stereo-similarity", "Compare aligned stereo samples over the measured range."),
    "includeMidSideRms": ("--include-mid-side-rms", "Measure stereo half-sum and half-difference RMS before rounding."),
    "includeMidSidePeak": ("--include-mid-side-peak", "Measure stereo half-sum and half-difference peaks before rounding."),
    "includeMidSidePeakFrames": ("--include-mid-side-peak-frames", "Find the first file frame of each nonzero Mid/Side peak."),
    "includeMidSideWindowPeaks": ("--include-mid-side-window-peaks", "Include Mid/Side peaks in each window. Requires framesPerWindow."),
    "includeMidSideWindowRms": ("--include-mid-side-window-rms", "Include Mid/Side RMS in each window. Requires framesPerWindow."),
    "includeStereoWindowSimilarity": (
        "--include-stereo-window-similarity", "Include stereo similarity in each window. Requires framesPerWindow.",
    ),
    "includeWindowDcOffset": (
        "--include-window-dc-offset", "Include per-channel DC offset in each window. Requires framesPerWindow.",
    ),
    "includeWindowRms": ("--include-window-rms", "Include per-channel linear RMS in each window. Requires framesPerWindow."),
    "includeWindowCrestFactor": (
        "--include-window-crest-factor", "Include per-channel crest factor in each window. Requires framesPerWindow.",
    ),
    "includeWindowPcm16Limits": (
        "--include-window-pcm16-limits", "Count per-channel PCM16 endpoints in each window. Requires framesPerWindow.",
    ),
    "includeWindowPeakFrames": (
        "--include-window-peak-frames", "Find the first file frame of each channel's nonzero peak in each window.",
    ),
}


def describe_inspection(descriptor):
    schema = {
        "type": "object",
        "properties": {"source": {"type": "string", "description": "Name of an input WAV in the audio directory."}},
        "required": ["source"],
        "additionalProperties": False,
    }
    parameters = descriptor["parameters"]
    for name, description in (
        ("startFrame", "Zero-based first frame of the requested range."),
        ("frameCount", "Number of frames to measure from startFrame."),
        ("framesPerWindow", "Return peak levels for windows of this width, with a short final window if needed."),
    ):
        if name in parameters:
            parameter = parameters[name]
            schema["properties"][name] = {
                "type": "integer", "minimum": parameter["minimum"], "maximum": parameter["maximum"],
                "description": description,
            }
    if {"startFrame", "frameCount"} <= parameters.keys():
        schema["dependentRequired"] = {"startFrame": ["frameCount"], "frameCount": ["startFrame"]}
    for name, (_, description) in INSPECTION_FLAGS.items():
        if name in parameters:
            schema["properties"][name] = parameters[name] | {"description": description}
    for name in (
        "includeMidSideWindowPeaks", "includeMidSideWindowRms", "includeStereoWindowSimilarity",
        "includeWindowDcOffset", "includeWindowRms", "includeWindowCrestFactor", "includeWindowPcm16Limits", "includeWindowPeakFrames",
    ):
        if name in parameters:
            schema.setdefault("dependentSchemas", {})[name] = {
                "if": {"properties": {name: {"const": True}}},
                "then": {"required": ["framesPerWindow"]},
            }
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    if "pcm-s24-in-s32le" in descriptor["audio"].get("inputOnlyEncodings", ()):
        widths += " or PCM24 in a 32-bit container"
    tool = {
        "toolVersion": 1,
        "name": "portable_dsp_wav_inspect",
        "description": f"Measure per-channel linear peak and RMS over a {widths} WAV in the audio directory.",
        "audio": descriptor["audio"],
        "inputSchema": schema,
        "resultVersion": descriptor["resultVersion"],
        "errorVersion": descriptor["errorVersion"],
    }
    if "maxWindows" in descriptor:
        tool["maxWindows"] = descriptor["maxWindows"]
    return tool


def describe_comparison(inspection):
    schema = inspection["inputSchema"].copy()
    schema.pop("dependentSchemas", None)
    if "maxWindows" not in inspection:
        raise ToolError("incompatible_descriptor")
    properties = {name: field for name, field in schema["properties"].items()
                  if name != "source" and name not in INSPECTION_FLAGS}
    properties["includeRms"] = {"type": "boolean", "description": "Include RMS changes over the measured range."}
    if "includeWindowRms" in schema["properties"]:
        properties["includeWindowRms"] = {
            "type": "boolean", "default": False, "description": "Include RMS changes in each aligned window.",
        }
    for name, description in (
        ("includeCrestFactor", "Include crest factor changes over the measured range."),
        ("includeWindowCrestFactor", "Include crest factor changes in each aligned window."),
    ):
        if name in schema["properties"]:
            properties[name] = schema["properties"][name] | {"description": description}
    if "includeWindowDcOffset" in schema["properties"]:
        properties["includeWindowDcOffset"] = {
            "type": "boolean", "default": False, "description": "Include DC offset changes in each aligned window.",
        }
    if "includeWindowPcm16Limits" in schema["properties"]:
        properties["includeWindowPcm16Limits"] = {
            "type": "boolean", "default": False, "description": "Include PCM16 limit count changes in each aligned window.",
        }
    if "includeWindowPeakFrames" in schema["properties"]:
        properties["includeWindowPeakFrames"] = {
            "type": "boolean", "default": False, "description": "Include peak frame positions and changes in each aligned window.",
        }
    if "includeStereoWindowSimilarity" in schema["properties"]:
        properties["includeStereoWindowSimilarity"] = {
            "type": "boolean", "default": False, "description": "Include stereo similarity changes in each aligned window.",
        }
    if "includeMidSideWindowRms" in schema["properties"]:
        properties["includeMidSideWindowRms"] = {
            "type": "boolean", "default": False, "description": "Include Mid/Side RMS changes in each aligned window.",
        }
    if "includeMidSideWindowPeaks" in schema["properties"]:
        properties["includeMidSideWindowPeaks"] = {
            "type": "boolean", "default": False, "description": "Include Mid/Side peak changes in each aligned window.",
        }
    for name, label in (("before", "original"), ("after", "processed")):
        properties[name] = {"type": "string", "description": f"Name of the {label} WAV in the audio directory."}
    return inspection | {
        "name": "portable_dsp_wav_compare_peaks",
        "description": "Compare aligned window peaks from two WAV files supported by the inspection tool.",
        "inputSchema": schema | {"properties": properties, "required": ["before", "after", "framesPerWindow"]},
        "resultVersion": PEAK_COMPARISON_VERSION,
    }


def describe_comparison_summary(inspection):
    schema = inspection["inputSchema"]
    names = {"before": {"type": "string", "description": "Original WAV file name."},
             "after": {"type": "string", "description": "Processed WAV file name."}}
    bounds = {key: schema["properties"][key] for key in ("startFrame", "frameCount") if key in schema["properties"]}
    request = {"type": "object", "properties": names | bounds, "required": list(names), "additionalProperties": False}
    if "dependentRequired" in schema:
        request["dependentRequired"] = schema["dependentRequired"]
    return {
        "toolVersion": inspection["toolVersion"], "name": "portable_dsp_wav_compare_summary",
        "description": "Compare peak and RMS levels over an aligned range of two WAV files.",
        "audio": inspection["audio"], "inputSchema": request,
        "resultVersion": 1, "errorVersion": inspection["errorVersion"],
    }


def wav_writer_metadata(descriptor):
    return {key: descriptor[key] for key in ("outputAudio", "inputCompatibility") if key in descriptor}


def describe_extraction(descriptor):
    inspection = describe_inspection(descriptor)
    properties = inspection["inputSchema"]["properties"]
    properties["destination"] = {"type": "string", "description": "Unused name for the output WAV."}
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    description = f"Copy a {widths} frame range to a new WAV in the audio directory at the original sample width."
    if "pcm-s24-in-s32le" in descriptor["audio"].get("inputOnlyEncodings", ()):
        description += " PCM24 in a 32-bit container is written as packed PCM24."
    return inspection | wav_writer_metadata(descriptor) | {
        "name": "portable_dsp_wav_extract",
        "description": description,
        "inputSchema": inspection["inputSchema"] | {"required": ["source", "destination", "startFrame", "frameCount"]},
    }


def pcm24_import_description(audio):
    if "pcm-s24-in-s32le" in audio.get("inputOnlyEncodings", ()):
        return " A 32-bit container with 24 valid bits and zero low padding is accepted and written as packed PCM24."
    return ""


def describe_tool(descriptor, *, normalize=False):
    name = "targetPeakLinear" if normalize else "linearGain"
    description = ("Target peak across all channels in linear amplitude."
                   if normalize else "Linear amplitude multiplier. 0.5 halves the amplitude.")
    try:
        parameter = descriptor["parameters"][name]
        audio = descriptor["audio"]
        minimum, maximum = parameter["minimum"], parameter["maximum"]
        if (not isinstance(audio, dict) or parameter["unit"] != "linear-amplitude" or type(minimum) not in (int, float)
                or type(maximum) not in (int, float) or not 0 <= minimum <= maximum < float("inf")):
            raise ValueError
    except (KeyError, TypeError, ValueError) as error:
        raise ToolError("incompatible_descriptor") from error
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in audio.get("encodings", ()) else "PCM16"
    packed_import = pcm24_import_description(audio)
    return {
        "toolVersion": 1,
        "name": "portable_dsp_wav_normalize" if normalize else "portable_dsp_wav_gain",
        "description": (f"Normalize a {widths} WAV to a target peak and preserve the valid sample bit depth."
                        f"{packed_import}"
                        if normalize else
                        f"Apply linear gain to a {widths} WAV and preserve the valid sample bit depth."
                        f"{packed_import}"),
        "audio": audio,
        **wav_writer_metadata(descriptor),
        "inputSchema": {
            "type": "object",
            "properties": {
                "source": {"type": "string", "description": "Name of an input WAV in the audio directory."},
                "destination": {"type": "string", "description": "Unused name for an output WAV in that directory."},
                name: {"type": "number", "minimum": minimum, "maximum": maximum, "description": description},
            },
            "required": ["source", "destination", name],
            "additionalProperties": False,
        },
        "resultVersion": descriptor["resultVersion"],
        "errorVersion": descriptor["errorVersion"],
    }


def describe_wav_writer(descriptor, name, description, parameters, *, sources=None):
    if sources is None:
        sources = {"source": "Name of an input WAV in the audio directory."}
    properties = {key: {"type": "string", "description": label} for key, label in sources.items()}
    properties["destination"] = {"type": "string", "description": "Unused name for the output WAV."}
    properties.update(parameters)
    return {
        "toolVersion": 1,
        "name": name,
        "description": description,
        "audio": descriptor["audio"],
        **wav_writer_metadata(descriptor),
        "inputSchema": {"type": "object", "properties": properties, "required": list(properties),
                        "additionalProperties": False},
        "resultVersion": descriptor["resultVersion"],
        "errorVersion": descriptor["errorVersion"],
    }


def describe_fade(descriptor):
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    packed_import = pcm24_import_description(descriptor["audio"])
    parameters = {}
    for name in ("fadeInFrames", "fadeOutFrames"):
        field = descriptor["parameters"][name]
        parameters[name] = {key: field[key] for key in ("type", "minimum", "maximum", "not")}
        parameters[name]["description"] = "Frames including both endpoints. Zero skips the fade."
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_fade",
        f"Apply linear fades to a {widths} WAV and create a new WAV in the audio directory. "
        f"The two frame counts must fit in the input without overlap.{packed_import}",
        parameters,
    )


def describe_downmix(descriptor):
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_downmix",
        f"Average the left and right channels of a stereo {widths} WAV into a new mono WAV in the audio directory."
        + pcm24_import_description(descriptor["audio"]),
        {},
    )


def describe_channel_selection(descriptor):
    channel = descriptor["parameters"]["sourceChannel"]
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_select_channel",
        f"Copy one channel of a stereo {widths} WAV into a new mono WAV in the audio directory."
        + pcm24_import_description(descriptor["audio"]),
        {"sourceChannel": {"type": "string", "enum": channel["enum"]}},
    )


def describe_polarity(descriptor):
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_invert_polarity",
        f"Invert all channels or one stereo channel of a {widths} WAV and count saturated samples."
        + pcm24_import_description(descriptor["audio"]),
        {"sourceChannel": descriptor["parameters"]["sourceChannel"]},
    )


def describe_stereo_join(descriptor):
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_join_stereo",
        f"Join two mono {widths} WAV files with matching rate, frame count and valid sample bit depth into a stereo WAV."
        + pcm24_import_description(descriptor["audio"]),
        {},
        sources={
            "left": "Name of the mono WAV for the left channel.",
            "right": "Name of the mono WAV for the right channel.",
        },
    )


def describe_concatenation(descriptor):
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_concatenate",
        f"Append two {widths} WAV files in playback order with matching sample rate, channel count and valid bit depth."
        + pcm24_import_description(descriptor["audio"]),
        {},
        sources={
            "first": "Name of the WAV that plays first.",
            "second": "Name of the WAV that plays second.",
        },
    )


def describe_reverse(descriptor):
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_reverse",
        f"Reverse the frame order of a {widths} WAV and write a new WAV in the audio directory."
        + pcm24_import_description(descriptor["audio"]),
        {},
    )


def describe_padding(descriptor):
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    parameters = {}
    for name, side in (("prefixFrames", "before"), ("suffixFrames", "after")):
        field = descriptor["parameters"][name]
        parameters[name] = {key: field[key] for key in ("type", "minimum", "maximum")}
        parameters[name]["description"] = f"Silent frames to add {side} the input."
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_pad_silence",
        f"Add silent frames before and after a {widths} WAV and write a new WAV in the audio directory."
        + pcm24_import_description(descriptor["audio"]),
        parameters,
    )


def describe_dc_removal(descriptor):
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_remove_dc_offset",
        f"Subtract each channel's mean from a {widths} WAV and write a new WAV in the audio directory."
        + pcm24_import_description(descriptor["audio"]),
        {},
    )


def describe_trim(descriptor):
    threshold = descriptor["parameters"]["thresholdLinear"]
    widths = "PCM16 or packed PCM24" if "pcm-s24le" in descriptor["audio"].get("encodings", ()) else "PCM16"
    packed_import = pcm24_import_description(descriptor["audio"])
    return describe_wav_writer(
        descriptor, "portable_dsp_wav_trim",
        f"Trim quiet {widths} WAV edges and write the retained frame range to a new WAV in the audio directory."
        f"{packed_import}",
        {"thresholdLinear": {
            "type": "number", "minimum": threshold["minimum"], "maximum": threshold["maximum"],
            "description": "A frame qualifies when any channel's absolute amplitude exceeds this threshold.",
        }},
    )


def audio_path(directory, name):
    if (not isinstance(name, str) or any(character in name for character in "/\\:")
            or any(ord(character) < 32 for character in name) or Path(name).suffix.lower() != ".wav"):
        raise ToolError("invalid_audio_name")
    reserved = ntpath.isreserved(name) if hasattr(ntpath, "isreserved") else PureWindowsPath(name).is_reserved()
    if reserved:
        raise ToolError("invalid_audio_name")
    path = directory / name
    if path.is_symlink() or path.resolve().parent != directory:
        raise ToolError("invalid_audio_name")
    return path


def source_path(directory, name):
    source = audio_path(directory, name)
    if source.exists() and not source.is_file():
        raise ToolError("input_open")
    return source


def inspection_options(arguments, properties):
    selected = []
    if {"startFrame", "frameCount"} & arguments.keys():
        for name in ("startFrame", "frameCount"):
            value = arguments.get(name)
            limits = properties[name]
            if type(value) is not int or not limits["minimum"] <= value <= limits["maximum"]:
                raise ToolError("invalid_frame_range")
            selected.append(str(value))
    if "framesPerWindow" in arguments:
        value = arguments["framesPerWindow"]
        limits = properties["framesPerWindow"]
        if type(value) is not int or not limits["minimum"] <= value <= limits["maximum"]:
            raise ToolError("invalid_window_size")
        selected.extend(("--frames-per-window", str(value)))
    return selected


def execute(executable, directory, request):
    if request == {"method": "describe"}:
        return describe_tool(discover(executable))
    if request == {"method": "describe_extraction"}:
        return describe_extraction(discover(executable, "extract"))
    if request == {"method": "describe_normalization"}:
        return describe_tool(discover(executable, "normalize"), normalize=True)
    if request == {"method": "describe_fade"}:
        return describe_fade(discover(executable, "fade"))
    if request == {"method": "describe_downmix"}:
        return describe_downmix(discover(executable, "downmix"))
    if request == {"method": "describe_channel_selection"}:
        return describe_channel_selection(discover(executable, "selectChannel"))
    if request == {"method": "describe_polarity"}:
        return describe_polarity(discover(executable, "invertPolarity"))
    if request == {"method": "describe_stereo_join"}:
        return describe_stereo_join(discover(executable, "joinStereo"))
    if request == {"method": "describe_concatenation"}:
        return describe_concatenation(discover(executable, "concatenate"))
    if request == {"method": "describe_reverse"}:
        return describe_reverse(discover(executable, "reverse"))
    if request == {"method": "describe_padding"}:
        return describe_padding(discover(executable, "padSilence"))
    if request == {"method": "describe_dc_removal"}:
        return describe_dc_removal(discover(executable, "removeDcOffset"))
    if request == {"method": "describe_trim"}:
        return describe_trim(discover(executable, "trim"))
    if request == {"method": "describe_inspection"} or request == {"method": "describe_comparison"}:
        inspection = describe_inspection(discover(executable, "inspect"))
        return describe_comparison(inspection) if request["method"] == "describe_comparison" else inspection
    if request == {"method": "describe_comparison_summary"}:
        return describe_comparison_summary(describe_inspection(discover(executable, "inspect")))
    if (not isinstance(request, dict) or request.keys() != {"method", "arguments"}
            or request["method"] not in (
                "render", "inspect", "compare", "compare_summary", "extract", "normalize", "fade", "downmix",
                "selectChannel", "invertPolarity", "joinStereo", "concatenate", "reverse", "padSilence",
                "removeDcOffset", "trim",
            )
            or not isinstance(request["arguments"], dict)):
        raise ToolError("invalid_request")
    arguments = request["arguments"]
    if request["method"] == "compare_summary":
        if not {"before", "after"} <= arguments.keys() <= {"before", "after", "startFrame", "frameCount"}:
            raise ToolError("invalid_request")
        return compare_summary(executable, directory, arguments)
    if request["method"] in ("inspect", "compare"):
        descriptor = discover(executable, "inspect")
        inspection = describe_inspection(descriptor)
        comparing = request["method"] == "compare"
        schema = (describe_comparison(inspection) if comparing else inspection)["inputSchema"]
        properties = schema["properties"]
        if not set(schema["required"]) <= arguments.keys() or not arguments.keys() <= properties.keys():
            raise ToolError("invalid_request")
        selected = inspection_options(arguments, properties)
        if not comparing:
            for name, (flag, _) in INSPECTION_FLAGS.items():
                enabled = arguments.get(name, False)
                if type(enabled) is not bool:
                    raise ToolError("invalid_request")
                if enabled:
                    selected.append(flag)
            source = source_path(directory, arguments["source"])
            return invoke_operation(executable, descriptor, "--inspect", source, *selected)
        include_rms = arguments.get("includeRms", False)
        include_window_rms = arguments.get("includeWindowRms", False)
        include_crest_factor = arguments.get("includeCrestFactor", False)
        include_window_crest_factor = arguments.get("includeWindowCrestFactor", False)
        include_window_dc_offset = arguments.get("includeWindowDcOffset", False)
        include_window_pcm16_limits = arguments.get("includeWindowPcm16Limits", False)
        include_window_peak_frames = arguments.get("includeWindowPeakFrames", False)
        include_stereo_window_similarity = arguments.get("includeStereoWindowSimilarity", False)
        include_mid_side_window_rms = arguments.get("includeMidSideWindowRms", False)
        include_mid_side_window_peaks = arguments.get("includeMidSideWindowPeaks", False)
        if any(type(flag) is not bool for flag in (
            include_rms, include_window_rms, include_crest_factor, include_window_crest_factor,
            include_window_dc_offset, include_window_pcm16_limits,
            include_window_peak_frames, include_stereo_window_similarity, include_mid_side_window_rms,
            include_mid_side_window_peaks,
        )):
            raise ToolError("invalid_request")
        if include_window_rms:
            selected.append("--include-window-rms")
        if include_crest_factor:
            selected.append("--include-crest-factor")
        if include_window_crest_factor:
            selected.append("--include-window-crest-factor")
        if include_window_dc_offset:
            selected.append("--include-window-dc-offset")
        if include_window_pcm16_limits:
            selected.append("--include-window-pcm16-limits")
        if include_window_peak_frames:
            selected.append("--include-window-peak-frames")
        if include_stereo_window_similarity:
            selected.append("--include-stereo-window-similarity")
        if include_mid_side_window_rms:
            selected.append("--include-mid-side-window-rms")
        if include_mid_side_window_peaks:
            selected.append("--include-mid-side-window-peaks")
        before, after = (source_path(directory, arguments[name]) for name in ("before", "after"))
        original = invoke_operation(executable, descriptor, "--inspect", before, *selected)
        processed = invoke_operation(executable, descriptor, "--inspect", after, *selected)
        try:
            return compare_peaks(original, processed, include_rms=include_rms, include_window_rms=include_window_rms,
                                 include_crest_factor=include_crest_factor,
                                 include_window_crest_factor=include_window_crest_factor,
                                 include_window_dc_offset=include_window_dc_offset,
                                 include_window_pcm16_limits=include_window_pcm16_limits,
                                 include_window_peak_frames=include_window_peak_frames,
                                 include_stereo_window_similarity=include_stereo_window_similarity,
                                 include_mid_side_window_rms=include_mid_side_window_rms,
                                 include_mid_side_window_peaks=include_mid_side_window_peaks)
        except ValueError as error:
            raise ToolError("incompatible_inspections") from error

    method = request["method"]
    writers = {
        "extract": describe_extraction, "fade": describe_fade, "downmix": describe_downmix,
        "selectChannel": describe_channel_selection, "joinStereo": describe_stereo_join,
        "invertPolarity": describe_polarity,
        "concatenate": describe_concatenation, "reverse": describe_reverse, "padSilence": describe_padding,
        "removeDcOffset": describe_dc_removal, "trim": describe_trim,
    }
    if method in writers:
        descriptor = discover(executable, method)
        schema = writers[method](descriptor)["inputSchema"]
        if arguments.keys() != set(schema["required"]):
            raise ToolError("invalid_request")
        properties = schema["properties"]
        selected = []
        if method in ("fade", "padSilence"):
            names, error = (("fadeInFrames", "fadeOutFrames"), "invalid_fade_frames") if method == "fade" else (
                ("prefixFrames", "suffixFrames"), "invalid_padding_frames",
            )
            for name in names:
                value, field = arguments[name], properties[name]
                if (type(value) is not int or not field["minimum"] <= value <= field["maximum"]
                        or value == field.get("not", {}).get("const")):
                    raise ToolError(error)
                selected.append(str(value))
        elif method == "extract":
            selected = inspection_options(arguments, properties)
        elif method in ("selectChannel", "invertPolarity"):
            channel = arguments["sourceChannel"]
            if channel not in properties["sourceChannel"]["enum"]:
                raise ToolError("invalid_channel")
            selected.append(channel)
        elif method == "trim":
            value = arguments["thresholdLinear"]
            limits = properties["thresholdLinear"]
            if type(value) not in (int, float) or not limits["minimum"] <= value <= limits["maximum"]:
                raise ToolError("invalid_threshold")
            selected.append(str(value))
        source_names = {"joinStereo": ("left", "right"), "concatenate": ("first", "second")}.get(method, ("source",))
        sources = [source_path(directory, arguments[name]) for name in source_names]
        destination = audio_path(directory, arguments["destination"])
        command = {
            "selectChannel": "--select-channel", "joinStereo": "--join-stereo",
            "invertPolarity": "--invert-polarity",
            "padSilence": "--pad-silence", "removeDcOffset": "--remove-dc-offset",
        }.get(method, f"--{method}")
        result = invoke_operation(executable, descriptor, command, *sources, destination, *selected)
        return wav_artifact(arguments["destination"], result)

    normalize = request["method"] == "normalize"
    descriptor = discover(executable, "normalize" if normalize else "gain")
    tool = describe_tool(descriptor, normalize=normalize)
    if arguments.keys() != set(tool["inputSchema"]["required"]):
        raise ToolError("invalid_request")
    name = "targetPeakLinear" if normalize else "linearGain"
    value = arguments[name]
    limits = tool["inputSchema"]["properties"][name]
    if type(value) not in (int, float) or not limits["minimum"] <= value <= limits["maximum"]:
        raise ToolError("invalid_target_peak" if normalize else "invalid_gain")
    source = source_path(directory, arguments["source"])
    destination = audio_path(directory, arguments["destination"])
    if normalize:
        result = invoke_operation(executable, descriptor, "--normalize", source, destination, str(value))
    else:
        result = render(executable, descriptor, source, destination, str(value))
    return wav_artifact(arguments["destination"], result)


def wav_artifact(name, result):
    return {"artifact": {"name": name, "mediaType": "audio/wav"}, "audioResult": result}


def comparison_source_stamp(path):
    try:
        info = path.stat(follow_symlinks=False)
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(info.st_mode):
        return None
    return info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns


def inspect_comparison_range(executable, directory, arguments):
    paths = tuple(source_path(directory, arguments[key]) for key in ("before", "after"))
    source_stamps = tuple(comparison_source_stamp(path) for path in paths)
    if None in source_stamps:
        raise ToolError("input_open")

    def check_sources():
        if tuple(comparison_source_stamp(path) for path in paths) != source_stamps:
            raise ToolError("input_changed")

    bounds = {key: arguments[key] for key in ("startFrame", "frameCount") if key in arguments}
    before, after = (
        execute(executable, directory, {"method": "inspect", "arguments": {"source": arguments[key], **bounds}})
        for key in ("before", "after")
    )
    check_sources()
    fields = ("frames", "sampleRateHz", "channels")
    start = before.get("startFrame", 0)
    frames, rate, channels = (before[key] for key in fields)
    if start != after.get("startFrame", 0) or (frames, rate, channels) != tuple(after[key] for key in fields):
        raise ToolError("incompatible_inspections")
    return before, after, (start, frames, rate, channels), check_sources


def compare_summary(executable, directory, arguments):
    before, after, (start, frames, rate, channels), _ = inspect_comparison_range(executable, directory, arguments)
    result = {"operation": "comparePeaksSummary", "resultVersion": 1, "startFrame": start,
              "frames": frames, "sampleRateHz": rate, "channels": channels}
    try:
        result.update(rms_difference(read_rms(before, channels), read_rms(after, channels)))
        before_peaks, after_peaks = ([level.get("peakLinear") for level in report["levels"]]
                                    for report in (before, after))
        if any(type(value) not in (int, float) or not 0 <= value <= 1 for value in (*before_peaks, *after_peaks)):
            raise ValueError("Expected one linear peak per channel for each WAV.")
        before_bits, after_bits = sample_bits(before), sample_bits(after)
    except ValueError as error:
        raise ToolError("incompatible_inspections") from error
    if 24 in (before_bits, after_bits):
        result.update(beforeSampleBits=before_bits, afterSampleBits=after_bits)
        for field, inspected in (("beforeSourceContainerBits", before), ("afterSourceContainerBits", after)):
            if "sourceContainerBits" in inspected:
                result[field] = inspected["sourceContainerBits"]
    return result | {"beforePeakLinear": before_peaks, "afterPeakLinear": after_peaks,
                     "peakDeltaLinear": [right - left for left, right in zip(before_peaks, after_peaks, strict=True)]}


def compare_cli(executable, directory, arguments):
    """Read long comparisons in aligned batches using the native inspection limit."""
    try:
        return execute(executable, directory, {"method": "compare", "arguments": arguments})
    except ToolError as error:
        if error.code != "window_limit":
            raise

    descriptor = execute(executable, directory, {"method": "describe_comparison"})
    max_windows = descriptor["maxWindows"]
    if type(max_windows) is not int or max_windows < 1:
        raise ToolError("incompatible_descriptor")
    before, after, (start, frames, rate, channels), check_sources = inspect_comparison_range(
        executable, directory, arguments,
    )

    batch_width = arguments["framesPerWindow"] * max_windows
    batch_args = arguments | {"includeRms": False}
    windows = []
    metadata = None
    for offset in range(0, max(1, frames), batch_width):
        count = min(frames - offset, batch_width)
        batch = execute(executable, directory, {"method": "compare", "arguments": batch_args | {
            "startFrame": start + offset, "frameCount": count,
        }})
        check_sources()
        if (batch.pop("startFrame"), batch.pop("frames"), batch["sampleRateHz"], batch["channels"]) != (
            start + offset, count, rate, channels,
        ):
            raise ToolError("incompatible_inspections")
        windows.extend(batch.pop("windows"))
        if metadata is not None and batch != metadata:
            raise ToolError("incompatible_inspections")
        metadata = batch
    result = metadata | {"startFrame": start, "frames": frames, "windows": windows}
    if arguments.get("includeRms", False):
        try:
            result.update(rms_difference(read_rms(before, channels), read_rms(after, channels)))
        except ValueError as error:
            raise ToolError("incompatible_inspections") from error
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", type=Path, help="Path to the built portable_dsp_wav_gain executable")
    parser.add_argument("audio_directory", type=Path, help="Trusted existing directory for inputs and results")
    commands = parser.add_subparsers(dest="command")
    commands.add_parser("describe-comparison", help="Print the comparison request schema and capabilities.")
    compare = commands.add_parser("compare", help="Compare two WAV files by name in the audio directory.")
    compare.add_argument("before", help="Original WAV file name.")
    compare.add_argument("after", help="Processed WAV file name.")
    mode = compare.add_mutually_exclusive_group(required=True)
    mode.add_argument("--frames-per-window", dest="framesPerWindow", type=int)
    mode.add_argument("--summary-only", action="store_true", help="Report peak and RMS for the range without windows.")
    compare.add_argument("--start-frame", dest="startFrame", type=int)
    compare.add_argument("--frame-count", dest="frameCount", type=int)
    compare.add_argument("--include-rms", dest="includeRms", action="store_true", default=None)
    compare.add_argument("--include-window-rms", dest="includeWindowRms", action="store_true", default=None)
    options = parser.parse_args()
    if options.command == "compare" and options.summary_only and (options.includeRms or options.includeWindowRms):
        compare.error("--summary-only includes range RMS and accepts no window or RMS switches")
    try:
        if options.command == "compare":
            arguments = {name: value for name, value in vars(options).items()
                         if name not in {"tool", "audio_directory", "command", "summary_only"} and value is not None}
            request = {"method": "compare_summary" if options.summary_only else "compare", "arguments": arguments}
        elif options.command == "describe-comparison":
            request = {"method": "describe_comparison"}
        else:
            try:
                request = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
            except ValueError as error:
                raise ToolError("invalid_request") from error
        directory = options.audio_directory.resolve()
        if not directory.is_dir():
            raise ToolError("invalid_audio_directory")
        executable = options.tool.resolve()
        if options.command == "compare" and not options.summary_only:
            result = compare_cli(executable, directory, request["arguments"])
        else:
            result = execute(executable, directory, request)
        reply = {"result": result}
    except ToolError as error:
        reply = {"error": {"errorVersion": 1, "code": error.code}}
    except (OSError, RuntimeError, UnicodeError):
        reply = {"error": {"errorVersion": 1, "code": "local_io_error"}}
    print(json.dumps(reply))
    return int("error" in reply)


if __name__ == "__main__":
    sys.exit(main())
