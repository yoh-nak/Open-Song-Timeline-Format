"""Replay host-thread MCP edits at the SQLite OSTFP commit boundary."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing
from io import BytesIO
import json
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from zipfile import ZipFile

from check_native_parameter import check_reopen, make_typed_request, open_native
from check_parameter_mcp import exchange, receive, send
from native_plugin_state_package import LIMITS, SOURCE_WAV, NativeState, build_package, read_states
from native_state_checkpoint import PROJECT, _store
from ostf_sdk import ByteSequence
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


async def serve_fixture(directory, journal, paths):
    with ThreadPoolExecutor(max_workers=1) as owner:
        stack = ExitStack()
        cancelled = None

        def run_on_host(operation, is_cancelled):
            def run():
                nonlocal cancelled
                cancelled = is_cancelled
                try:
                    return operation()
                finally:
                    cancelled = None
            return owner.submit(run).result()

        def pause_for_cancel(phase):
            (directory / phase).touch()
            deadline = monotonic() + 10
            while not cancelled():
                assert monotonic() < deadline, f"No cancellation at {phase}"
                sleep(0.01)

        def setup():
            database = directory / "session.sqlite"
            with closing(sqlite3.connect(database)) as connection:
                assert connection.execute(f"PRAGMA journal_mode={journal}").fetchone() == (journal,)
            store = stack.enter_context(closing(_store(database)))
            vst = stack.enter_context(open_native(paths[:2], clap=False))
            clap = stack.enter_context(open_native(paths[2:], clap=True))
            backends = {"vocal": vst, "bass": clap}
            seed_path = directory.parent / "seed.ostfp"
            if not seed_path.exists():
                states = tuple(NativeState(native.format, native.plugin_id, native.capture_state())
                               for native in backends.values())
                seed_path.write_bytes(build_package(states))
            original = seed_path.read_bytes()
            assert store.replace(PROJECT, None, ByteSequence.capture(original, LIMITS.max_archive_bytes), "seed").revision == "1"

            def capture_views(_data, gains):
                revision = store.read(PROJECT).revision
                if revision == "1" and gains["vocal"] == 25 and not (directory / "before-save").exists():
                    pause_for_cancel("before-save")
                if revision == "3" and gains["bass"] == 100 and not (directory / "before-undo").exists():
                    pause_for_cancel("before-undo")
                return {"gain": ByteSequence.capture(json.dumps(gains).encode(), 4096)}

            replace = store.replace

            def observe_save(key, expected, value, operation):
                result = replace(key, expected, value, operation)
                if key == PROJECT and expected == "2":
                    assert result.state == "saved" and result.revision == "3"
                    pause_for_cancel("after-save")
                return result

            store.replace = observe_save
            session, _sync = open_saved_plugin_session("mix", backends, store, capture_views,
                                                       lambda _: True, lambda *_: True)
            client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)

            def verify():
                assert store.read(PROJECT).revision == "4"
                assert vst.applications == [25, 25] and clap.applications == [25, 100, 100]
                assert client.list_instances() == []

            return client, verify

        try:
            client, verify = owner.submit(setup).result()
            await serve_parameter_mcp(client, run_on_host=run_on_host)
            owner.submit(verify).result()
        finally:
            owner.submit(stack.close).result()


def saved_archive(directory, revision):
    with closing(_store(directory / "session.sqlite")) as store:
        checkpoint = store.read(PROJECT)
        assert checkpoint.revision == str(revision)
        return checkpoint.bytes.copy_bytes()


def preserved_members(source):
    with ZipFile(BytesIO(source)) as archive:
        manifest = json.loads(archive.read("manifest.json"))
        return archive.read(manifest["score"]["path"]), archive.read(SOURCE_WAV)


async def check_client(process, directory, paths):
    await exchange(process, "initialize", {
        "protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "ostf-saved", "version": "1"},
    }, 1)
    await send(process, "notifications/initialized", {})
    request = 1

    def call_args(name, arguments):
        return {"name": "ostf_" + name, "arguments": arguments}

    async def call(name, **arguments):
        nonlocal request
        request += 1
        result = await exchange(process, "tools/call", call_args(name, arguments), request)
        return result["structuredContent"]

    async def interrupt(phase, name, **arguments):
        nonlocal request
        request += 1
        await send(process, "tools/call", call_args(name, arguments), request)
        deadline = monotonic() + 8
        while not (directory / phase).exists():
            assert monotonic() < deadline, f"Host did not reach {phase}"
            await asyncio.sleep(0.01)
        await send(process, "notifications/cancelled", {"requestId": request})
        cancelled = await receive(process)
        assert cancelled["id"] == request and "error" in cancelled, cancelled

    vocal_catalog = (await call("read_catalog", instanceId="vocal"))["catalog"]
    original = saved_archive(directory, 1)
    vocal = {"instanceId": "vocal", "requestId": "vocal-gain"}
    await interrupt("before-save", "apply_change", **vocal, proposal=make_typed_request(vocal_catalog, 25).decode())
    assert await call("read_change_receipt", **vocal) == {"status": "not-found"}
    assert (await call("read_catalog", instanceId="vocal"))["catalog"] == vocal_catalog
    assert saved_archive(directory, 1) == original

    assert await call("apply_change", **vocal, proposal=make_typed_request(vocal_catalog, 25).decode()) == {
        "status": "applied", "revision": 2, "value": 25,
    }
    vocal_saved = saved_archive(directory, 2)
    bass_catalog = (await call("read_catalog", instanceId="bass"))["catalog"]
    bass = {"instanceId": "bass", "requestId": "bass-gain"}
    proposal = make_typed_request(bass_catalog, 25).decode()
    await interrupt("after-save", "apply_change", **bass, proposal=proposal)
    receipt = {"status": "applied", "revision": 3, "value": 25}
    assert await call("read_change_receipt", **bass) == receipt
    assert await call("apply_change", **bass, proposal=proposal) == receipt
    saved = saved_archive(directory, 3)
    assert preserved_members(saved) == preserved_members(vocal_saved) == preserved_members(original)
    vst, clap = read_states(saved)
    check_reopen(paths[:2], vst, 25, clap.data)
    check_reopen(paths[2:], clap, 25, vst.data, clap=True)

    await interrupt("before-undo", "undo_change", instanceId="bass")
    assert await call("read_change_receipt", **bass) == receipt
    assert (await call("read_catalog", instanceId="bass"))["catalog"]["parameters"][0]["value"] == 25
    assert saved_archive(directory, 3) == saved
    assert await call("undo_change", instanceId="bass") == {"status": "applied", "revision": 4, "value": 100}
    assert await call("read_change_receipt", **bass) == receipt and saved_archive(directory, 4) == vocal_saved
    return original, vocal_saved, saved


async def check(paths):
    rollback_archives = None
    with TemporaryDirectory(prefix="ostf-saved-mcp-") as workspace:
        for journal in ("delete", "wal"):
            directory = Path(workspace) / journal
            directory.mkdir()
            process = await asyncio.create_subprocess_exec(
                sys.executable, str(Path(__file__).resolve()), "--server", str(directory), journal, *paths,
                stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            )
            try:
                archives = await check_client(process, directory, paths)
                process.stdin.close()
                assert await asyncio.wait_for(process.wait(), timeout=10) == 0
            finally:
                if process.returncode is None:
                    process.kill()
                    await process.wait()
            if rollback_archives is None:
                rollback_archives = archives
            else:
                assert archives == rollback_archives, "journal modes produced different OSTFP bytes"
            print(f"{journal}: cancelled staging rolled back, committed Apply recovered, and Undo restored exact OSTFP bytes.")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 7 and args[0] == "--server" and args[2] in {"delete", "wal"}:
        asyncio.run(serve_fixture(Path(args[1]), args[2], args[3:]))
    elif len(args) == 4:
        asyncio.run(check(args))
    else:
        raise SystemExit("usage: check_parameter_mcp_saved.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
