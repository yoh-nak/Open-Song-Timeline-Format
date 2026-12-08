# SPDX-License-Identifier: MIT
"""Check the mixer measurement MCP adapter with an independent stdio client."""

from hashlib import sha256
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

import anyio
from jsonschema import Draft202012Validator
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


HERE = Path(__file__).resolve().parent
VERIFIER = HERE / "mixer_output_measurement.py"
ADAPTER = HERE / "mixer_output_measurement_mcp.py"


def make_pair(directory):
    wav = directory / "copied.wav"
    report = directory / "measurement.json"
    with wave.open(str(wav), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<6h", 4, -7, 0, 0, 0, 2))
    wav_bytes = wav.read_bytes()
    report.write_text(json.dumps({
        "timelineStartFrame": 10, "timelineEndFrame": 13,
        "audioResult": {
            "sampleRateHz": 48000, "channels": 2, "sampleBits": 16, "outputFrames": 3,
            "wavIdentity": {"sha256": sha256(wav_bytes).hexdigest(), "bytes": len(wav_bytes)},
            "pcmMeasurement": {"peakPcmByChannel": [4, 7], "silentFrames": 1, "nonzeroTimelineFrameRange": [10, 13]},
            "sourceRangeComparison": {"possibleTimelineFrameRanges": [[10, 12]], "nonzeroFramesInside": 1,
                                      "nonzeroFramesOutside": 1, "zeroFramesInside": 1},
        },
    }), encoding="utf-8")
    return report, wav


async def check_call(report, wav, descriptor, expected):
    parameters = StdioServerParameters(command=sys.executable, args=[str(ADAPTER), str(report), str(wav)])
    async with stdio_client(parameters) as streams, ClientSession(*streams) as client:
        await client.initialize()
        tools = (await client.list_tools()).tools
        assert len(tools) == 1
        tool = tools[0]
        assert tool.name == descriptor["name"] and tool.annotations.readOnlyHint
        assert tool.inputSchema == {"type": "object", "properties": {}, "additionalProperties": False}
        assert tool.outputSchema == descriptor["outputSchema"]
        if expected is None:
            response = await client.call_tool(tool.name, {})
            assert response.isError and response.structuredContent == {"errorVersion": 1, "code": "verification_failed"}
            return
        invalid = await client.call_tool(tool.name, {"wav": "another.wav"})
        assert invalid.isError and invalid.structuredContent == {"errorVersion": 1, "code": "invalid_request"}
        for _ in range(2):
            response = await client.call_tool(tool.name, {})
            assert not response.isError and response.structuredContent == expected
            Draft202012Validator(tool.outputSchema).validate(response.structuredContent)


async def check():
    descriptor = json.loads(subprocess.check_output([sys.executable, VERIFIER, "--describe"], timeout=10))
    with TemporaryDirectory(prefix="ostf-mixer-verifier-") as temporary:
        report, wav = make_pair(Path(temporary))
        before = report.read_bytes(), wav.read_bytes()
        expected = json.loads(subprocess.check_output([sys.executable, VERIFIER, report, wav], timeout=10))
        with anyio.fail_after(30):
            await check_call(report, wav, descriptor, expected)
        assert (report.read_bytes(), wav.read_bytes()) == before
        modified = bytearray(before[1])
        modified[-1] ^= 1
        wav.write_bytes(modified)
        with anyio.fail_after(30):
            await check_call(report, wav, descriptor, None)
        assert wav.read_bytes() == modified
    print("MCP verified the selected WAV twice, rejected replacement arguments, and detected modified PCM.")


if __name__ == "__main__":
    anyio.run(check)
