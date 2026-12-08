"""Exercise the optional MCP adapter with a separate JSON-RPC stdio client."""

import asyncio
import json
from pathlib import Path
import sys

from jsonschema import Draft202012Validator

from check_native_parameter import make_typed_request, open_native
from check_parameter_pipe import check_descriptor, prepare_native_inventory_capture
from immediate_parameter_replay import check_catalog_binding
from ostf_sdk import parse_draft_global_mix_inventory
from parameter_mcp import serve_parameter_mcp
from parameter_pipe import EFFECT_CHAIN_METHOD, EFFECT_CHAIN_PREVIEW_METHOD, GLOBAL_BATCH_PREVIEW_METHOD, GLOBAL_INVENTORY_METHOD
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession

MODES = ("editor", "restricted", "mixed-grants", "manual-during-approval", "revoke-during-approval")
INVENTORY_MODES = {"restricted", "mixed-grants"}
INVENTORY_CALL = GLOBAL_INVENTORY_METHOD.replace("-", "_")


async def serve_fixture(mode, paths):
    with open_native(paths[:2], clap=False) as vst, open_native(paths[2:], clap=True) as clap:
        backends = {"vocal": vst, "bass": clap}
        session = ReferencePluginSession(
            "mix", backends, lambda _: True, lambda *_: True,
            capture_inventory_layout=prepare_native_inventory_capture(backends) if mode in INVENTORY_MODES else None,
        )
        original = {key: backend.capture_state() for key, backend in backends.items()}
        start = {key: session.catalog(key)["parameters"][0]["value"] for key in backends}
        prompts = []
        revoked = set()
        before_denied_undo = None

        def confirm(action, instance, _details):
            nonlocal before_denied_undo
            prompts.append((action, instance))
            if mode == "revoke-during-approval":
                if action == "undo":
                    before_denied_undo = backends[instance].capture_state()
                if instance == "vocal" or action == "undo":
                    revoked.add(instance)
                return True
            if mode == "manual-during-approval":
                assert action == "apply"
                backend = backends[instance]
                catalog = session.catalog(instance)
                parameter, = catalog["parameters"]
                result = backend.compare_and_set(catalog["catalogRevision"], parameter["id"], start[instance], 12.5)
                assert result == {"status": "applied", "value": 12.5}, result
                return True
            return action == "undo" or prompts.count((action, instance)) == 2

        def writable(key):
            return key not in revoked and mode != "restricted" and (mode != "mixed-grants" or key == "vocal")

        def visible_inventory_track(track):
            return mode != "restricted" or track not in {"bass", "room"}

        def visible_inventory_endpoint(endpoint):
            return mode != "restricted" or endpoint == "monitor"

        client = ReferenceParameterClient(
            session, lambda key: mode != "restricted" or key == "vocal",
            lambda key, access, _: access == "read" or writable(key), confirm,
            allows_inventory_track=visible_inventory_track if mode in INVENTORY_MODES else None,
            allows_inventory_endpoint=visible_inventory_endpoint if mode in INVENTORY_MODES else None,
        )
        await serve_parameter_mcp(client)
        expected = [(action, key) for key in backends if writable(key) for action in ("apply", "apply", "undo")]
        if mode == "manual-during-approval":
            assert prompts == [("apply", key) for key in backends]
            assert all(backend.applications == [12.5] for backend in backends.values())
            assert client.list_instances() == []
            return
        if mode == "revoke-during-approval":
            assert prompts == [("apply", "vocal"), ("apply", "bass"), ("undo", "bass")]
            assert revoked == set(backends) and client.list_instances() == []
            assert vst.applications == [] and vst.capture_state() == original["vocal"]
            assert clap.applications == [25] and clap.capture_state() == before_denied_undo
            return
        assert prompts == expected
        for key, backend in backends.items():
            assert backend.applications == ([25, start[key]] if writable(key) else [])
            assert backend.capture_state() == original[key]
        assert client.list_instances() == [] and client.read_change_receipt("vocal", "gain") == {"status": "denied"}


