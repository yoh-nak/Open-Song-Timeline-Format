# SPDX-License-Identifier: MIT
"""Probe the WAV delay adapter through its JSON-RPC stdio interface."""

import asyncio
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import wave

from jsonschema import Draft202012Validator


async def check(library, directory):
    source = directory / "source.wav"
    samples = (-32768, 32767, 16384, -1200, 1, -1)
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("=6h", *samples))
    original = source.read_bytes()
    server = await asyncio.create_subprocess_exec(
        sys.executable, Path(__file__).with_name("portable_dsp_delay_wav_mcp.py"), library, directory,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.PIPE,
    )
    request_id = 0

    async def call(method, params, *, notification=False):
        nonlocal request_id
        request = {"jsonrpc": "2.0", "method": method, "params": params}
        if not notification:
            request_id += 1
            request["id"] = request_id
        server.stdin.write((json.dumps(request) + "\n").encode())
        await server.stdin.drain()
        if not notification:
            reply = json.loads(await asyncio.wait_for(server.stdout.readline(), timeout=10))
            assert reply["id"] == request_id and "result" in reply, reply
            return reply["result"]

    try:
        init = await call("initialize", {"protocolVersion": "2025-11-25", "capabilities": {},
                                         "clientInfo": {"name": "independent-probe", "version": "1"}})
        assert "tools" in init["capabilities"]
        await call("notifications/initialized", {}, notification=True)
        tool, = (await call("tools/list", {}))["tools"]
        assert tool["name"] == "portable_dsp_wav_delay"
        assert tool["inputSchema"]["properties"]["blockFrames"]["default"] == 4096
        params = {"source": source.name, "destination": "出力.wav", "delayFrames": 2,
                  "blockFrames": 2, "includeTail": True}
        Draft202012Validator(tool["inputSchema"]).validate(params)
        reply = await call("tools/call", {"name": tool["name"], "arguments": params})
        assert not reply.get("isError"), reply
        result = reply["structuredContent"]
        Draft202012Validator(tool["outputSchema"]).validate(result)
        assert result["artifact"] == {"name": params["destination"], "mediaType": "audio/wav"}
        assert result["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                         "outputFrames": 5, "delayFrames": 2, "tailFrames": 2}
        destination = directory / params["destination"]
        written = destination.read_bytes()
        with wave.open(str(destination), "rb") as audio:
            assert audio.getparams()[:4] == (2, 2, 48000, 5)
            assert struct.unpack("=10h", audio.readframes(5)) == (0, 0, 0, 0, *samples)
        for overrides, code in (
            ({}, "output_open"),
            ({"source": "../source.wav"}, "invalid_audio_name"),
            ({"destination": "C:\\other.wav"}, "invalid_audio_name"),
            ({"destination": "CON.wav"}, "invalid_audio_name"),
            ({"blockFrames": True}, "invalid_request"),
            ({"source": "missing.wav"}, "input_open"),
        ):
            rejected = await call("tools/call", {"name": tool["name"], "arguments": params | overrides})
            assert rejected.get("isError") and rejected["structuredContent"] == {"errorVersion": 1, "code": code}
        assert source.read_bytes() == original and destination.read_bytes() == written
        assert {entry.name for entry in directory.iterdir()} == {source.name, destination.name}
    finally:
        server.stdin.close()
        _, errors = await asyncio.wait_for(server.communicate(), timeout=10)
        assert server.returncode == 0, errors.decode(errors="replace")


def check_chain(library, inspect_adapter, wav_tool, directory):
    script = Path(__file__).with_name("portable_dsp_delay_inspect_mcp.py")
    command = [sys.executable, script, library, inspect_adapter, wav_tool, directory]
    report = json.loads(subprocess.check_output([*command, "source.wav", "連携.wav", "--delay-frames", "2"], timeout=30))
    assert report["artifact"] == {"name": "連携.wav", "mediaType": "audio/wav"}
    assert report["audioResult"] == {"sampleRateHz": 48000, "channels": 2, "sourceFrames": 3,
                                     "outputFrames": 5, "delayFrames": 2, "tailFrames": 2}
    assert report["sourcePeakFrames"] == [0, 0]
    assert report["outputPeakFrames"] == [2, 2]
    assert report["peakFrameDelta"] == [2, 2]
    with wave.open(str(directory / "連携.wav"), "rb") as audio:
        assert struct.unpack("=10h", audio.readframes(5)) == (0, 0, 0, 0, -32768, 32767, 16384, -1200, 1, -1)

    with wave.open(str(directory / "empty.wav"), "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    empty = json.loads(subprocess.check_output([*command, "empty.wav", "empty-out.wav", "--delay-frames", "2"], timeout=30))
    assert empty["audioResult"]["outputFrames"] == 0
    assert empty["sourcePeakFrames"] == empty["outputPeakFrames"] == empty["peakFrameDelta"] == [None]


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4):
        raise SystemExit(f"Usage: {sys.argv[0]} SHARED_LIBRARY [INSPECT_ADAPTER WAV_TOOL]")
    with tempfile.TemporaryDirectory() as folder:
        library = Path(sys.argv[1]).resolve(strict=True)
        directory = Path(folder)
        asyncio.run(check(library, directory))
        if len(sys.argv) == 4:
            check_chain(library, Path(sys.argv[2]).resolve(strict=True), Path(sys.argv[3]).resolve(strict=True), directory)
