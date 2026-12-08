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


def make_pair(directory, multiplier=1):
    wav = directory / "copied.wav"
    report = directory / "measurement.json"
    with wave.open(str(wav), "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(struct.pack("<6h", 4 * multiplier, -7 * multiplier, 0, 0, 0, 2))
    wav_bytes = wav.read_bytes()
    report.write_text(json.dumps({
        "timelineStartFrame": 10, "timelineEndFrame": 13,
        "audioResult": {
            "sampleRateHz": 48000, "channels": 2, "sampleBits": 16, "outputFrames": 3,
            "wavIdentity": {"sha256": sha256(wav_bytes).hexdigest(), "bytes": len(wav_bytes)},
            "pcmMeasurement": {"peakPcmByChannel": [4 * multiplier, 7 * multiplier], "silentFrames": 1,
                               "nonzeroTimelineFrameRange": [10, 13]},
            "sourceRangeComparison": {"possibleTimelineFrameRanges": [[10, 12]], "nonzeroFramesInside": 1,
                                      "nonzeroFramesOutside": 1, "zeroFramesInside": 1},
        },
    }), encoding="utf-8")
    return report, wav


async def check_call(report, wav, descriptor, expected=None, *, reason=None):
    parameters = StdioServerParameters(command=sys.executable, args=[str(ADAPTER), str(report), str(wav)])
    async with stdio_client(parameters) as streams, ClientSession(*streams) as client:
        await client.initialize()
        tools = (await client.list_tools()).tools
        assert len(tools) == 1
        tool = tools[0]
        assert tool.name == descriptor["name"] and tool.annotations.readOnlyHint
        assert tool.inputSchema == {"type": "object", "properties": {}, "additionalProperties": False}
        assert tool.outputSchema == descriptor["outputSchema"]
        if reason is not None:
            response = await client.call_tool(tool.name, {})
            assert response.isError and response.structuredContent == {
                "errorVersion": 1, "code": "verification_failed", "reason": reason,
            }
            assert str(report) not in response.content[0].text and str(wav) not in response.content[0].text
            return
        invalid = await client.call_tool(tool.name, {"wav": "another.wav"})
        assert invalid.isError and invalid.structuredContent == {"errorVersion": 1, "code": "invalid_request"}
        for _ in range(2):
            response = await client.call_tool(tool.name, {})
            assert not response.isError and response.structuredContent == expected
            Draft202012Validator(tool.outputSchema).validate(response.structuredContent)


async def check_pair_selection(directory, descriptor):
    track, master = (directory / name for name in ("track", "master"))
    track.mkdir()
    master.mkdir()
    names = ("track", "master")
    pairs = (make_pair(track), make_pair(master, 2))
    configuration = [argument for key, files in zip(names, pairs, strict=True)
                     for argument in ("--pair", key, *map(str, files))]
    expected = {key: json.loads(subprocess.check_output([sys.executable, VERIFIER, *paths], timeout=10))
                for key, paths in zip(names, pairs, strict=True)}
    parameters = StdioServerParameters(command=sys.executable, args=[str(ADAPTER), *configuration])
    async with stdio_client(parameters) as streams, ClientSession(*streams) as client:
        await client.initialize()
        (tool,) = (await client.list_tools()).tools
        assert tool.name == descriptor["name"] and tool.outputSchema == descriptor["outputSchema"]
        assert tool.inputSchema == {"type": "object", "required": ["pairId"], "additionalProperties": False,
                                    "properties": {"pairId": {"type": "string", "enum": list(names)}}}
        for arguments in ({}, {"pairId": "missing"}, {"pairId": ["track"]}, {"pairId": "track", "wav": "alternate.wav"}):
            response = await client.call_tool(tool.name, arguments)
            assert response.isError and response.structuredContent == {"errorVersion": 1, "code": "invalid_request"}
        for key in ("master", "track", "master"):
            response = await client.call_tool(tool.name, {"pairId": key})
            assert not response.isError and response.structuredContent == expected[key]
    duplicate = subprocess.run([sys.executable, ADAPTER, *configuration, "--pair", "track", *pairs[0]],
                               capture_output=True, timeout=10)
    assert duplicate.returncode == 2 and b"and be unique" in duplicate.stderr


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
            await check_call(report, wav, descriptor, reason="wav_identity_mismatch")
        assert wav.read_bytes() == modified
        wav.write_bytes(before[1])
        for diagnostic, key, field, value in (
            ("pcm_measurement_mismatch", "pcmMeasurement", "silentFrames", 2),
            ("source_range_comparison_mismatch", "sourceRangeComparison", "nonzeroFramesInside", 0),
            ("report_invalid", "wavIdentity", "sha256", "not-a-sha256"),
        ):
            changed_report = json.loads(before[0])
            changed_report["audioResult"][key][field] = value
            report.write_text(json.dumps(changed_report), encoding="utf-8")
            with anyio.fail_after(30):
                await check_call(report, wav, descriptor, reason=diagnostic)
        report.write_text("{", encoding="utf-8")
        with anyio.fail_after(30):
            await check_call(report, wav, descriptor, reason="report_invalid")
        wrong_metadata = json.loads(before[0])
        wrong_metadata["audioResult"]["sampleRateHz"] = 44100
        report.write_text(json.dumps(wrong_metadata), encoding="utf-8")
        with anyio.fail_after(30):
            await check_call(report, wav, descriptor, reason="wav_metadata_mismatch")
        corrupt = b"not a WAV"
        wav.write_bytes(corrupt)
        corrupt_report = json.loads(before[0])
        corrupt_report["audioResult"]["wavIdentity"] = {"sha256": sha256(corrupt).hexdigest(), "bytes": len(corrupt)}
        report.write_text(json.dumps(corrupt_report), encoding="utf-8")
        with anyio.fail_after(30):
            await check_call(report, wav, descriptor, reason="wav_invalid")
        with anyio.fail_after(30):
            await check_pair_selection(Path(temporary), descriptor)
    print("MCP verified single and named WAV pairs and reported distinct reasons for invalid reports and mismatches.")


if __name__ == "__main__":
    anyio.run(check)