async def send(process, method, params, request_id=None):
    message = {"jsonrpc": "2.0", "method": method, "params": params}
    if request_id is not None:
        message["id"] = request_id
    process.stdin.write(json.dumps(message).encode("utf-8") + b"\n")
    await process.stdin.drain()


async def receive(process):
    raw = await asyncio.wait_for(process.stdout.readline(), timeout=10)
    assert raw, "MCP process closed before responding"
    reply = json.loads(raw)
    assert reply["jsonrpc"] == "2.0", reply
    return reply


async def exchange(process, method, params, request_id=None):
    await send(process, method, params, request_id)
    if request_id is None:
        return None
    reply = await receive(process)
    assert reply["id"] == request_id, reply
    return reply["result"]


async def check_client(process, mode):
    reply = await exchange(process, "initialize", {
        "protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "ostf-reference", "version": "1"},
    }, 1)
    assert reply["protocolVersion"] == "2025-11-25" and "tools" in reply["capabilities"]
    await exchange(process, "notifications/initialized", {})
    listed = await exchange(process, "tools/list", {}, 2)
    tools = {tool["name"]: tool for tool in listed["tools"]}
    expected_tools = {"ostf_describe", "ostf_list_instances", "ostf_read_catalog", "ostf_preview_change",
                      "ostf_apply_change", "ostf_read_change_receipt", "ostf_undo_change"}
    if mode in INVENTORY_MODES:
        expected_tools.add("ostf_" + INVENTORY_CALL)
        expected_tools.add("ostf_" + GLOBAL_BATCH_PREVIEW_METHOD.replace("-", "_"))
        expected_tools.add("ostf_" + EFFECT_CHAIN_METHOD.replace("-", "_"))
        expected_tools.add("ostf_" + EFFECT_CHAIN_PREVIEW_METHOD.replace("-", "_"))
    assert set(tools) == expected_tools
    apply = tools["ostf_apply_change"]
    assert not apply["annotations"]["readOnlyHint"]
    assert apply["inputSchema"]["required"] == ["instanceId", "proposal", "requestId"]
    assert apply["inputSchema"]["additionalProperties"] is False
    reply_schemas = {}
    for name in ("list_instances", "read_catalog", "preview_change", "apply_change", "read_change_receipt", "undo_change"):
        schema = tools["ostf_" + name]["outputSchema"]
        Draft202012Validator.check_schema(schema)
        reply_schemas[name] = Draft202012Validator(schema)
    assert reply_schemas["list_instances"].is_valid({"instances": []})
    assert not reply_schemas["list_instances"].is_valid({"instances": [{"instanceId": "vocal"}]})
    assert reply_schemas["apply_change"].is_valid({"status": "applied", "revision": 2, "value": 25, "sync": "pending"})
    assert not reply_schemas["apply_change"].is_valid({"status": "applied", "value": 25})
    assert not reply_schemas["preview_change"].is_valid({"status": "applied", "revision": 2, "value": 25})
    request_id = 2

    async def call(name, *, error=False, **arguments):
        nonlocal request_id
        request_id += 1
        result = await exchange(process, "tools/call", {"name": "ostf_" + name, "arguments": arguments}, request_id)
        assert result["isError"] is error, result
        assert json.loads(result["content"][0]["text"]) == result["structuredContent"]
        if name in reply_schemas:
            reply_schemas[name].validate(result["structuredContent"])
        return result["structuredContent"]

    descriptor = await call("describe")
    check_descriptor(descriptor)
    pipe_methods = {entry["name"]: entry for entry in descriptor["methods"]}
    if mode in INVENTORY_MODES:
        inventory_tool = tools["ostf_" + INVENTORY_CALL]
        preview_call = GLOBAL_BATCH_PREVIEW_METHOD.replace("-", "_")
        preview_tool = tools["ostf_" + preview_call]
        assert inventory_tool["annotations"]["readOnlyHint"] and not inventory_tool["annotations"]["destructiveHint"]
        assert inventory_tool["inputSchema"]["properties"] == {} and not inventory_tool["inputSchema"]["additionalProperties"]
        schema = inventory_tool["outputSchema"]
        assert schema == pipe_methods[GLOBAL_INVENTORY_METHOD]["outputSchema"]
        Draft202012Validator.check_schema(schema)
        reply_schemas[INVENTORY_CALL] = Draft202012Validator(schema)
        assert preview_tool["annotations"]["readOnlyHint"]
        assert preview_tool["outputSchema"] == pipe_methods[GLOBAL_BATCH_PREVIEW_METHOD]["outputSchema"]
        Draft202012Validator.check_schema(preview_tool["outputSchema"])
        reply_schemas[preview_call] = Draft202012Validator(preview_tool["outputSchema"])
        assert await call(INVENTORY_CALL, error=True, instanceId="vocal") == {"status": "invalid-request"}
    else:
        assert GLOBAL_INVENTORY_METHOD not in pipe_methods
        assert await call(INVENTORY_CALL, error=True) == {"status": "unknown-tool"}
    instances = (await call("list_instances"))["instances"]
    assert [row["instanceId"] for row in instances] == (["vocal"] if mode == "restricted" else ["vocal", "bass"])
    opening_catalogs = {}
    for instance in instances:
        key = instance["instanceId"]
        catalog = (await call("read_catalog", instanceId=key))["catalog"]
        check_catalog_binding(instance, catalog)
        opening_catalogs[key] = catalog
    assert len({(catalog["projectId"], catalog["projectRevision"]) for catalog in opening_catalogs.values()}) == 1
    if mode in INVENTORY_MODES:
        await check_inventory(call, opening_catalogs, restricted=mode == "restricted")
    if mode == "revoke-during-approval":
        await check_revoked_writes(call)
        return
    if mode == "mixed-grants":
        bass = opening_catalogs["bass"]
        batch = {"revision": 1, "operation": "set-global-mix-parameters", "target": "global-mix",
                 "input": {"projectId": bass["projectId"], "projectRevision": bass["projectRevision"],
                           "reason": "Audition two gain changes", "changes": [
                               {"trackId": key, "instanceId": key, **catalog["plugin"],
                                "catalogRevision": catalog["catalogRevision"], "parameterId": catalog["parameters"][0]["id"],
                                "before": catalog["parameters"][0]["value"], "after": 25, "unit": "percent"}
                               for key, catalog in opening_catalogs.items()
                           ]}}
        preview = await call(preview_call, error=True, proposal=json.dumps(batch))
        assert preview["status"] == "rejected"
        assert [row["status"] for row in preview["targets"]] == ["checked", "denied"]
        assert "before" not in preview["targets"][1]
        await check_inventory(call, opening_catalogs)
        access = bass["parameters"][0]["access"]
        assert access["read"] and not access["write"], access
        proposal = make_typed_request(bass, 25).decode()
        route = {"instanceId": "bass", "requestId": "gain"}
        assert (await call("preview_change", error=True, instanceId="bass", proposal=proposal)) == {"status": "denied"}
        assert (await call("apply_change", error=True, **route, proposal=proposal)) == {"status": "denied"}
        assert (await call("read_change_receipt", error=True, **route)) == {"status": "not-found"}
        assert (await call("read_catalog", instanceId="bass")) == {"catalog": bass}
        instances = [row for row in instances if row["instanceId"] == "vocal"]
    for instance in instances:
        key = instance["instanceId"]
        catalog = (await call("read_catalog", instanceId=key))["catalog"]
        check_catalog_binding(instance, catalog)
        proposal = make_typed_request(catalog, 25).decode()
        route = {"instanceId": key, "requestId": "gain"}
        request = {**route, "proposal": proposal}
        if mode == "restricted":
            assert (await call("read_catalog", instanceId="bass"))["catalog"] is None
            assert (await call("apply_change", error=True, **request)) == {"status": "denied"}
            continue
        if mode == "manual-during-approval":
            peer = next(row["instanceId"] for row in instances if row["instanceId"] != key)
            peer_before = await call("read_catalog", instanceId=peer)
            assert (await call("preview_change", instanceId=key, proposal=proposal)) == {"status": "checked"}
            assert (await call("apply_change", error=True, **request)) == {"status": "stale"}
            assert (await call("read_change_receipt", error=True, **route)) == {"status": "not-found"}
            assert (await call("undo_change", error=True, instanceId=key, requestId="undo-stale",
                               projectRevision=catalog["projectRevision"])) == {"status": "no-undo"}
            expected_catalog = {**catalog, "parameters": [{**catalog["parameters"][0], "value": 12.5}]}
            assert (await call("read_catalog", instanceId=key)) == {"catalog": expected_catalog}
            assert (await call("read_catalog", instanceId=peer)) == peer_before
            continue
        assert (await call("apply_change", error=True, **request, method="undo-change")) == {"status": "invalid-request"}
        assert (await call("apply_change", error=True, **request, confirmed=True)) == {"status": "invalid-request"}
        assert (await call("preview_change", instanceId=key, proposal=proposal)) == {"status": "checked"}
        assert (await call("apply_change", error=True, **request)) == {"status": "confirmation-declined"}
        receipt = {"status": "applied", "revision": catalog["projectRevision"] + 1, "value": 25}
        assert (await call("apply_change", **request)) == receipt
        assert (await call("read_change_receipt", **route)) == receipt
        if mode == "mixed-grants":
            peer = (await call("read_catalog", instanceId="bass"))["catalog"]
            assert peer == {**bass, "projectRevision": receipt["revision"]}
            edited = (await call("read_catalog", instanceId=key))["catalog"]
            assert edited["parameters"][0]["value"] == receipt["value"]
            await check_inventory(call, {"bass": peer, key: edited})
        assert (await call("apply_change", **request)) == receipt
        assert (await call("apply_change", error=True, **route, proposal=make_typed_request(catalog, 50).decode())) == {
            "status": "request-id-conflict",
        }
        assert (await call("undo_change", error=True, instanceId=key, requestId="undo")) == {"status": "invalid-request"}
        assert (await call("undo_change", error=True, instanceId=key, projectRevision=receipt["revision"])) == {
            "status": "invalid-request",
        }
        undo_route = {"instanceId": key, "requestId": "undo"}
        undo = {**undo_route, "projectRevision": receipt["revision"]}
        undone = {"status": "applied", "revision": receipt["revision"] + 1, "value": catalog["parameters"][0]["value"]}
        assert (await call("undo_change", **undo)) == undone
        assert (await call("read_change_receipt", **undo_route)) == undone
        assert (await call("undo_change", **undo)) == undone
        assert (await call("read_catalog", instanceId=key))["catalog"]["projectRevision"] == undone["revision"]
        assert (await call("read_change_receipt", **route)) == receipt
    if mode == "mixed-grants":
        restored_peer = (await call("read_catalog", instanceId="bass"))["catalog"]
        assert restored_peer == {**bass, "projectRevision": undone["revision"]}
        await check_inventory(call, {key: {**catalog, "projectRevision": undone["revision"]},
                                     "bass": restored_peer})


