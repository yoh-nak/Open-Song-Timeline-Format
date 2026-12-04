# SPDX-License-Identifier: MIT
"""Serve the standalone WAV gain tool over local MCP stdio."""

import argparse
import asyncio
import json
from pathlib import Path
import sys

from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from wav_gain_client import ToolError
from wav_gain_local_tool import execute


def tool_result(payload, *, failed=False):
    return types.CallToolResult(
        content=[types.TextContent(type="text", text=json.dumps(payload))],
        structuredContent=payload,
        isError=failed,
    )


async def serve(executable, directory):
    description = execute(executable, directory, {"method": "describe"})
    tool = types.Tool(
        name=description["name"],
        description=description["description"],
        inputSchema=description["inputSchema"],
        annotations=types.ToolAnnotations(
            readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False,
        ),
    )
    server = Server("portable-dsp-wav-gain")

    @server.list_tools()
    async def list_tools():
        return [tool]

    # The existing local adapter validates the arguments and preserves its error codes.
    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        try:
            if name != tool.name:
                raise ToolError("unknown_tool")
            result = await asyncio.to_thread(
                execute, executable, directory, {"method": "render", "arguments": arguments},
            )
        except ToolError as error:
            return tool_result({"errorVersion": description["errorVersion"], "code": error.code}, failed=True)
        except (OSError, RuntimeError, UnicodeError):
            return tool_result({"errorVersion": description["errorVersion"], "code": "local_io_error"}, failed=True)
        return tool_result(result)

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
