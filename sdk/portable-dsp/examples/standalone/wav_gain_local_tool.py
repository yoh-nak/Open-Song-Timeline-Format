# SPDX-License-Identifier: MIT
"""Expose WAV gain as a local JSON tool with a caller-selected audio directory."""

import argparse
import json
import ntpath
from pathlib import Path, PureWindowsPath
import sys

from wav_gain_client import ToolError, discover, invoke_operation, render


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
    tool = {
        "toolVersion": 1,
        "name": "portable_dsp_wav_inspect",
        "description": "Measure per-channel linear peak and RMS over a PCM16 WAV in the audio directory.",
        "audio": descriptor["audio"],
        "inputSchema": schema,
        "resultVersion": descriptor["resultVersion"],
        "errorVersion": descriptor["errorVersion"],
    }
    if "maxWindows" in descriptor:
        tool["maxWindows"] = descriptor["maxWindows"]
    return tool


def describe_tool(descriptor):
    try:
        parameter = descriptor["parameters"]["linearGain"]
        audio = descriptor["audio"]
        minimum, maximum = parameter["minimum"], parameter["maximum"]
        if (not isinstance(audio, dict) or parameter["unit"] != "linear-amplitude" or type(minimum) not in (int, float)
                or type(maximum) not in (int, float) or not 0 <= minimum <= maximum < float("inf")):
            raise ValueError
    except (KeyError, TypeError, ValueError) as error:
        raise ToolError("incompatible_descriptor") from error
    return {
        "toolVersion": 1,
        "name": "portable_dsp_wav_gain",
        "description": "Apply linear gain to a WAV file and create a new WAV in the configured audio directory.",
        "audio": audio,
        "inputSchema": {
            "type": "object",
            "properties": {
                "source": {"type": "string", "description": "Name of an input WAV in the audio directory."},
                "destination": {"type": "string", "description": "Unused name for an output WAV in that directory."},
                "linearGain": {"type": "number", "minimum": minimum, "maximum": maximum,
                               "description": "Linear amplitude multiplier. 0.5 halves the amplitude."},
            },
            "required": ["source", "destination", "linearGain"],
            "additionalProperties": False,
        },
        "resultVersion": descriptor["resultVersion"],
        "errorVersion": descriptor["errorVersion"],
    }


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


def execute(executable, directory, request):
    if request == {"method": "describe"}:
        return describe_tool(discover(executable))
    if request == {"method": "describe_inspection"}:
        return describe_inspection(discover(executable, "inspect"))
    if (not isinstance(request, dict) or request.keys() != {"method", "arguments"}
            or request["method"] not in ("render", "inspect") or not isinstance(request["arguments"], dict)):
        raise ToolError("invalid_request")
    arguments = request["arguments"]
    if request["method"] == "inspect":
        descriptor = discover(executable, "inspect")
        properties = describe_inspection(descriptor)["inputSchema"]["properties"]
        if "source" not in arguments or not arguments.keys() <= properties.keys():
            raise ToolError("invalid_request")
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
        source = source_path(directory, arguments["source"])
        return invoke_operation(executable, descriptor, "--inspect", source, *selected)

    descriptor = discover(executable)
    tool = describe_tool(descriptor)
    if arguments.keys() != set(tool["inputSchema"]["required"]):
        raise ToolError("invalid_request")
    gain = arguments["linearGain"]
    gain_schema = tool["inputSchema"]["properties"]["linearGain"]
    if type(gain) not in (int, float) or not gain_schema["minimum"] <= gain <= gain_schema["maximum"]:
        raise ToolError("invalid_gain")
    source = source_path(directory, arguments["source"])
    destination = audio_path(directory, arguments["destination"])
    result = render(executable, descriptor, source, destination, str(gain))
    return {"artifact": {"name": arguments["destination"], "mediaType": "audio/wav"}, "audioResult": result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", type=Path, help="Path to the built portable_dsp_wav_gain executable")
    parser.add_argument("audio_directory", type=Path, help="Trusted existing directory for inputs and results")
    options = parser.parse_args()
    try:
        try:
            request = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        except ValueError as error:
            raise ToolError("invalid_request") from error
        directory = options.audio_directory.resolve()
        if not directory.is_dir():
            raise ToolError("invalid_audio_directory")
        reply = {"result": execute(options.tool.resolve(), directory, request)}
    except ToolError as error:
        reply = {"error": {"errorVersion": 1, "code": error.code}}
    except (OSError, RuntimeError, UnicodeError):
        reply = {"error": {"errorVersion": 1, "code": "local_io_error"}}
    print(json.dumps(reply))
    return int("error" in reply)


if __name__ == "__main__":
    sys.exit(main())