async def check_inventory(call, catalogs, *, restricted=False):
    result = await call(INVENTORY_CALL)
    assert result["status"] == "ok"
    inventory = parse_draft_global_mix_inventory(json.dumps(result["inventory"], separators=(",", ":")).encode())
    assert {(row["projectId"], row["projectRevision"]) for row in catalogs.values()} == {
        (inventory["projectId"], inventory["projectRevision"]),
    }
    tracks = {track["trackId"]: track for track in inventory["tracks"]}
    assert tracks.keys() == ({"vocal", "sum", "main"} if restricted else {"vocal", "bass", "room", "sum", "main"})
    assert tracks["vocal"]["trackRole"] == {"id": "vocal", "source": "user"}
    assert tracks["vocal"]["ports"] == [{"portId": "main-out", "direction": "output", "media": "audio", "channelCount": 1}]
    devices = {plugin["instanceId"]: plugin for track in tracks.values() for plugin in track["plugins"]}
    assert {key: device["catalog"] for key, device in devices.items()} == catalogs
    assert devices["vocal"]["metadata"] == {"source": "host", "manufacturer": "Fixture Audio", "productName": "Basic Device"}
    assert all(device["stateCapabilities"] == {"capture": True, "restore": True} for device in devices.values())
    edges = {row["connectionId"]: row for row in inventory["routingGraph"]["connections"]}
    assert edges.keys() == ({"vocal-sum", "sum-main", "main-monitor"} if restricted else
                            {"vocal-sum", "bass-sum", "vocal-room", "room-sum", "sum-main",
                             "microphone-vocal", "main-monitor"})
    endpoints = {row["endpointId"]: row for row in inventory["routingGraph"]["externalEndpoints"]}
    assert endpoints.keys() == ({"monitor"} if restricted else {"microphone", "monitor"})
    assert edges["main-monitor"]["destinationExternalEndpointId"] == "monitor"
    assert edges["vocal-sum"]["sourcePortId"] == "main-out"
    if not restricted:
        assert edges["vocal-room"]["destinationPortId"] == "send-in"
        assert tracks["bass"]["trackRole"] == {"id": "bass", "source": "score"}
        assert devices["bass"]["metadata"]["version"] == "0.1.0-dev"
        assert not devices["bass"]["catalog"]["parameters"][0]["access"]["write"]


