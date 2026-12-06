"""Exercise the optional MCP adapter with a separate JSON-RPC stdio client."""

import asyncio
import json
from pathlib import Path
import sys

from check_native_parameter import make_typed_request, open_native
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


async def serve_fixture(mode, paths):
    with open_native(paths[:2], clap=False) as vst, open_native(paths[2:], clap=True) as clap:
        backends = {"vocal": vst, "bass": clap}
        session = ReferencePluginSession("mix", backends, lambda _: True, lambda *_: True)
        original = {key: backend.capture_state() for key, backend in backends.items()}
        start = {key: session.catalog(key)["parameters"][0]["value"] for key in backends}
        prompts = []

        def confirm(action, instance, _details):
            prompts.append((action, instance))
            if mode == "manual-during-approval":
                assert action == "apply"
                backend = backends[instance]
                catalog = session.catalog(instance)
                parameter, = catalog["parameters"]
                result = backend.compare_and_set(catalog["catalogRevision"], parameter["id"], start[instance], 12.5)
                assert result == {"status": "applied", "value": 12.5}, result
                return True
            return action == "undo" or prompts.count((action, instance)) == 2

        client = ReferenceParameterClient(session, lambda key: mode != "restricted" or key == "vocal",
                                          lambda _key, access, _: mode != "restricted" or access == "read", confirm)
        await serve_parameter_mcp(client)
        expected = [(action, key) for key in backends for action in ("apply", "apply", "undo")]
        if mode == "manual-during-approval":
            assert prompts == [("apply", key) for key in backends]
            assert all(backend.applications == [12.5] for backend in backends.values())
            assert client.list_instances() == []
            return
        assert prompts == (expected if mode == "editor" else [])
        for key, backend in backends.items():
            assert backend.applications == ([25, start[key]] if mode == "editor" else [])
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
    assert set(tools) == {"ostf_describe", "ostf_list_instances", "ostf_read_catalog", "ostf_preview_change",
                          "ostf_apply_change", "ostf_read_change_receipt", "ostf_undo_change"}
    apply = tools["ostf_apply_change"]
    assert not apply["annotations"]["readOnlyHint"]
    assert apply["inputSchema"]["required"] == ["instanceId", "proposal", "requestId"]
    assert apply["inputSchema"]["additionalProperties"] is False
    request_id = 2

    async def call(name, *, error=False, **arguments):
        nonlocal request_id
        request_id += 1
        result = await exchange(process, "tools/call", {"name": "ostf_" + name, "arguments": arguments}, request_id)
        assert result["isError"] is error, result
        assert json.loads(result["content"][0]["text"]) == result["structuredContent"]
        return result["structuredContent"]

    assert (await call("describe"))["revision"] == 1
    instances = (await call("list_instances"))["instances"]
    assert [row["instanceId"] for row in instances] == (["vocal"] if mode == "restricted" else ["vocal", "bass"])
    for instance in instances:
        key = instance["instanceId"]
        catalog = (await call("read_catalog", instanceId=key))["catalog"]
        assert catalog["plugin"] == instance["plugin"]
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


async def check(paths):
    for mode in ("editor", "restricted", "manual-during-approval"):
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
    print("MCP returned structured stale errors and preserved both native changes made during approval.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 6 and args[0] == "--server" and args[1] in {"editor", "restricted", "manual-during-approval"}:
        asyncio.run(serve_fixture(args[1], args[2:]))
    elif len(args) == 4:
        asyncio.run(check(args))
    else:
        raise SystemExit("usage: check_parameter_mcp.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
