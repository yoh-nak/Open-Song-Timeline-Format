"""Replay confirmed timed steps on VST3 and CLAP through separate MCP processes."""

import asyncio
import json
from pathlib import Path
import sys

from jsonschema import Draft202012Validator

from check_native_automation import automation_command, native_step_offer, step_fixture
from check_parameter_mcp import exchange
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient


async def serve(paths, *, vst3):
    catalog, block = step_fixture(vst3=vst3)
    dispatched = []
    prompts = []
    session, offer = native_step_offer(automation_command(*paths, vst3=vst3), catalog, block, dispatched, vst3=vst3)

    def confirm(action, instance, _proposal):
        prompts.append((action, instance))
        return len(prompts) == 2

    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm,
                                      find_timed_offer=lambda _: offer)
    await serve_parameter_mcp(client)
    instance = catalog["instanceId"]
    assert prompts == [("render-timed", instance)] * 2
    assert dispatched == [[(1, 50), (3, 25)]]
    assert session.catalog(instance)["projectRevision"] == catalog["projectRevision"]


async def check_client(process, *, vst3):
    await exchange(process, "initialize", {
        "protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "ostf-steps", "version": "1"},
    }, 1)
    await exchange(process, "notifications/initialized", {})
    listed = await exchange(process, "tools/list", {}, 2)
    tools = {tool["name"]: tool for tool in listed["tools"]}
    assert tools["ostf_read_timed_offer"]["annotations"]["readOnlyHint"]
    assert tools["ostf_preview_timed_render"]["annotations"]["readOnlyHint"]
    assert not tools["ostf_render_timed"]["annotations"]["readOnlyHint"]
    validators = {}
    for name in ("read_timed_offer", "preview_timed_render", "render_timed"):
        schema = tools["ostf_" + name]["outputSchema"]
        Draft202012Validator.check_schema(schema)
        validators[name] = Draft202012Validator(schema)
    assert not validators["render_timed"].is_valid({"status": "rendered", "samples": [0.5]})
    assert not validators["read_timed_offer"].is_valid({"offer": {"operation": "automate-typed-plugin-parameter"}})
    request_id = 2

    async def call(name, *, error=False, **arguments):
        nonlocal request_id
        request_id += 1
        params = {"name": "ostf_" + name, "arguments": arguments}
        reply = await exchange(process, "tools/call", params, request_id)
        assert reply["isError"] is error, reply
        assert json.loads(reply["content"][0]["text"]) == reply["structuredContent"]
        if name in validators:
            validators[name].validate(reply["structuredContent"])
        return reply["structuredContent"]

    instance, = (await call("list_instances"))["instances"]
    descriptor = await call("describe")
    for method in descriptor["methods"]:
        name = method["name"].replace("-", "_")
        if name in validators:
            assert method["outputSchema"] == validators[name].schema
    key = instance["instanceId"]
    assert instance["plugin"]["format"] == ("vst3" if vst3 else "clap")
    offer = (await call("read_timed_offer", instanceId=key))["offer"]
    assert (offer["operation"], offer["requiredHostFeatures"]) == (
        "automate-typed-plugin-parameter", ["offline-step-render"],
    )
    assert offer["block"]["sampleRate"] == 48000 and offer["block"]["frameCount"] == 4
    audio_format = {"sampleRate": 48000, "frameCount": 4, "channelCount": 1 if vst3 else 2, "layout": "planar"}
    assert offer["audioFormat"] == audio_format
    parameter, = offer["parameterIds"]
    catalog = (await call("read_catalog", instanceId=key))["catalog"]
    row, = [entry for entry in catalog["parameters"] if entry["id"] == parameter]
    fields = {name: offer[name] for name in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
    fields.update(blockId=offer["block"]["id"], parameterId=parameter, before=row["value"], unit=row["unit"],
                  points=[{"frameOffset": 1, "value": 50}, {"frameOffset": 3, "value": 25}])
    request = {name: offer[name] for name in ("revision", "target", "operation")}
    route = {"instanceId": key, "proposal": json.dumps({**request, "input": fields})}
    assert await call("preview_timed_render", **route) == {"status": "checked"}
    assert await call("render_timed", error=True, confirmed=True, **route) == {"status": "invalid-request"}
    assert await call("render_timed", error=True, **route) == {"status": "confirmation-declined"}
    expected = [1, .5, .5, .25] + ([] if vst3 else [-1, -.5, -.5, -.25])
    assert await call("render_timed", **route) == {"status": "rendered", "samples": expected, "heldValue": 25,
                                                  "audioFormat": audio_format}
    assert await call("render_timed", error=True, **route) == {"status": "stale-block"}
    assert await call("read_timed_offer", instanceId=key) == {"offer": None}


async def check(paths):
    for vst3, pair in ((True, paths[:2]), (False, paths[2:])):
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(Path(__file__).resolve()), "--serve", "vst3" if vst3 else "clap", *pair,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        )
        try:
            await check_client(process, vst3=vst3)
            process.stdin.close()
            assert await asyncio.wait_for(process.wait(), timeout=10) == 0
        finally:
            if process.returncode is None:
                process.kill()
                await process.wait()
        print(f"{'VST3' if vst3 else 'CLAP'} MCP timed steps: matched all PCM samples and held gain; replay refused.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 4 and args[0] == "--serve" and args[1] in {"vst3", "clap"}:
        asyncio.run(serve(args[2:], vst3=args[1] == "vst3"))
    elif len(args) == 4:
        asyncio.run(check(args))
    else:
        raise SystemExit("usage: check_timed_step_mcp.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