async def check_revoked_writes(call):
    async def catalog(key):
        return (await call("read_catalog", instanceId=key))["catalog"]

    def read_only(source):
        parameter, = source["parameters"]
        assert parameter["access"]["read"] and parameter["access"]["write"]
        return {**source, "parameters": [{**parameter, "access": {**parameter["access"], "write": False}}]}

    vocal, bass = await catalog("vocal"), await catalog("bass")
    vocal_request = {"instanceId": "vocal", "requestId": "vocal-apply"}
    vocal_proposal = make_typed_request(vocal, 25).decode()
    assert await call("preview_change", instanceId="vocal", proposal=vocal_proposal) == {"status": "checked"}
    for _ in range(2):
        assert await call("apply_change", error=True, **vocal_request, proposal=vocal_proposal) == {"status": "denied"}
    assert await call("read_change_receipt", error=True, **vocal_request) == {"status": "not-found"}
    assert await call("undo_change", error=True, instanceId="vocal", requestId="vocal-undo",
                      projectRevision=vocal["projectRevision"]) == {"status": "no-undo"}
    assert await catalog("vocal") == read_only(vocal)
    assert await catalog("bass") == bass

    bass_request = {"instanceId": "bass", "requestId": "bass-apply"}
    applied = await call("apply_change", **bass_request, proposal=make_typed_request(bass, 25).decode())
    revision = bass["projectRevision"] + 1
    assert applied == {"status": "applied", "value": 25, "revision": revision}
    assert await call("read_change_receipt", **bass_request) == applied
    bass_edited = await catalog("bass")
    undo_request = {"instanceId": "bass", "requestId": "bass-undo"}
    for _ in range(2):
        assert await call("undo_change", error=True, **undo_request, projectRevision=revision) == {"status": "denied"}
    assert await call("read_change_receipt", error=True, **undo_request) == {"status": "not-found"}
    assert await call("read_change_receipt", error=True, **bass_request) == {"status": "denied"}
    assert bass_edited["parameters"][0]["value"] == 25 and bass_edited["projectRevision"] == revision
    assert await catalog("bass") == read_only(bass_edited)
    assert await catalog("vocal") == {**read_only(vocal), "projectRevision": revision}


async def check(paths):
    for mode in MODES:
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(Path(__file__).resolve()), "--server", mode, *paths,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        )
        try:
            await check_client(process, mode)
            process.stdin.close()
            assert await asyncio.wait_for(process.wait(), timeout=10) == 0
        finally:
            if process.returncode is None:
                process.kill()
                await process.wait()
    print("MCP stdio verified VST3 and CLAP discovery, host confirmation, receipts, Undo and read-only grants.")
    print("MCP mixed grants: VST3 edit and Undo passed with CLAP visible and read-only on the same connection.")
    print("MCP inventory shares the pipe schema and live catalogs, hiding tracks and routes outside the grant.")
    print("MCP returned structured stale errors and preserved both native changes made during approval.")
    print("MCP refused Apply and Undo when write access was revoked during approval; read access remained.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 6 and args[0] == "--server" and args[1] in MODES:
        asyncio.run(serve_fixture(args[1], args[2:]))
    elif len(args) == 4:
        asyncio.run(check(args))
    else:
        raise SystemExit("usage: check_parameter_mcp.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
