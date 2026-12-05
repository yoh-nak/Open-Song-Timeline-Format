"""Read oversized stereo reference and native AUv3 auditions through MCP stdio."""

import asyncio
from base64 import b64decode
from contextlib import nullcontext
from hashlib import sha256
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from jsonschema import Draft202012Validator

from block_automation_host import OfflineStepOffer
from check_au_parameter_tree import LEAD, SOURCE_PCM, running_instances
from check_parameter_mcp import exchange, receive, send
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from test_timed_offer import GainFixture


SAMPLES = [0.125] * 48000 + [-0.25] * 48000
NATIVE_BLOCK_FRAMES = 512
NATIVE_FRAMES = NATIVE_BLOCK_FRAMES * 96


def fixture_settings(native):
    if native:
        return NATIVE_FRAMES, 1, LEAD, [(1, 25), (NATIVE_FRAMES - 3, 50)]
    return 48000, 2, "gain", [(1, 25)]


def render_native(native, key, points):
    samples = []
    for start in range(0, NATIVE_FRAMES, NATIVE_BLOCK_FRAMES):
        block_points = [(frame - start, value) for frame, value in points if start <= frame < start + NATIVE_BLOCK_FRAMES]
        if block_points:
            fields = " ".join(f"{offset} {value}" for offset, value in block_points)
            reply = native._send("render-steps", f"{key} {len(block_points)} {fields}")
        else:
            reply = native._send("render-block")
        assert reply["status"] == "rendered" and len(reply["samples"]) == NATIVE_BLOCK_FRAMES
        samples.extend(reply["samples"])
    return samples


async def serve(acknowledged, probe):
    with running_instances(probe) if probe else nullcontext(None) as instances:
        await serve_audition(acknowledged, instances)


async def serve_audition(acknowledged, instances):
    native = instances["mix"] if instances else None
    session = ReferencePluginSession("song", {"lead": native or GainFixture()}, lambda _: True, lambda *_: True)
    frames, channels, parameter, expected_points = fixture_settings(native is not None)
    runs = []

    def render(key, points):
        runs.append((key, points))
        samples = render_native(native, key, points) if native else SAMPLES
        return {"status": "rendered", "samples": samples}

    offer = OfflineStepOffer({"id": "long-audition", "frameCount": frames}, lambda: session.catalog("lead"),
                             lambda key: key == parameter, render, max_points=2, sample_rate=48000,
                             pcm_channels=channels)
    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True,
                                      find_timed_offer=lambda _: offer)

    def run_on_host(operation, is_cancelled):
        result = operation()
        if isinstance(result, dict) and "audioArtifact" in result and not acknowledged.exists():
            acknowledged.touch()
            deadline = monotonic() + 10
            while not is_cancelled():
                assert monotonic() < deadline, "MCP client did not cancel the completed render"
                sleep(0.01)
        return result

    await serve_parameter_mcp(client, run_on_host=run_on_host)
    assert runs == [(parameter, expected_points)]
    if native:
        assert next(row["value"] for row in native.snapshot()["parameters"] if row["id"] == LEAD) == 50
        assert instances["copy"].render() == [sample * 0.75 for sample in SOURCE_PCM]


async def check(acknowledged, probe):
    process = await asyncio.create_subprocess_exec(sys.executable, str(Path(__file__).resolve()), "--serve",
                                                   str(acknowledged), *((str(probe),) if probe else ()),
                                                   stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE)
    try:
        await exchange(process, "initialize", {
            "protocolVersion": "2025-11-25", "capabilities": {},
            "clientInfo": {"name": "ostf-audio-artifact-test", "version": "1"},
        }, 1)
        await exchange(process, "notifications/initialized", {})
        tools = (await exchange(process, "tools/list", {}, 2))["tools"]
        schemas = {tool["name"]: Draft202012Validator(tool["outputSchema"]) for tool in tools if "outputSchema" in tool}
        sequence = 2

        async def call(method, *, error=False, **arguments):
            nonlocal sequence
            sequence += 1
            name = "ostf_" + method
            response = await exchange(process, "tools/call", {"name": name, "arguments": arguments}, sequence)
            assert response["isError"] is error, response
            result = response["structuredContent"]
            schemas[name].validate(result)
            return result

        offer = (await call("read_timed_offer", instanceId="lead"))["offer"]
        frames, channels, parameter, points = fixture_settings(probe is not None)
        assert offer["audioFormat"] == {"sampleRate": 48000, "frameCount": frames,
                                        "channelCount": channels, "layout": "planar"}
        fields = {key: offer[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
        fields.update(blockId=offer["block"]["id"], parameterId=parameter, before=75, unit="percent",
                      points=[{"frameOffset": frame, "value": value} for frame, value in points])
        proposal = json.dumps({**{key: offer[key] for key in ("revision", "target", "operation")}, "input": fields})
        lookup = {"instanceId": "lead", "blockId": offer["block"]["id"]}
        assert await call("read_timed_audio_result", error=True, **lookup) == {"status": "not-found"}
        sequence += 1
        await send(process, "tools/call", {
            "name": "ostf_render_timed", "arguments": {"instanceId": "lead", "proposal": proposal},
        }, sequence)
        deadline = monotonic() + 10
        while not acknowledged.exists():
            assert monotonic() < deadline, "MCP render did not retain audio"
            await asyncio.sleep(0.01)
        await send(process, "notifications/cancelled", {"requestId": sequence})
        cancelled = await receive(process)
        assert cancelled["id"] == sequence and "error" in cancelled, cancelled
        result = await call("read_timed_audio_result", **lookup)
        assert await call("read_timed_audio_result", **lookup) == result
        assert result["audioFormat"] == offer["audioFormat"] and "samples" not in result
        artifact = result["audioArtifact"]
        collected = bytearray()
        for offset in range(0, artifact["byteLength"], artifact["maxChunkBytes"]):
            length = min(artifact["byteLength"] - offset, artifact["maxChunkBytes"])
            reply = await call("read_timed_audio", instanceId="lead", artifactId=artifact["id"],
                               byteOffset=offset, byteLength=length)
            assert reply["byteOffset"] == offset and reply["byteLength"] == length
            collected += b64decode(reply["dataBase64"], validate=True)
        expected = SAMPLES
        if probe:
            gains = [0.75] + [0.25] * (frames - 4) + [0.5] * 3
            expected = [sample * gain for sample, gain in zip(SOURCE_PCM * (frames // 4), gains, strict=True)]
        assert collected == struct.pack(f"<{len(expected)}d", *expected)
        assert sha256(collected).hexdigest() == artifact["sha256"]
        assert await call("render_timed", error=True, instanceId="lead", proposal=proposal) == {"status": "stale-block"}
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()
    label = "native AUv3" if probe else "synthetic stereo"
    print(f"MCP timed audio ({label}): cancelled the render reply, recovered the descriptor, "
          f"and verified all {len(collected)} PCM bytes.")


if __name__ == "__main__":
    if len(sys.argv) in {3, 4} and sys.argv[1] == "--serve":
        asyncio.run(serve(Path(sys.argv[2]), Path(sys.argv[3]) if len(sys.argv) == 4 else None))
    elif len(sys.argv) in {1, 2}:
        probe = Path(sys.argv[1]).resolve(strict=True) if len(sys.argv) == 2 else None
        with TemporaryDirectory(prefix="ostf-timed-audio-") as directory:
            asyncio.run(check(Path(directory) / "retained", probe))
    else:
        raise SystemExit("usage: check_timed_audio_mcp.py [AU_PARAMETER_TREE_PROBE]")
