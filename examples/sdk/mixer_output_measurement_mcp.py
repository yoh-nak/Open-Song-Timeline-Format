# SPDX-License-Identifier: MIT
"""Expose a locally selected mixer report and WAV pair through MCP stdio."""

import argparse
import asyncio
import json
import os
from pathlib import Path
import stat
import sys
import wave

from anyio import Lock, to_thread
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from mixer_output_measurement import describe_verifier, verify_inputs


def error_result(code):
    payload = {"errorVersion": 1, "code": code}
    return types.CallToolResult(content=[types.TextContent(type="text", text=json.dumps(payload))],
                                structuredContent=payload, isError=True)


async def serve(report, wav):
    descriptor = describe_verifier()
    tool = types.Tool(
        name=descriptor["name"],
        description="Verify the mixer measurement report and WAV selected by the local operator.",
        inputSchema={"type": "object", "properties": {}, "additionalProperties": False},
        outputSchema=descriptor["outputSchema"],
        annotations=types.ToolAnnotations(
            readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False,
        ),
    )
    server = Server("ostf-mixer-wav-verification")
    lock = Lock()

    @server.list_tools()
    async def list_tools():
        return [tool]

    @server.call_tool(validate_input=False)
    async def call_tool(name, arguments):
        if name != tool.name:
            return error_result("unknown_tool")
        if arguments != {}:
            return error_result("invalid_request")
        try:
            async with lock:
                return await to_thread.run_sync(verify_inputs, report, wav)
        except (KeyError, TypeError, ValueError, EOFError, wave.Error):
            return error_result("verification_failed")
        except OSError:
            return error_result("local_io_error")

    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Locally selected measurement JSON")
    parser.add_argument("wav", type=Path, help="Locally selected WAV")
    arguments = parser.parse_args()
    try:
        if not (arguments.report.is_file() and arguments.wav.is_file()):
            raise ValueError("Select an existing regular report file and WAV.")
        with arguments.report.open("rb") as report, arguments.wav.open("rb") as wav:
            if not all(stat.S_ISREG(os.fstat(source.fileno()).st_mode) for source in (report, wav)):
                raise ValueError("Select an existing regular report file and WAV.")
            asyncio.run(serve(report, wav))
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
