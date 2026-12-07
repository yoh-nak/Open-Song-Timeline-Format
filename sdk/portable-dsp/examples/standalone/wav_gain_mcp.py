# SPDX-License-Identifier: MIT
"""Serve the standalone WAV tools over local MCP stdio."""

import argparse
import asyncio
import json
from pathlib import Path
import sys

from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from wav_gain_client import ToolError
from wav_gain_local_tool import describe_comparison, describe_comparison_summary, execute


def error_result(code, version):
    payload = {"errorVersion": version, "code": code}
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=json.dumps(payload))],
        structuredContent=payload,
        isError=True,
    )


def object_schema(properties):
    return {"type": "object", "properties": properties, "required": list(properties), "additionalProperties": False}


def output_schema(method, version, channels, max_windows=None, *, input_properties=(), encodings=(),
                  input_only_encodings=()):
    operation = {"render": "gain", "compare": "comparePeaks", "compare_summary": "comparePeaksSummary"}.get(method, method)
    pcm24 = "pcm-s24le" in encodings
    padded_pcm24 = "pcm-s24-in-s32le" in input_only_encodings
    dc_offset = {"type": "number", "minimum": -1, "maximum": 1 - 1 / (2 ** (23 if pcm24 else 15))}
    result = {
        "operation": {"const": operation},
        "resultVersion": {"const": version},
        "sampleRateHz": {"type": "integer", "minimum": 1},
        "channels": {"enum": channels},
        "frames": {"type": "integer", "minimum": 0},
    }
    if method in ("compare", "compare_summary"):
        amplitude = {"type": "number", "minimum": 0, "maximum": 1}
        peaks = {"type": "array", "minItems": min(channels), "maxItems": max(channels), "items": amplitude}
        delta = peaks | {"items": {"type": "number", "minimum": -1, "maximum": 1}}
        peak_properties = {"beforePeakLinear": peaks, "afterPeakLinear": peaks, "peakDeltaLinear": delta}
        rms_properties = {
            "beforeRmsLinear": peaks,
            "afterRmsLinear": peaks,
            "rmsDeltaLinear": delta,
        }
        result["startFrame"] = {"type": "integer", "minimum": 0}
        if method == "compare_summary":
            result.update(peak_properties | rms_properties)
        else:
            result["framesPerWindow"] = {"type": "integer", "minimum": 1}
            result["windows"] = {"type": "array", "maxItems": max_windows, "items": object_schema({
                "startFrame": {"type": "integer", "minimum": 0}, "frames": {"type": "integer", "minimum": 1},
            } | peak_properties)}
        schema = object_schema(result)
        rms_dependencies = {name: [key for key in rms_properties if key != name] for name in rms_properties}
        schema["properties"].update(rms_properties)
        schema["dependentRequired"] = rms_dependencies.copy()
        if pcm24:
            schema["properties"].update({
                "beforeSampleBits": {"enum": [16, 24]},
                "afterSampleBits": {"enum": [16, 24]},
            })
            schema["dependentRequired"].update({
                "beforeSampleBits": ["afterSampleBits"], "afterSampleBits": ["beforeSampleBits"],
            })
        if padded_pcm24:
            schema["properties"].update({
                "beforeSourceContainerBits": {"const": 32}, "afterSourceContainerBits": {"const": 32},
            })
            schema["allOf"] = [
                {"if": {"required": [f"{side}SourceContainerBits"]},
                 "then": {"required": [f"{side}SampleBits"],
                          "properties": {f"{side}SampleBits": {"const": 24}}}}
                for side in ("before", "after")
            ]
        if method == "compare_summary":
            schema.setdefault("allOf", []).extend({
                "if": {"properties": {"channels": {"const": count}}},
                "then": {"properties": {name: {"minItems": count, "maxItems": count}
                                        for name in peak_properties | rms_properties}},
            } for count in channels)
            return schema
        window = result["windows"]["items"]
        if "includeWindowRms" in input_properties:
            window["properties"].update(rms_properties)
            window["dependentRequired"] = rms_dependencies.copy()
        crest_value = {"type": ["number", "null"], "minimum": 1}
        crest_properties = {
            "beforeCrestFactorLinear": peaks | {"items": crest_value},
            "afterCrestFactorLinear": peaks | {"items": crest_value},
            "crestFactorDeltaLinear": peaks | {"items": {"type": ["number", "null"]}},
        }
        for option, target in (("includeCrestFactor", schema), ("includeWindowCrestFactor", window)):
            if option in input_properties:
                target["properties"].update(crest_properties)
                target.setdefault("dependentRequired", {}).update({
                    name: [key for key in crest_properties if key != name] for name in crest_properties
                })
        if "includeWindowDcOffset" in input_properties:
            limit = 65535 / 32768
            dc_properties = {
                "beforeDcOffsetLinear": peaks | {"items": dc_offset},
                "afterDcOffsetLinear": peaks | {"items": dc_offset},
                "dcOffsetDeltaLinear": peaks | {"items": {"type": "number", "minimum": -limit, "maximum": limit}},
            }
            window["properties"].update(dc_properties)
            window.setdefault("dependentRequired", {}).update({
                name: [key for key in dc_properties if key != name] for name in dc_properties
            })
        if "includeWindowPcm16Limits" in input_properties:
            keys = ("negativeSamples", "positiveSamples")
            count = {"type": "integer", "minimum": 0}
            signed_count = {"type": "integer"}
            limit_properties = {
                "beforePcm16Limits": peaks | {"items": object_schema(dict.fromkeys(keys, count))},
                "afterPcm16Limits": peaks | {"items": object_schema(dict.fromkeys(keys, count))},
                "pcm16LimitsDelta": peaks | {"items": object_schema(dict.fromkeys(keys, signed_count))},
            }
            window["properties"].update(limit_properties)
            window.setdefault("dependentRequired", {}).update({
                name: [key for key in limit_properties if key != name] for name in limit_properties
            })
        if "includeWindowPeakFrames" in input_properties:
            position = {"type": ["integer", "null"], "minimum": 0}
            frame_properties = {
                "beforePeakFrames": peaks | {"items": position},
                "afterPeakFrames": peaks | {"items": position},
                "peakFrameDelta": peaks | {"items": {"type": ["integer", "null"]}},
            }
            window["properties"].update(frame_properties)
            window.setdefault("dependentRequired", {}).update({
                name: [key for key in frame_properties if key != name] for name in frame_properties
            })
        if "includeStereoWindowSimilarity" in input_properties:
            similarity = {"type": ["number", "null"], "minimum": -1, "maximum": 1}
            similarity_properties = {
                "beforeStereoSimilarity": similarity,
                "afterStereoSimilarity": similarity,
                "stereoSimilarityDelta": similarity | {"minimum": -2, "maximum": 2},
            }
            window["properties"].update(similarity_properties)
            window.setdefault("dependentRequired", {}).update({
                name: [key for key in similarity_properties if key != name] for name in similarity_properties
            })
        for option, suffix, delta_key in (
            ("includeMidSideWindowRms", "MidSideRms", "midSideRmsDelta"),
            ("includeMidSideWindowPeaks", "MidSidePeak", "midSidePeakDelta"),
        ):
            if option not in input_properties:
                continue
            keys = ("midLinear", "sideLinear")
            amplitude = {"type": "number", "minimum": 0, "maximum": 1}
            difference = amplitude | {"minimum": -1}
            levels = {"anyOf": [object_schema(dict.fromkeys(keys, amplitude)), {"type": "null"}]}
            mid_side_properties = {
                f"before{suffix}": levels,
                f"after{suffix}": levels,
                delta_key: {"anyOf": [object_schema(dict.fromkeys(keys, difference)), {"type": "null"}]},
            }
            window["properties"].update(mid_side_properties)
            window.setdefault("dependentRequired", {}).update({
                name: [key for key in mid_side_properties if key != name] for name in mid_side_properties
            })
        return schema
    if method == "inspect":
        amplitude = {"type": "number", "minimum": 0, "maximum": 1}
        level = object_schema({"peakLinear": amplitude, "rmsLinear": amplitude})
        crest_factor = {"type": ["number", "null"], "minimum": 1}
        if "includeCrestFactor" in input_properties:
            level["properties"]["crestFactorLinear"] = crest_factor
        if "includeDcOffset" in input_properties:
            level["properties"]["dcOffsetLinear"] = dc_offset
        count = {"type": "integer", "minimum": 0}
        limits = object_schema({"negativeSamples": count, "positiveSamples": count})
        if "includePcm16Limits" in input_properties:
            level["properties"]["pcm16Limits"] = limits
        result["levels"] = {
            "type": "array", "minItems": min(channels), "maxItems": max(channels),
            "items": level,
        }
        schema = object_schema(result)
        similarity = {"type": ["number", "null"], "minimum": -1, "maximum": 1}
        if pcm24:
            schema["properties"]["sampleBits"] = {"const": 24}
        if padded_pcm24:
            schema["properties"]["sourceContainerBits"] = {"const": 32}
        if "includeStereoSimilarity" in input_properties:
            schema["properties"]["stereoSimilarity"] = similarity
        for option, field in (("includeMidSideRms", "midSideRms"), ("includeMidSidePeak", "midSidePeak")):
            if option in input_properties:
                schema["properties"][field] = {
                    "anyOf": [object_schema({"midLinear": amplitude, "sideLinear": amplitude}), {"type": "null"}],
                }
        if "includeMidSidePeakFrames" in input_properties:
            frame = {"type": ["integer", "null"], "minimum": 0}
            schema["properties"]["midSidePeakFrames"] = {
                "anyOf": [object_schema({"midFrame": frame, "sideFrame": frame}), {"type": "null"}],
            }
        schema["properties"].update({
            "startFrame": {"type": "integer", "minimum": 0},
            "sourceFrames": {"type": "integer", "minimum": 0},
        })
        schema["dependentRequired"] = {"startFrame": ["sourceFrames"], "sourceFrames": ["startFrame"]}
        if max_windows is not None:
            schema["properties"].update({
                "framesPerWindow": {"type": "integer", "minimum": 1},
                "windows": {
                    "type": "array", "maxItems": max_windows,
                    "items": object_schema({
                        "startFrame": {"type": "integer", "minimum": 0},
                        "frames": {"type": "integer", "minimum": 1},
                        "peakLinear": {
                            "type": "array", "minItems": min(channels), "maxItems": max(channels), "items": amplitude,
                        },
                    }),
                },
            })
            schema["dependentRequired"].update({"framesPerWindow": ["windows"], "windows": ["framesPerWindow"]})
            window_fields = schema["properties"]["windows"]["items"]["properties"]
            if "includeWindowPeakFrames" in input_properties:
                window_fields["peakFrames"] = {
                    "type": "array", "minItems": min(channels), "maxItems": max(channels),
                    "items": {"type": ["integer", "null"], "minimum": 0},
                }
            if "includeWindowPcm16Limits" in input_properties:
                window_fields["pcm16Limits"] = {
                    "type": "array", "minItems": min(channels), "maxItems": max(channels), "items": limits,
                }
            if "includeWindowRms" in input_properties:
                window_fields["rmsLinear"] = {
                    "type": "array", "minItems": min(channels), "maxItems": max(channels), "items": amplitude,
                }
            if "includeWindowCrestFactor" in input_properties:
                window_fields["crestFactorLinear"] = {
                    "type": "array", "minItems": min(channels), "maxItems": max(channels), "items": crest_factor,
                }
            if "includeWindowDcOffset" in input_properties:
                window_fields["dcOffsetLinear"] = {
                    "type": "array", "minItems": min(channels), "maxItems": max(channels), "items": dc_offset,
                }
            if "includeStereoWindowSimilarity" in input_properties:
                window_fields["stereoSimilarity"] = similarity
            for option, field in (("includeMidSideWindowPeaks", "midSidePeak"), ("includeMidSideWindowRms", "midSideRms")):
                if option in input_properties:
                    window_fields[field] = {
                        "anyOf": [object_schema({"midLinear": amplitude, "sideLinear": amplitude}), {"type": "null"}],
                    }
        return schema
    if method in ("extract", "trim"):
        result["startFrame"] = {"type": "integer", "minimum": 0}
        result["sourceFrames"] = {"type": "integer", "minimum": 0}
        if method == "trim":
            result["thresholdLinear"] = {"type": "number", "minimum": 0, "maximum": 1}
    elif method == "fade":
        for name in ("fadeInFrames", "fadeOutFrames"):
            result[name] = {"type": "integer", "minimum": 0, "not": {"const": 1}}
        result["outputPeakLinear"] = {"type": "number", "minimum": 0, "maximum": 1}
    elif method in ("downmix", "selectChannel"):
        result["sourceChannels"] = {"const": 2}
        result["outputPeakLinear"] = {"type": "number", "minimum": 0, "maximum": 1}
        if method == "selectChannel":
            result["sourceChannel"] = {"enum": ["left", "right"]}
    elif method == "invertPolarity":
        result["sourceChannel"] = {"enum": ["all", "left", "right"]}
        result["saturatedSamples"] = {"type": "integer", "minimum": 0}
    elif method == "removeDcOffset":
        offsets = ("sourceDcOffsetLinear", "outputDcOffsetLinear")
        for name in offsets:
            result[name] = {"type": "array", "items": dc_offset}
        result["clippedSamples"] = {"type": "integer", "minimum": 0}
    elif method == "concatenate":
        for name in ("firstFrames", "secondFrames"):
            result[name] = {"type": "integer", "minimum": 0}
    elif method == "padSilence":
        for name in ("sourceFrames", "prefixFrames", "suffixFrames"):
            result[name] = {"type": "integer", "minimum": 0}
    elif method in ("render", "normalize"):
        result["linearGain"] = {"type": "number", "minimum": 0}
        result["clippedSamples"] = {"type": "integer", "minimum": 0}
    if method == "normalize":
        for name in ("targetPeakLinear", "sourcePeakLinear", "outputPeakLinear"):
            result[name] = {"type": "number", "minimum": 0, "maximum": 1}
    audio_result = object_schema(result)
    if method in ("render", "normalize", "fade", "extract", "trim", "reverse", "padSilence",
                  "concatenate", "downmix", "selectChannel", "joinStereo", "invertPolarity", "removeDcOffset") and pcm24:
        audio_result["properties"]["sampleBits"] = {"const": 24}
    if method in ("render", "normalize", "extract", "fade", "trim", "downmix", "selectChannel", "padSilence",
                  "reverse", "invertPolarity", "removeDcOffset") and padded_pcm24:
        audio_result["properties"]["sourceContainerBits"] = {"const": 32}
    if method == "joinStereo" and padded_pcm24:
        for name in ("leftSourceContainerBits", "rightSourceContainerBits"):
            audio_result["properties"][name] = {"const": 32}
    if method == "concatenate" and padded_pcm24:
        for name in ("firstSourceContainerBits", "secondSourceContainerBits"):
            audio_result["properties"][name] = {"const": 32}
    if method == "removeDcOffset":
        audio_result["allOf"] = [
            {
                "if": {"properties": {"channels": {"const": count}}},
                "then": {"properties": {name: {"minItems": count, "maxItems": count} for name in offsets}},
            }
            for count in channels
        ]
    return object_schema({
        "artifact": object_schema({"name": {"type": "string", "minLength": 1}, "mediaType": {"const": "audio/wav"}}),
        "audioResult": audio_result,
    })


