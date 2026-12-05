"""Cancel local MCP replies after real AUv3 SQLite commits and recover the receipts."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from unittest.mock import patch

from check_au_parameter_tree import BINDINGS, LEAD, SOURCE_PCM, running_instances
from check_native_parameter import make_typed_request
from check_parameter_mcp import exchange, receive, send
from check_saved_au_parameter_tree import read_checkpoint
from native_plugin_state_package import LIMITS, NativeState, build_package, read_bound_states
from native_state_checkpoint import PROJECT, _store
from ostf_sdk import ByteSequence
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


async def serve(probe, directory):
    with running_instances(probe) as natives, closing(_store(directory / "project.sqlite")) as store:
        states = tuple(NativeState(native.format, native.plugin_id, native.capture_state())
                       for native in natives.values())
        source = build_package(states, bindings=tuple(BINDINGS.values()))
        original = ByteSequence.capture(source, LIMITS.max_archive_bytes)
        assert store.replace(PROJECT, None, original, "seed").revision == "1"

        def capture_views(_data, gains):
            actual = {key: native.render() for key, native in natives.items()}
            expected = {key: [sample * (gains[key] / 100) for sample in SOURCE_PCM] for key in natives}
            assert actual == expected
            return {"audio": ByteSequence.capture(json.dumps(actual).encode(), 4096)}

        session, sync = open_saved_plugin_session("auv3-mcp", natives, store, capture_views,
                                                 lambda _: True, lambda *_: True, bindings=BINDINGS)
        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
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
                    assert result.state == "saved" and result.revision in {"2", "3"}
                    (directory / f"saved-{result.revision}").touch()
                    deadline = monotonic() + 12
                    while not cancellation():
                        assert monotonic() < deadline, "MCP client did not cancel"
                        sleep(0.01)
                return result

            with patch.object(store, "replace", pause_after_commit):
                await serve_parameter_mcp(client, run_on_host=run_on_host)
        assert sync.project_revision == 3
        assert all(native.capture_state() == state.data for native, state in zip(natives.values(), states, strict=True))
        capture_views(source, {"mix": 75, "copy": 75})


async def exercise(process, directory):
    reply = await exchange(process, "initialize", {
        "protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "ostf-auv3-test", "version": "1"},
    }, 1)
    assert reply["protocolVersion"] == "2025-11-25"
    await send(process, "notifications/initialized", {})
    request = 1
    database = directory / "project.sqlite"

    async def call(name, revision=None, **arguments):
        nonlocal request
        request += 1
        frame = {"name": f"ostf_{name}", "arguments": arguments}
        if revision is None:
            result = await exchange(process, "tools/call", frame, request)
            return result["structuredContent"]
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

    catalog = (await call("read_catalog", instanceId="mix"))["catalog"]
    lead, = [row for row in catalog["parameters"] if row["id"] == LEAD]
    proposal = make_typed_request({**catalog, "parameters": [lead]}, 25).decode()
    original = read_checkpoint(database, 1)
    apply = {"instanceId": "mix", "requestId": "apply-au", "proposal": proposal}
    committed = await call("apply_change", 2, **apply)
    states = read_bound_states(original, BINDINGS)
    changed = read_bound_states(committed, BINDINGS)
    assert changed["mix"] != states["mix"] and changed["copy"] == states["copy"]
    applied = {"status": "applied", "revision": 2, "value": 25}
    assert await call("read_change_receipt", instanceId="mix", requestId="apply-au") == applied
    assert await call("apply_change", **apply) == applied
    assert read_checkpoint(database, 2) == committed
    undo = {"instanceId": "mix", "requestId": "undo-au", "projectRevision": 2}
    assert await call("undo_change", 3, **undo) == original
    undone = {"status": "applied", "revision": 3, "value": 75}
    assert await call("read_change_receipt", instanceId="mix", requestId="undo-au") == undone
    assert await call("undo_change", **undo) == undone
    assert read_checkpoint(database, 3) == original


async def check(probe):
    with TemporaryDirectory(prefix="ostf-auv3-mcp-") as root:
        process = await asyncio.create_subprocess_exec(sys.executable, str(Path(__file__).resolve()),
                                                       "--server", str(probe), root,
                                                       stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE)
        try:
            await exercise(process, Path(root))
            process.stdin.close()
            assert await asyncio.wait_for(process.wait(), timeout=10) == 0
        finally:
            if process.returncode is None:
                process.kill()
                await process.wait()
    print("AUv3 MCP stdio: recovered committed Apply and Undo after cancelling both responses; exact OSTFP and PCM verified.")


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "--server":
        asyncio.run(serve(Path(sys.argv[2]), Path(sys.argv[3])))
    elif len(sys.argv) == 2:
        asyncio.run(check(Path(sys.argv[1]).resolve(strict=True)))
    else:
        raise SystemExit("usage: check_saved_au_mcp.py AU_PARAMETER_TREE_PROBE")
