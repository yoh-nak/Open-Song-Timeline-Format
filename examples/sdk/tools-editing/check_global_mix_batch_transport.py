"""Replay a mixed-format Global Mix transaction from separate pipe and MCP clients."""

import asyncio
from contextlib import closing, nullcontext
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from jsonschema import Draft202012Validator

from check_native_parameter import open_native
from check_parameter_mcp import exchange
from check_parameter_pipe import prepare_native_inventory_capture
from native_plugin_state_package import LIMITS, NativeState, build_package, fixture_binding, read_states
from native_state_checkpoint import _store
from ostf_sdk import ByteSequence
from parameter_mcp import serve_parameter_mcp
from parameter_pipe import (
    EFFECT_CHAIN_METHOD as CHAIN, EFFECT_CHAIN_PREVIEW_METHOD as CHAIN_PREVIEW,
    GLOBAL_BATCH_APPLY_METHOD as APPLY, GLOBAL_BATCH_PREVIEW_METHOD as PREVIEW,
    GLOBAL_BATCH_RECEIPT_METHOD as RECEIPT, GLOBAL_BATCH_UNDO_METHOD as UNDO,
    GLOBAL_INVENTORY_METHOD as INVENTORY, MAX_FRAME_BYTES, serve_parameter_pipe,
)
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from saved_global_mix import SavedGlobalMix

PROJECT = "mix"


def serve_fixture(transport, paths, database):
    storage = closing(_store(database)) if database else nullcontext()
    with open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass, storage as store:
        backends = {"vocal": vocal, "bass": bass}
        capture = prepare_native_inventory_capture(backends)
        states = {key: device.capture_state() for key, device in backends.items()}
        commit = None
        if store is not None:
            originals = tuple(NativeState(device.format, device.plugin_id, states[key]) for key, device in backends.items())
            archive = ByteSequence.capture(build_package(originals), LIMITS.max_archive_bytes)
            assert store.replace(PROJECT, None, archive, "seed").revision == "1"
            commit = SavedGlobalMix(store, PROJECT, backends,
                                    {key: fixture_binding(device.format) for key, device in backends.items()})
        session = ReferencePluginSession(
            PROJECT, backends, lambda _: True, lambda *_: True,
            capture_inventory_layout=capture, enable_global_mix_transactions=True, commit_global_mix=commit,
        )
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
        expected = [APPLY, APPLY, UNDO]
        if database:
            expected.append(APPLY)
        assert approvals == [(action, "global-mix") for action in expected], approvals
        attempts = 2 if database else 1
        assert [device.applications for device in backends.values()] == [[25] * attempts, [75] * attempts]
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


