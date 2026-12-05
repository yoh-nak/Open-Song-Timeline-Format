"""Read an oversized synthetic stereo audition through MCP stdio."""

import asyncio
from base64 import b64decode
from hashlib import sha256
import json
from pathlib import Path
import struct
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from jsonschema import Draft202012Validator

from block_automation_host import OfflineStepOffer
from check_parameter_mcp import exchange, receive, send
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from test_timed_offer import GainFixture


SAMPLES = [0.125] * 48000 + [-0.25] * 48000


async def serve(acknowledged):
    session = ReferencePluginSession("song", {"lead": GainFixture()}, lambda _: True, lambda *_: True)
    runs = []

    def render(key, points):
        runs.append((key, points))
        return {"status": "rendered", "samples": SAMPLES}

    offer = OfflineStepOffer({"id": "one-second", "frameCount": 48000}, lambda: session.catalog("lead"),
                             lambda key: key == "gain", render, sample_rate=48000, pcm_channels=2)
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
    assert runs == [("gain", [(1, 25)])]


async def check(acknowledged):
    process = await asyncio.create_subprocess_exec(sys.executable, str(Path(__file__).resolve()), "--serve",
                                                   str(acknowledged),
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
        fields = {key: offer[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
        fields.update(blockId=offer["block"]["id"], parameterId="gain", before=75, unit="percent",
                      points=[{"frameOffset": 1, "value": 25}])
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
        assert collected == struct.pack("<96000d", *SAMPLES)
        assert sha256(collected).hexdigest() == artifact["sha256"]
        assert await call("render_timed", error=True, instanceId="lead", proposal=proposal) == {"status": "stale-block"}
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()
    print("MCP timed audio: cancelled the render reply, recovered the descriptor, and verified all 768000 PCM bytes.")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--serve":
        asyncio.run(serve(Path(sys.argv[2])))
    elif len(sys.argv) == 1:
        with TemporaryDirectory(prefix="ostf-timed-audio-") as directory:
            asyncio.run(check(Path(directory) / "retained"))
    else:
        raise SystemExit("usage: check_timed_audio_mcp.py")
