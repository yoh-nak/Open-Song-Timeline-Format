"""Replay a mixed-format Global Mix transaction from separate pipe and MCP clients."""

import asyncio
import json
from pathlib import Path
import sys

from jsonschema import Draft202012Validator

from check_native_parameter import open_native
from check_parameter_mcp import exchange
from check_parameter_pipe import prepare_native_inventory_capture
from parameter_mcp import serve_parameter_mcp
from parameter_pipe import (
    GLOBAL_BATCH_APPLY_METHOD as APPLY, GLOBAL_BATCH_PREVIEW_METHOD as PREVIEW,
    GLOBAL_BATCH_RECEIPT_METHOD as RECEIPT, GLOBAL_BATCH_UNDO_METHOD as UNDO,
    GLOBAL_INVENTORY_METHOD as INVENTORY, MAX_FRAME_BYTES, serve_parameter_pipe,
)
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


def serve_fixture(transport, paths):
    with open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass:
        backends = {"vocal": vocal, "bass": bass}
        capture = prepare_native_inventory_capture(backends)
        session = ReferencePluginSession(
            "mix", backends, lambda _: True, lambda *_: True,
            capture_inventory_layout=capture, enable_global_mix_transactions=True,
        )
        states = {key: device.capture_state() for key, device in backends.items()}
        approvals = []

        def confirm(action, target, _details):
            approvals.append((action, target))
            return len(approvals) > 1

        client = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, confirm,
            allows_inventory_track=lambda _: True, allows_inventory_endpoint=lambda _: True,
        )
        if transport == "pipe":
            serve_parameter_pipe(client, sys.stdin.buffer, sys.stdout.buffer)
        else:
            asyncio.run(serve_parameter_mcp(client))
        assert approvals == [(APPLY, "global-mix"), (APPLY, "global-mix"), (UNDO, "global-mix")], approvals
        assert [device.applications for device in backends.values()] == [[25], [75]]
        assert {key: device.capture_state() for key, device in backends.items()} == states
        assert client.read_global_mix_batch_receipt("apply") == {"status": "denied"}


def make_proposal(inventory):
    changes = []
    desired = {"vocal": 25, "bass": 75}
    for track in inventory["tracks"]:
        for row in track["plugins"]:
            catalog = row["catalog"]
            parameter, = catalog["parameters"]
            changes.append({
                "trackId": track["trackId"], "instanceId": row["instanceId"], **catalog["plugin"],
                "parameterId": parameter["id"], "catalogRevision": catalog["catalogRevision"],
                "unit": parameter["unit"], "before": parameter["value"], "after": desired[row["instanceId"]],
            })
    return json.dumps({
        "revision": 1, "operation": "set-global-mix-parameters", "target": "global-mix",
        "input": {"projectId": inventory["projectId"], "projectRevision": inventory["projectRevision"],
                  "reason": "Review two tracks together", "changes": changes},
    })


async def check_client(process, transport):
    rpc_id = 2
    if transport == "mcp":
        await exchange(process, "initialize", {
            "protocolVersion": "2025-11-25", "capabilities": {},
            "clientInfo": {"name": "global-mix-fixture", "version": "1"},
        }, 1)
        await exchange(process, "notifications/initialized", {})
        listed = await exchange(process, "tools/list", {}, 2)
        mcp_tools = {tool["name"]: tool for tool in listed["tools"]}

    validators = {}

    async def call(method, **arguments):
        nonlocal rpc_id
        if transport == "pipe":
            process.stdin.write(json.dumps({"method": method, **arguments}).encode() + b"\n")
            await process.stdin.drain()
            reply = json.loads(await asyncio.wait_for(process.stdout.readline(), timeout=10))
        else:
            rpc_id += 1
            response = await exchange(process, "tools/call", {
                "name": "ostf_" + method.replace("-", "_"), "arguments": arguments,
            }, rpc_id)
            reply = response["structuredContent"]
            assert json.loads(response["content"][0]["text"]) == reply
            assert response["isError"] == (reply.get("status") not in {None, "ok", "checked", "applied"})
        if method in validators:
            validators[method].validate(reply)
        return reply

    descriptor = await call("describe")
    entries = {entry["name"]: entry for entry in descriptor["methods"]}
    for method in (INVENTORY, PREVIEW, APPLY, UNDO, RECEIPT):
        entry = entries[method]
        assert entry["hostConfirmation"] == (method in {APPLY, UNDO})
        Draft202012Validator.check_schema(entry["outputSchema"])
        validators[method] = Draft202012Validator(entry["outputSchema"])
        if transport == "mcp":
            tool = mcp_tools["ostf_" + method.replace("-", "_")]
            assert tool["annotations"]["readOnlyHint"] is not entry["hostConfirmation"]
            assert tool["outputSchema"] == entry["outputSchema"]
    assert entries[UNDO]["inputSchema"]["properties"]["projectRevision"]["type"] == "integer"

    initial = (await call(INVENTORY))["inventory"]
    proposal = make_proposal(initial)
    assert (await call(PREVIEW, proposal=proposal))["status"] == "checked"
    assert await call(APPLY, proposal=proposal, requestId="apply", confirmed=True) == {"status": "invalid-request"}
    assert await call(APPLY, proposal=proposal, requestId="apply") == {"status": "confirmation-declined"}
    assert await call(RECEIPT, requestId="apply") == {"status": "not-found"}
    assert (await call(INVENTORY))["inventory"] == initial

    applied = {"status": "applied", "revision": 2, "changed": 2}
    assert await call(APPLY, proposal=proposal, requestId="apply") == applied
    assert await call(APPLY, proposal=proposal, requestId="apply") == applied
    assert await call(RECEIPT, requestId="apply") == applied
    assert await call(APPLY, proposal=proposal + " ", requestId="apply") == {"status": "request-id-conflict"}
    for key, value in (("vocal", 25), ("bass", 75)):
        catalog = (await call("read-catalog", instanceId=key))["catalog"]
        assert catalog["parameters"][0]["value"] == value

    assert await call(UNDO, projectRevision=True, requestId="undo") == {"status": "invalid-request"}
    assert await call(UNDO, projectRevision=1, requestId="undo") == {"status": "stale"}
    undone = {"status": "applied", "revision": 3, "changed": 2}
    assert await call(UNDO, projectRevision=2, requestId="undo") == undone
    assert await call(UNDO, projectRevision=2, requestId="undo") == undone
    assert await call(RECEIPT, requestId="undo") == undone
    assert await call(UNDO, projectRevision=3, requestId="undo") == {"status": "request-id-conflict"}
    assert (await call(INVENTORY))["inventory"]["projectRevision"] == 3


async def check(paths):
    for transport in ("pipe", "mcp"):
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(Path(__file__).resolve()), "--serve", transport, *paths,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, limit=MAX_FRAME_BYTES,
        )
        try:
            await check_client(process, transport)
        finally:
            process.stdin.close()
            exit_code = await asyncio.wait_for(process.wait(), timeout=10)
        assert exit_code == 0
        print(f"{transport}: confirmed one batch edit and one Undo across native VST3 and CLAP; exact state restored")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"]:
        serve_fixture(sys.argv[2], sys.argv[3:])
    elif len(sys.argv) == 5:
        asyncio.run(check(sys.argv[1:]))
    else:
        raise SystemExit("Usage: check_global_mix_batch_transport.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