async def check_client(process, transport, store):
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
            assert response["isError"] == (reply.get("status") not in {None, "ok", "checked", "applied", "unchanged"})
        if method in validators:
            validators[method].validate(reply)
        return reply

    descriptor = await call("describe")
    entries = {entry["name"]: entry for entry in descriptor["methods"]}
    for method in (INVENTORY, CHAIN, CHAIN_PREVIEW, PREVIEW, APPLY, UNDO, RECEIPT):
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
    for track in initial["tracks"]:
        chain = (await call(CHAIN, trackId=track["trackId"], projectRevision=1))["chain"]
        assert chain["effects"] == [
            {key: plugin[key] for key in ("instanceId", "format", "pluginId", "bypass")}
            for plugin in track["plugins"] if plugin["kind"] == "effect"
        ]
        assert chain["supportedOperations"] == [] and chain["visibility"] == "authorized"
        order = [effect["instanceId"] for effect in chain["effects"]]
        if order:
            reorder = json.dumps({
                "revision": 1, "operation": "reorder-effect-chain", "target": "effect-chain",
                "input": {"projectId": initial["projectId"], "projectRevision": 1, "trackId": track["trackId"],
                          "before": order, "after": order},
            })
            assert await call(CHAIN_PREVIEW, proposal=reorder) == {
                "status": "unchanged", "projectRevision": 1, "trackId": track["trackId"], "before": order, "after": order,
            }
    assert await call(CHAIN, trackId="missing", projectRevision=1) == {"status": "denied"}
    original = store.read(PROJECT) if store is not None else None
    proposal = make_proposal(initial)
    assert (await call(PREVIEW, proposal=proposal))["status"] == "checked"
    assert await call(APPLY, proposal=proposal, requestId="apply", confirmed=True) == {"status": "invalid-request"}
    assert await call(APPLY, proposal=proposal, requestId="apply") == {"status": "confirmation-declined"}
    assert await call(RECEIPT, requestId="apply") == {"status": "not-found"}
    assert (await call(INVENTORY))["inventory"] == initial
    if original is not None:
        assert original.revision == store.read(PROJECT).revision == "1"

    applied = {"status": "applied", "revision": 2, "changed": 2}
    assert await call(APPLY, proposal=proposal, requestId="apply") == applied
    assert await call(CHAIN, trackId="vocal", projectRevision=1) == {"status": "stale"}
    assert await call(APPLY, proposal=proposal, requestId="apply") == applied
    assert await call(RECEIPT, requestId="apply") == applied
    assert await call(APPLY, proposal=proposal + " ", requestId="apply") == {"status": "request-id-conflict"}
    for key, value in (("vocal", 25), ("bass", 75)):
        catalog = (await call("read-catalog", instanceId=key))["catalog"]
        assert catalog["parameters"][0]["value"] == value
    if original is not None:
        saved = store.read(PROJECT)
        assert saved.revision == "2"
        assert all(new.data != old.data for new, old in zip(
            read_states(saved.bytes.copy_bytes()), read_states(original.bytes.copy_bytes()), strict=True,
        ))

    assert await call(UNDO, projectRevision=True, requestId="undo") == {"status": "invalid-request"}
    assert await call(UNDO, projectRevision=1, requestId="undo") == {"status": "stale"}
    undone = {"status": "applied", "revision": 3, "changed": 2}
    assert await call(UNDO, projectRevision=2, requestId="undo") == undone
    assert await call(UNDO, projectRevision=2, requestId="undo") == undone
    assert await call(RECEIPT, requestId="undo") == undone
    assert await call(UNDO, projectRevision=3, requestId="undo") == {"status": "request-id-conflict"}
    current = (await call(INVENTORY))["inventory"]
    assert current["projectRevision"] == 3
    if original is not None:
        undone_archive = store.read(PROJECT)
        assert undone_archive.revision == "3" and undone_archive.bytes.copy_bytes() == original.bytes.copy_bytes()
        assert store.replace(PROJECT, undone_archive.revision, saved.bytes, "other-host").revision == "4"
        assert await call(APPLY, proposal=make_proposal(current), requestId="competing") == {
            "status": "rolled-back", "cause": "save-stale",
        }
        assert await call(RECEIPT, requestId="competing") == {"status": "not-found"}
        assert (await call(INVENTORY))["inventory"] == current
        winner = store.read(PROJECT)
        assert winner.revision == "4" and winner.bytes.copy_bytes() == saved.bytes.copy_bytes()


async def check(paths, *, saved=False):
    with TemporaryDirectory() as directory:
        for transport in ("pipe", "mcp"):
            database = str(Path(directory) / f"{transport}.sqlite") if saved else ""
            await check_transport(paths, transport, database)


async def check_transport(paths, transport, database):
    storage = closing(_store(database)) if database else nullcontext()
    with storage as store:
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(Path(__file__).resolve()), "--serve", transport, database, *paths,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE, limit=MAX_FRAME_BYTES,
        )
        try:
            await check_client(process, transport, store)
        finally:
            process.stdin.close()
            exit_code = await asyncio.wait_for(process.wait(), timeout=10)
        assert exit_code == 0
        if database:
            print(f"{transport}: persisted native Apply and Undo and preserved the competing writer's OSTFP")
        else:
            print(f"{transport}: confirmed one batch edit and one Undo across native VST3 and CLAP; exact state restored")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"]:
        serve_fixture(sys.argv[2], sys.argv[4:], sys.argv[3])
    elif len(sys.argv) == 6 and sys.argv[1] == "--saved":
        asyncio.run(check(sys.argv[2:], saved=True))
    elif len(sys.argv) == 5:
        asyncio.run(check(sys.argv[1:]))
    else:
        raise SystemExit("Usage: check_global_mix_batch_transport.py [--saved] VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
