"""Cancel local MCP replies after real AUv3 SQLite commits and recover the receipts."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import asynccontextmanager, closing, nullcontext
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from unittest.mock import patch

from jsonschema import Draft202012Validator

from block_automation_host import LINEAR_RAMP, OfflineStepOffer
from check_au_parameter_tree import BINDINGS, LEAD, SOURCE_PCM, running_instances
from check_native_parameter import make_typed_request
from check_parameter_mcp import exchange, receive, send
from check_saved_au_parameter_tree import read_checkpoint
from native_plugin_state_package import LIMITS, NativeState, build_package, read_bound_states
from native_state_checkpoint import PROJECT, _store
from ostf_sdk import ByteSequence
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from saved_parameter_backend import open_saved_plugin_session


async def serve_timed(probe):
    with running_instances(probe) as natives:
        session = ReferencePluginSession("auv3-mcp-render", natives, lambda _: True, lambda *_: True)
        attempt = 0

        def confirm(action, key, _source):
            nonlocal attempt
            assert (action, key) == ("render-timed", "mix")
            attempt += 1
            return attempt == 2

        def render(parameter_id, points):
            offset, duration, target = points[0]
            assert parameter_id == LEAD and len(points) == 1
            return natives["mix"]._send("render-ramps", f"{parameter_id} 1 {offset} {duration} {target}")

        offer = OfflineStepOffer(
            {"id": "auv3-audition", "frameCount": 512, "linearParameterIds": [LEAD]},
            lambda: session.catalog("mix"), lambda key: key == LEAD, render, operation=LINEAR_RAMP, sample_rate=48000,
            pcm_channels=1,
        )
        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm,
                                          find_timed_offer=lambda key: offer if key == "mix" else None)
        await serve_parameter_mcp(client)
        assert attempt == 2 and session.catalog("mix")["projectRevision"] == 1
        assert natives["copy"].render() == [sample * 0.75 for sample in SOURCE_PCM]


async def exercise_timed(process):
    call, _ = await open_client(process)
    descriptor = await call("describe")
    schemas = {method["name"]: method["outputSchema"] for method in descriptor["methods"] if "outputSchema" in method}
    offer = (await call("read_timed_offer", instanceId="mix"))["offer"]
    Draft202012Validator(schemas["read-timed-offer"]).validate({"offer": offer})
    fields = {key: offer[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
    fields.update(blockId=offer["block"]["id"], parameterId=LEAD, before=75, unit="percent",
                  points=[{"frameOffset": 1, "durationFrames": 2, "value": 25}])
    proposal = json.dumps({**{key: offer[key] for key in ("target", "operation", "revision")}, "input": fields})
    request = {"instanceId": "mix", "proposal": proposal}
    assert await call("preview_timed_render", **request) == {"status": "checked"}
    assert await call("render_timed", instanceId="copy", proposal=proposal) == {"status": "stale-block"}
    assert await call("render_timed", **request) == {"status": "confirmation-declined"}
    gains = [0.75, 0.75, 0.5] + [0.25] * 509
    expected = [sample * gain for sample, gain in zip(SOURCE_PCM * 128, gains, strict=True)]
    audio_format = {"sampleRate": 48000, "frameCount": 512, "channelCount": 1, "layout": "planar"}
    assert offer["audioFormat"] == audio_format
    rendered = await call("render_timed", **request)
    Draft202012Validator(schemas["render-timed"]).validate(rendered)
    assert rendered == {"status": "rendered", "samples": expected, "audioFormat": audio_format}
    assert await call("render_timed", **request) == {"status": "stale-block"}
    assert await call("read_timed_offer", instanceId="mix") == {"offer": None}
    print("AUv3 MCP timed render: matched all 512 PCM samples and refused cross-instance and replay requests.")


async def serve(probe, directory, *, reopen=False):
    with running_instances(probe) as natives, closing(_store(directory / "project.sqlite")) as store:
        states = tuple(NativeState(native.format, native.plugin_id, native.capture_state())
                       for native in natives.values())
        if reopen:
            checkpoint = store.read(PROJECT)
            assert checkpoint is not None and checkpoint.revision == "3"
            source = checkpoint.bytes.copy_bytes()
        else:
            source = build_package(states, bindings=tuple(BINDINGS.values()))
            original = ByteSequence.capture(source, LIMITS.max_archive_bytes)
            assert store.replace(PROJECT, None, original, "seed").revision == "1"

        def capture_views(_data, gains):
            actual = {key: native.render() for key, native in natives.items()}
            expected = {key: [sample * (gains[key] / 100) for sample in SOURCE_PCM] for key in natives}
            assert actual == expected
            return {"audio": ByteSequence.capture(json.dumps(actual).encode(), 4096)}

        project_id = "auv3-mcp-reopened" if reopen else "auv3-mcp"
        session, sync = open_saved_plugin_session(project_id, natives, store, capture_views,
                                                 lambda _: True, lambda *_: True, bindings=BINDINGS)

        def unexpected_render(*_):
            raise AssertionError("MCP timing discovery invoked the renderer")

        timed_offer = OfflineStepOffer(
            {"id": "auv3-mcp-block", "frameCount": 512, "linearParameterIds": [LEAD]},
            lambda: session.catalog("mix"), lambda key: key == LEAD, unexpected_render,
            operation=LINEAR_RAMP, sample_rate=48000, pcm_channels=1,
        )

        def find_offer(key):
            return timed_offer if key == "mix" else None

        approvals = []

        def confirm(action, key, _details):
            approvals.append((action, key))
            assert key == "mix"
            capture_views(source, {"mix": 25 if action == "undo" else 75, "copy": 75})
            return True

        client = ReferenceParameterClient(
            session, lambda key: reopen or key != "mix" or not (directory / "revoke-mix").exists(),
            lambda key, access, _: access == "read" or key == "mix", confirm,
            find_timed_offer=None if reopen else find_offer,
        )
        replace = store.replace
        cancellation = None

        with ThreadPoolExecutor(max_workers=1) as owner:
            def run_on_host(operation, is_cancelled):
                def run():
                    nonlocal cancellation
                    cancellation = is_cancelled
                    try:
                        return operation()
                    finally:
                        cancellation = None
                return owner.submit(run).result()

            def pause_after_commit(key, expected, data, operation):
                result = replace(key, expected, data, operation)
                if key == PROJECT:
                    timed_offer.expire()
                    assert result.state == "saved" and result.revision in {"2", "3"}
                    (directory / f"saved-{result.revision}").touch()
                    deadline = monotonic() + 12
                    while not cancellation():
                        assert monotonic() < deadline, "MCP client did not cancel"
                        sleep(0.01)
                return result

            with nullcontext() if reopen else patch.object(store, "replace", pause_after_commit):
                await serve_parameter_mcp(client, run_on_host=run_on_host)
        assert approvals == ([] if reopen else [("apply", "mix"), ("undo", "mix")])
        assert sync.project_revision == (1 if reopen else 3)
        states_by_device = read_bound_states(source, BINDINGS)
        assert all(native.capture_state() == states_by_device[key].data for key, native in natives.items())
        capture_views(source, {"mix": 75, "copy": 75})


async def open_client(process):
    reply = await exchange(process, "initialize", {
        "protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "ostf-auv3-test", "version": "1"},
    }, 1)
    assert reply["protocolVersion"] == "2025-11-25"
    await send(process, "notifications/initialized", {})
    tools = {tool["name"]: tool for tool in (await exchange(process, "tools/list", {}, 2))["tools"]}
    immediate = ("read_catalog", "preview_change", "apply_change", "read_change_receipt", "undo_change")
    schemas = {}
    for name in immediate:
        schema = tools[f"ostf_{name}"]["outputSchema"]
        Draft202012Validator.check_schema(schema)
        schemas[name] = Draft202012Validator(schema)
    request = 2

    async def call(name, **arguments):
        nonlocal request
        request += 1
        frame = {"name": f"ostf_{name}", "arguments": arguments}
        result = await exchange(process, "tools/call", frame, request)
        reply = result["structuredContent"]
        if name in schemas:
            schemas[name].validate(reply)
        if reply.get("status") == "rendered":
            assert result["isError"] is False
        return reply

    async def cancel_after_save(directory, revision, name, **arguments):
        nonlocal request
        request += 1
        frame = {"name": f"ostf_{name}", "arguments": arguments}
        database = directory / "project.sqlite"
        await send(process, "tools/call", frame, request)
        deadline = monotonic() + 8
        while not (directory / f"saved-{revision}").exists():
            assert monotonic() < deadline, f"No checkpoint at revision {revision}"
            await asyncio.sleep(0.01)
        archive = read_checkpoint(database, revision)
        await send(process, "notifications/cancelled", {"requestId": request})
        response = await receive(process)
        assert response["id"] == request and "error" in response, response
        return archive
    return call, cancel_after_save


async def exercise(process, directory):
    call, cancel_after_save = await open_client(process)
    database = directory / "project.sqlite"

    offer = (await call("read_timed_offer", instanceId="mix"))["offer"]
    assert offer["block"] == {"id": "auv3-mcp-block", "frameCount": 512, "sampleRate": 48000}
    assert offer["operation"] == LINEAR_RAMP and offer["parameterIds"] == [LEAD]
    assert await call("read_timed_offer", instanceId="copy") == {"offer": None}
    catalog = (await call("read_catalog", instanceId="mix"))["catalog"]
    lead, = [row for row in catalog["parameters"] if row["id"] == LEAD]
    proposal = make_typed_request({**catalog, "parameters": [lead]}, 25).decode()
    original = read_checkpoint(database, 1)
    assert {item["instanceId"] for item in (await call("list_instances"))["instances"]} == {"mix", "copy"}
    peer = (await call("read_catalog", instanceId="copy"))["catalog"]
    peer_lead, = [row for row in peer["parameters"] if row["id"] == LEAD]
    assert peer_lead["access"]["read"] and not peer_lead["access"]["write"]
    denied = make_typed_request({**peer, "parameters": [peer_lead]}, 25).decode()
    assert await call("preview_change", instanceId="copy", proposal=denied) == {"status": "denied"}
    peer_route = {"instanceId": "copy", "requestId": "read-only-au"}
    assert await call("apply_change", **peer_route, proposal=denied) == {"status": "denied"}
    assert await call("read_change_receipt", **peer_route) == {"status": "not-found"}
    assert await call("read_catalog", instanceId="copy") == {"catalog": peer}
    assert read_checkpoint(database, 1) == original
    apply = {"instanceId": "mix", "requestId": "apply-au", "proposal": proposal}
    committed = await cancel_after_save(directory, 2, "apply_change", **apply)
    assert await call("read_timed_offer", instanceId="mix") == {"offer": None}
    states = read_bound_states(original, BINDINGS)
    changed = read_bound_states(committed, BINDINGS)
    assert changed["mix"] != states["mix"] and changed["copy"] == states["copy"]
    assert await call("read_catalog", instanceId="copy") == {"catalog": {**peer, "projectRevision": 2}}
    applied = {"status": "applied", "revision": 2, "value": 25}
    assert await call("read_change_receipt", instanceId="mix", requestId="apply-au") == applied
    assert await call("apply_change", **apply) == applied
    assert read_checkpoint(database, 2) == committed
    undo = {"instanceId": "mix", "requestId": "undo-au", "projectRevision": 2}
    assert await cancel_after_save(directory, 3, "undo_change", **undo) == original
    undone = {"status": "applied", "revision": 3, "value": 75}
    assert await call("read_change_receipt", instanceId="mix", requestId="undo-au") == undone
    assert await call("undo_change", **undo) == undone

    (directory / "revoke-mix").touch()
    for request_id in ("apply-au", "undo-au"):
        assert await call("read_change_receipt", instanceId="mix", requestId=request_id) == {"status": "denied"}
    assert await call("apply_change", **apply) == {"status": "denied"}
    assert await call("undo_change", **undo) == {"status": "denied"}
    assert await call("read_catalog", instanceId="mix") == {"catalog": None}
    assert await call("read_catalog", instanceId="copy") == {"catalog": {**peer, "projectRevision": 3}}
    assert read_checkpoint(database, 3) == original
    return original, apply, undo


@asynccontextmanager
async def running_server(probe, root, mode):
    process = await asyncio.create_subprocess_exec(sys.executable, str(Path(__file__).resolve()),
                                                   mode, str(probe), root,
                                                   stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE)
    try:
        yield process
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()


async def check(probe):
    with TemporaryDirectory(prefix="ostf-auv3-mcp-") as root:
        async with running_server(probe, root, "--timed") as process:
            await exercise_timed(process)
        async with running_server(probe, root, "--server") as process:
            original, apply, undo = await exercise(process, Path(root))
        async with running_server(probe, root, "--reopen") as process:
            call, _ = await open_client(process)
            catalog = (await call("read_catalog", instanceId="mix"))["catalog"]
            assert catalog["projectId"] == "auv3-mcp-reopened"
            for request_id in ("apply-au", "undo-au"):
                assert await call("read_change_receipt", instanceId="mix", requestId=request_id) == {"status": "not-found"}
            assert await call("apply_change", **apply) == {"status": "wrong-target"}
            assert await call("undo_change", **{**undo, "projectRevision": catalog["projectRevision"]}) == {"status": "no-undo"}
        assert read_checkpoint(Path(root) / "project.sqlite", 3) == original
    print("AUv3 MCP stdio: discovered the scoped offline ramp and hid it after the host expired its block.")
    print("AUv3 MCP stdio: recovered committed Apply and Undo after cancelling both responses; exact OSTFP and PCM verified.")
    print("AUv3 MCP mixed grants: read-only copy stayed visible with no edit, approval or receipt.")
    print("AUv3 MCP stdio: revoked device denied prior receipts; a fresh process exposed no prior receipts or Undo.")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--timed":
        asyncio.run(serve_timed(Path(sys.argv[2])))
    elif len(sys.argv) == 4 and sys.argv[1] in {"--server", "--reopen"}:
        asyncio.run(serve(Path(sys.argv[2]), Path(sys.argv[3]), reopen=sys.argv[1] == "--reopen"))
    elif len(sys.argv) == 2:
        asyncio.run(check(Path(sys.argv[1]).resolve(strict=True)))
    else:
        raise SystemExit("usage: check_saved_au_mcp.py AU_PARAMETER_TREE_PROBE")
