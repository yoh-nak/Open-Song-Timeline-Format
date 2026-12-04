# SPDX-License-Identifier: MIT
"""Render an offline delay over MCP and inspect both WAVs over a second connection."""

import argparse
import asyncio
from contextlib import AsyncExitStack
import json
from pathlib import Path
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def connect(stack, script, *arguments):
    parameters = StdioServerParameters(command=sys.executable, args=[str(script), *map(str, arguments)])
    streams = await stack.enter_async_context(stdio_client(parameters))
    session = await stack.enter_async_context(ClientSession(*streams))
    await session.initialize()
    return session


async def call(session, name, arguments):
    reply = await session.call_tool(name, arguments)
    result = reply.structuredContent
    if reply.isError or result is None:
        code = result.get("code") if isinstance(result, dict) else None
        raise RuntimeError(f"{name} failed: {code or 'no structured result'}")
    return result


async def peak_frames(session, name, frames):
    result = await call(session, "portable_dsp_wav_inspect", {
        "source": name, "startFrame": 0, "frameCount": frames,
        "framesPerWindow": max(1, frames), "includeWindowPeakFrames": True,
    })
    windows = result["windows"]
    if not windows:
        return [None] * result["channels"]
    window, = windows
    return window["peakFrames"]


async def delay_and_inspect(library, inspect_adapter, wav_tool, directory, *, source, destination, delay_frames):
    delay_adapter = Path(__file__).with_name("portable_dsp_delay_wav_mcp.py")
    async with AsyncExitStack() as stack:
        delay = await connect(stack, delay_adapter, library, directory)
        inspection = await connect(stack, inspect_adapter, wav_tool, directory)
        rendered = await call(delay, "portable_dsp_wav_delay", {
            "source": source, "destination": destination, "delayFrames": delay_frames, "includeTail": True,
        })
        audio = rendered["audioResult"]
        source_peaks = await peak_frames(inspection, source, audio["sourceFrames"])
        output_peaks = await peak_frames(inspection, rendered["artifact"]["name"], audio["outputFrames"])
    return rendered | {
        "sourcePeakFrames": source_peaks,
        "outputPeakFrames": output_peaks,
        "peakFrameDelta": [
            after - before if before is not None and after is not None else None
            for before, after in zip(source_peaks, output_peaks, strict=True)
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("inspect_adapter", type=Path, help="Path to wav_gain_mcp.py")
    parser.add_argument("wav_tool", type=Path, help="Path to the standalone WAV executable")
    parser.add_argument("audio_directory", type=Path)
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--delay-frames", type=int, required=True)
    options = parser.parse_args()
    result = asyncio.run(delay_and_inspect(
        options.library, options.inspect_adapter, options.wav_tool, options.audio_directory,
        source=options.source, destination=options.destination, delay_frames=options.delay_frames,
    ))
    print(json.dumps(result))


if __name__ == "__main__":
    main()
