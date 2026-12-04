# SPDX-License-Identifier: MIT
"""Expose the independent Portable DSP WAV delay through local MCP stdio."""

import argparse
import asyncio
import json
import os
from pathlib import Path, PureWindowsPath
import sys
import wave

from jsonschema import Draft202012Validator
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from portable_dsp_delay import FixedDelay
from portable_dsp_delay_wav import DEFAULT_BLOCK_FRAMES, describe_delay_wav, process_delay_wav


def audio_name(name):
    windows_name = PureWindowsPath(name)
    return (
        name.lower().endswith(".wav")
        and len(name) > 4
        and not any(mark in name for mark in '/\\:<>\"|?*')
        and not any(ord(character) < 32 or 0xD800 <= ord(character) <= 0xDFFF for character in name)
        and not windows_name.is_reserved()
    )


def error_result(code):
    payload = {"errorVersion": 1, "code": code}
    return types.CallToolResult(content=[types.TextContent(type="text", text=json.dumps(payload))],
                                structuredContent=payload, isError=True)


async def serve(library, directory):
    descriptor = describe_delay_wav()
    schema = descriptor["inputSchema"]
    for key in ("source", "destination"):
        schema["properties"][key]["description"] = "WAV file name in the configured audio directory."
    validation = Draft202012Validator(schema)
    artifact = {
        "type": "object", "required": ["name", "mediaType"], "additionalProperties": False,
        "properties": {"name": {"type": "string", "minLength": 1}, "mediaType": {"const": "audio/wav"}},
    }
    tool = types.Tool(
        name=descriptor["name"],
        description=descriptor["description"],
        inputSchema=schema,
        outputSchema={
            "type": "object", "required": ["artifact", "audioResult"], "additionalProperties": False,
            "properties": {"artifact": artifact, "audioResult": descriptor["outputSchema"]},
        },
        annotations=types.ToolAnnotations(
            readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False,
        ),
    )

    server = Server("portable-dsp-wav-delay")

    @server.list_tools()
    async def list_tools():
        return [tool]

    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        if name != tool.name:
            return error_result("unknown_tool")
        if not validation.is_valid(arguments):
            return error_result("invalid_request")
        if not all(audio_name(arguments[key]) for key in ("source", "destination")):
            return error_result("invalid_audio_name")
        source = directory / arguments["source"]
        destination = directory / arguments["destination"]
        try:
            if source.is_symlink():
                return error_result("invalid_audio_name")
            if not source.is_file():
                return error_result("input_open")
            if os.path.lexists(destination):
                return error_result("output_open")
            result = await asyncio.to_thread(
                process_delay_wav, library, source, destination,
                delay_frames=arguments["delayFrames"], block_frames=arguments.get("blockFrames", DEFAULT_BLOCK_FRAMES),
                include_tail=arguments.get("includeTail", False),
            )
        except FileExistsError:
            return error_result("output_open")
        except (EOFError, wave.Error):
            return error_result("invalid_wave")
        except ValueError:
            return error_result("invalid_input")
        except (MemoryError, RuntimeError):
            return error_result("processing_failed")
        except OSError:
            return error_result("local_io_error")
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
        with FixedDelay(library, sample_rate_hz=48000, max_block_frames=1, channels=1, delay_frames=1):
            pass
        asyncio.run(serve(library, directory))
    except (OSError, RuntimeError, ValueError, MemoryError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
