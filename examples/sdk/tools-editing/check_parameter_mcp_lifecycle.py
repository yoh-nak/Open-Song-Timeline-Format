"""Replay MCP cancellation and overlapping calls against live Windows fixtures."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from threading import get_ident
from time import monotonic, sleep

from anyio import from_thread

from check_native_parameter import make_typed_request, open_native
from check_parameter_mcp import exchange, receive, send
from ostf_sdk import ByteSequence
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


CASES = {
    "cancel-before": "vst3",
    "disconnect-before": "clap",
    "cancel-after": "clap",
    "cancel-undo": "vst3",
    "concurrent": "clap",
    "cancel-queued": "vst3",
}
OVERLAPPING = {"concurrent", "cancel-queued"}


def wait_for_event(mode, marker, is_cancelled):
    marker.touch()
    end = monotonic() + 8
    while monotonic() < end:
        if mode in OVERLAPPING:
            if marker.with_name("continue").exists():
                return
        elif is_cancelled is not None:
            if is_cancelled():
                return
        else:
            try:
                from_thread.check_cancelled()
            except asyncio.CancelledError:
                return
        sleep(0.01)
    raise AssertionError(f"MCP {mode} did not reach the expected lifecycle boundary")


async def exercise_fixture(backend, mode, marker, *, executor=None):
    owner = executor.submit(get_ident).result() if executor else None
    cancellation = None

    def on_owner(function):
        def checked(*args, **kwargs):
            assert owner is None or get_ident() == owner, "Host call ran off the control thread"
            return function(*args, **kwargs)
        return checked

    def run_on_host(operation, is_cancelled):
        def run():
            nonlocal cancellation
            cancellation = is_cancelled
            try:
                return operation()
            finally:
                cancellation = None
        return executor.submit(run).result()

    def setup():
        backend.snapshot = on_owner(backend.snapshot)
        backend.capture_state = on_owner(backend.capture_state)
        backend.compare_and_set = on_owner(backend.compare_and_set)
        session = ReferencePluginSession("mix", {"gain": backend}, lambda _: True, lambda *_: True)
        original = backend.capture_state()
        prompts = []

        def confirm(action, _instance, _details):
            prompts.append(action)
            if mode in OVERLAPPING | {"cancel-before", "disconnect-before"} or (
                    mode == "cancel-undo" and action == "undo"):
                wait_for_event(mode, marker, cancellation)
            return True

        if mode == "cancel-after":
            def capture():
                if backend.applications:
                    wait_for_event(mode, marker, cancellation)
                return {"score": ByteSequence.capture(b'{"title":"Mix"}', 4096)}

            session.enable_project_sync(capture)

        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, on_owner(confirm))
        client.close = on_owner(client.close)

        def verify():
            committed = mode in OVERLAPPING | {"cancel-after", "cancel-undo"}
            assert backend.applications == ([25] if committed else [])
            assert session.catalog("gain")["projectRevision"] == (2 if committed else 1)
            assert (backend.capture_state() != original) is committed
            assert prompts == (["apply", "undo"] if mode == "cancel-undo" else ["apply"])
            assert client.read_change_receipt("gain", "one-edit") == {"status": "denied"}

        return client, verify

    if executor is None:
        client, verify = setup()
        await serve_parameter_mcp(client)
        verify()
    else:
        client, verify = executor.submit(setup).result()
        await serve_parameter_mcp(client, run_on_host=run_on_host)
        executor.submit(verify).result()


async def serve_fixture(mode, marker, paths, scheduled):
    native = open_native(paths, clap=CASES[mode] == "clap")
    if not scheduled:
        with native as backend:
            await exercise_fixture(backend, mode, marker)
        return
    with ThreadPoolExecutor(max_workers=1, thread_name_prefix="ostf-host-control") as executor:
        stack = ExitStack()
        try:
            backend = executor.submit(stack.enter_context, native).result()
            await exercise_fixture(backend, mode, marker, executor=executor)
        finally:
            executor.submit(stack.close).result()


async def check_client(process, mode, marker):
    reply = await exchange(process, "initialize", {
        "protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "ostf-lifecycle", "version": "1"},
    }, 1)
    assert reply["protocolVersion"] == "2025-11-25"
    await send(process, "notifications/initialized", {})

    def call(name, arguments):
        return {"name": "ostf_" + name, "arguments": arguments}

    catalog = (await exchange(process, "tools/call", call("read_catalog", {"instanceId": "gain"}), 2))[
        "structuredContent"]["catalog"]
    route = {"instanceId": "gain", "requestId": "one-edit"}
    apply = call("apply_change", {**route, "proposal": make_typed_request(catalog, 25).decode()})
    expected = {"status": "applied", "revision": 2, "value": 25}
    if mode == "cancel-undo":
        assert (await exchange(process, "tools/call", apply, 3))["structuredContent"] == expected
        await send(process, "tools/call", call("undo_change", {"instanceId": "gain"}), 4)
    else:
        await send(process, "tools/call", apply, 4)
    end = monotonic() + 8
    while not marker.exists():
        assert monotonic() < end, "MCP call did not reach the host breakpoint"
        await asyncio.sleep(0.01)

    if mode == "disconnect-before":
        process.stdin.close()
        return
    if mode in OVERLAPPING:
        await send(process, "tools/call", apply, 5)
        if mode == "cancel-queued":
            await exchange(process, "ping", {}, 7)
            await send(process, "notifications/cancelled", {"requestId": 5})
            cancelled = await receive(process)
            assert cancelled["id"] == 5 and "error" in cancelled, cancelled
        marker.with_name("continue").touch()
        ids = {4} if mode == "cancel-queued" else {4, 5}
        replies = [await receive(process) for _ in ids]
        assert {reply["id"] for reply in replies} == ids
        assert all(reply["result"]["structuredContent"] == expected for reply in replies)
    else:
        await send(process, "notifications/cancelled", {"requestId": 4})
        cancelled = await receive(process)
        assert cancelled["id"] == 4 and "error" in cancelled, cancelled
    result = await exchange(process, "tools/call", call("read_change_receipt", route), 6)
    if mode == "cancel-before":
        assert result["structuredContent"] == {"status": "not-found"}
    else:
        assert result["structuredContent"] == expected


async def check(paths, scheduled):
    for mode, format_name in CASES.items():
        with TemporaryDirectory(prefix="ostf-mcp-lifecycle-") as directory:
            marker = Path(directory) / "reached"
            native = paths[:2] if format_name == "vst3" else paths[2:]
            process = await asyncio.create_subprocess_exec(
                sys.executable, str(Path(__file__).resolve()), "--server", mode, str(marker),
                "scheduled" if scheduled else "worker", *native,
                stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            )
            try:
                await check_client(process, mode, marker)
                process.stdin.close()
                assert await asyncio.wait_for(process.wait(), timeout=10) == 0, mode
            finally:
                if process.returncode is None:
                    process.kill()
                    await process.wait()
        print(f"{'control thread' if scheduled else 'MCP worker'}: {format_name} {mode} passed", flush=True)


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 6 and args[0] == "--server" and args[1] in CASES and args[3] in {"scheduled", "worker"}:
        asyncio.run(serve_fixture(args[1], Path(args[2]), args[4:], args[3] == "scheduled"))
    elif len(args) == 4:
        asyncio.run(check(args, scheduled=False))
    elif len(args) == 5 and args[0] == "--scheduled":
        asyncio.run(check(args[1:], scheduled=True))
    else:
        raise SystemExit("usage: check_parameter_mcp_lifecycle.py [--scheduled] VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
