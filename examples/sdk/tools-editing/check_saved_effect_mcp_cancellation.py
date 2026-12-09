"""Cancel an effect reorder at the saved OSTFP commit boundary."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from unittest.mock import patch

from check_native_parameter import open_native
from check_parameter_mcp_saved import connect
from check_saved_effect_layout import PROJECT, assert_preserved, effect_client, proposal, saved_layout_fixture
from native_state_checkpoint import _store
from parameter_mcp import serve_parameter_mcp


async def serve(directory, journal, paths):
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

        def wait_for_cancellation(phase):
            marker = directory / phase
            assert not marker.exists(), f"Repeated commit phase {phase}"
            marker.touch()
            deadline = monotonic() + 10
            while not cancelled():
                assert monotonic() < deadline, f"No cancellation received for {phase}"
                sleep(0.01)

        def setup():
            database = directory / "session.sqlite"
            with closing(sqlite3.connect(database)) as connection:
                assert connection.execute(f"PRAGMA journal_mode={journal}").fetchone() == (journal,)
            store = stack.enter_context(closing(_store(database)))
            backends = {
                "vocal": stack.enter_context(open_native(paths[:2], clap=False)),
                "bass": stack.enter_context(open_native(paths[2:], clap=True)),
            }
            saved, original, states = saved_layout_fixture(store, backends)
            replace = store.replace

            def observe_save(project, revision, candidate, operation):
                result = replace(project, revision, candidate, operation)
                assert result.state == "saved"
                wait_for_cancellation("after-apply" if revision == "1" else "after-undo")
                return result

            def commit_layout(expected, candidate, guard):
                action = "apply" if store.read(PROJECT).revision == "1" else "undo"

                def guard_after_staging():
                    phase = f"before-{action}"
                    if not (directory / phase).exists():
                        wait_for_cancellation(phase)
                    guard()

                return saved.replace(expected, candidate, guard_after_staging)

            stack.enter_context(patch.object(store, "replace", side_effect=observe_save))
            session, client = effect_client(backends, saved, commit_layout)

            def verify():
                active = store.read(PROJECT)
                assert active.revision == "3" and active.bytes.copy_bytes() == original.copy_bytes()
                assert session.catalog("vocal")["projectRevision"] == 3
                assert client.read_effect_chain_receipt("undo") == {"status": "denied"}
                assert all(device.capture_state() == state.data
                           for device, state in zip(backends.values(), states, strict=True))

            return client, verify

        try:
            client, verify = owner.submit(setup).result()
            await serve_parameter_mcp(client, run_on_host=run_on_host)
            owner.submit(verify).result()
        finally:
            owner.submit(stack.close).result()


async def check_client(process, directory):
    call, interrupt = await connect(process, directory)
    chain = (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"]
    assert chain["supportedOperations"] == ["reorder"]
    apply = {"proposal": proposal(1).decode(), "requestId": "apply"}
    undo = {"projectRevision": 2, "requestId": "undo"}

    def archive(revision):
        with closing(_store(directory / "session.sqlite")) as reader:
            active = reader.read(PROJECT)
            assert active.revision == str(revision)
            return active.bytes.copy_bytes()

    original = archive(1)
    await interrupt("before-apply", "apply_effect_chain", **apply)
    assert await call("read_effect_chain_receipt", requestId="apply") == {"status": "not-found"}
    assert (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"] == chain
    assert archive(1) == original

    await interrupt("after-apply", "apply_effect_chain", **apply)
    applied = {"status": "applied", "revision": 2}
    assert await call("read_effect_chain_receipt", requestId="apply") == applied
    assert await call("apply_effect_chain", **apply) == applied
    edited = (await call("read_effect_chain", trackId="vocal", projectRevision=2))["chain"]
    assert edited["effects"] == chain["effects"][::-1]
    changed = archive(2)
    assert_preserved(original, changed)

    await interrupt("before-undo", "undo_effect_chain", **undo)
    assert await call("read_effect_chain_receipt", requestId="undo") == {"status": "not-found"}
    assert (await call("read_effect_chain", trackId="vocal", projectRevision=2))["chain"] == edited
    assert archive(2) == changed

    await interrupt("after-undo", "undo_effect_chain", **undo)
    undone = {"status": "applied", "revision": 3}
    assert await call("read_effect_chain_receipt", requestId="undo") == undone
    assert await call("undo_effect_chain", **undo) == undone
    final = (await call("read_effect_chain", trackId="vocal", projectRevision=3))["chain"]
    assert final["effects"] == chain["effects"] and archive(3) == original


async def check(paths):
    for journal in ("delete", "wal"):
        with TemporaryDirectory() as path:
            process = await asyncio.create_subprocess_exec(
                sys.executable, str(Path(__file__).resolve()), "--serve", path, journal, *paths,
                stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            )
            try:
                await check_client(process, Path(path))
                process.stdin.close()
                assert await asyncio.wait_for(process.wait(), timeout=10) == 0
            finally:
                if process.returncode is None:
                    process.kill()
                    await process.wait()
        print(f"{journal}: saved chain Apply and Undo cancel before commit; receipts survive after commit")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"]:
        asyncio.run(serve(Path(sys.argv[2]), sys.argv[3], sys.argv[4:]))
    elif len(sys.argv) == 5:
        asyncio.run(check(sys.argv[1:]))
    else:
        raise SystemExit("Usage: check_saved_effect_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