async def serve(executable, directory):
    inspection = execute(executable, directory, {"method": "describe_inspection"})
    descriptions = [("render", execute(executable, directory, {"method": "describe"})), ("inspect", inspection)]
    if "maxWindows" in inspection:
        descriptions.append(("compare", describe_comparison(inspection)))
    descriptions.append(("compare_summary", describe_comparison_summary(inspection)))
    for method, query in (("extract", "describe_extraction"), ("normalize", "describe_normalization"),
                          ("fade", "describe_fade"), ("downmix", "describe_downmix"),
                          ("selectChannel", "describe_channel_selection"),
                          ("invertPolarity", "describe_polarity"),
                          ("joinStereo", "describe_stereo_join"),
                          ("concatenate", "describe_concatenation"),
                          ("reverse", "describe_reverse"),
                          ("padSilence", "describe_padding"),
                          ("removeDcOffset", "describe_dc_removal"), ("trim", "describe_trim")):
        try:
            descriptions.append((method, execute(executable, directory, {"method": query})))
        except ToolError as error:
            if error.code != "usage":
                raise
    tools = {}
    for method, description in descriptions:
        read_only = method in ("inspect", "compare", "compare_summary")
        output_audio = description.get("outputAudio", description["audio"])
        input_audio = description["audio"]
        formats = {"input": input_audio}
        if "inputCompatibility" in description:
            formats["inputCompatibility"] = description["inputCompatibility"]
        if not read_only:
            formats["output"] = {
                key: value for key, value in output_audio.items()
                if key not in {"inputOnlyEncodings", "extensibleChannelMasks", "extensibleValidBitsByContainerBits"}
            }
        input_schema = description["inputSchema"]
        tool = types.Tool(
            name=description["name"],
            description=description["description"],
            _meta={"io.github.yoh-nak/portable-dsp-audio": formats},
            inputSchema=input_schema,
            outputSchema=output_schema(
                method, description["resultVersion"], output_audio["channels"], description.get("maxWindows"),
                input_properties=input_schema["properties"],
                encodings=output_audio.get("encodings", ()),
                input_only_encodings=description["audio"].get("inputOnlyEncodings", ()),
            ),
            annotations=types.ToolAnnotations(
                readOnlyHint=read_only, destructiveHint=False, idempotentHint=read_only, openWorldHint=False,
            ),
        )
        tools[tool.name] = (tool, method, description["errorVersion"])
    server = Server("portable-dsp-wav-gain")

    @server.list_tools()
    async def list_tools():
        return [entry[0] for entry in tools.values()]

    # The existing local adapter validates the arguments and preserves its error codes.
    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        if name not in tools:
            return error_result("unknown_tool", 1)
        _, method, error_version = tools[name]
        try:
            return await asyncio.to_thread(
                execute, executable, directory, {"method": method, "arguments": arguments},
            )
        except ToolError as error:
            return error_result(error.code, error_version)
        except (OSError, RuntimeError, UnicodeError):
            return error_result("local_io_error", error_version)

    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", type=Path, help="Path to the built portable_dsp_wav_gain executable")
    parser.add_argument("audio_directory", type=Path, help="Trusted existing directory for inputs and results")
    options = parser.parse_args()
    try:
        directory = options.audio_directory.resolve(strict=True)
        if not directory.is_dir():
            raise ToolError("invalid_audio_directory")
        asyncio.run(serve(options.tool.resolve(), directory))
    except (ToolError, OSError, RuntimeError, UnicodeError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
