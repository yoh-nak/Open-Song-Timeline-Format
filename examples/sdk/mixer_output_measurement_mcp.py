# SPDX-License-Identifier: MIT
"""Expose locally selected mixer report and WAV pairs through MCP stdio."""

import argparse
import asyncio
from contextlib import ExitStack
import json
import os
from pathlib import Path
import re
import stat
import sys

from anyio import Lock, to_thread
from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server

from mixer_output_measurement import MeasurementError, describe_verifier, verify_inputs


def error_result(code, reason=None):
    payload = {"errorVersion": 1, "code": code}
    if reason is not None:
        payload["reason"] = reason
    return types.CallToolResult(content=[types.TextContent(type="text", text=json.dumps(payload))],
                                structuredContent=payload, isError=True)


async def serve(pairs):
    descriptor = describe_verifier()
    selectable = None not in pairs
    input_schema = {"type": "object", "properties": {}, "additionalProperties": False}
    if selectable:
        input_schema["properties"]["pairId"] = {"type": "string", "enum": list(pairs)}
        input_schema["required"] = ["pairId"]
    tool = types.Tool(
        name=descriptor["name"],
        description="Verify the mixer measurement report and WAV selected by the local operator.",
        inputSchema=input_schema,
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
        if selectable:
            if (not isinstance(arguments, dict) or set(arguments) != {"pairId"}
                    or not isinstance(arguments["pairId"], str) or arguments["pairId"] not in pairs):
                return error_result("invalid_request")
            pair = pairs[arguments["pairId"]]
        elif arguments != {}:
            return error_result("invalid_request")
        else:
            pair = pairs[None]
        try:
            async with lock:
                return await to_thread.run_sync(verify_inputs, *pair)
        except MeasurementError as error:
            return error_result("verification_failed", error.reason)
        except OSError:
            return error_result("local_io_error")

    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


def open_input(stack, path):
    if not path.is_file():
        raise ValueError("Select an existing regular report file and WAV.")
    stream = stack.enter_context(path.open("rb"))
    if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
        raise ValueError("Select an existing regular report file and WAV.")
    return stream


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, nargs="?", help="Locally selected measurement JSON")
    parser.add_argument("wav", type=Path, nargs="?", help="Locally selected WAV")
    parser.add_argument("--pair", action="append", nargs=3, metavar=("ID", "REPORT", "WAV"),
                        help="Register a named report/WAV pair. May be repeated.")
    arguments = parser.parse_args()
    pairs = {}
    if arguments.pair:
        if arguments.report is not None or arguments.wav is not None:
            parser.error("--pair cannot be combined with positional files")
        for key, report, wav in arguments.pair:
            if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}", key) or key in pairs:
                parser.error("pair IDs must use 1 to 64 ASCII letters, digits, dots, underscores or hyphens, "
                             "start with a letter or digit, and be unique")
            pairs[key] = (Path(report), Path(wav))
    else:
        if arguments.report is None or arguments.wav is None:
            parser.error("select a positional report and WAV or supply --pair")
        pairs[None] = (arguments.report, arguments.wav)
    try:
        with ExitStack() as stack:
            inputs = {key: (open_input(stack, report), open_input(stack, wav)) for key, (report, wav) in pairs.items()}
            asyncio.run(serve(inputs))
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
