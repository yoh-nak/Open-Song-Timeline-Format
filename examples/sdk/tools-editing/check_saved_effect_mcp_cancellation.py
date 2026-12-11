"""Cancel a saved effect reorder or insertion at the OSTFP commit boundary."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from unittest.mock import patch

from check_native_effect_insert import insertion_request, native_insert_fixture, seed_saved_insert
from check_native_parameter import open_native
from check_parameter_mcp_saved import connect
from check_saved_effect_layout import PROJECT, assert_preserved, effect_client, proposal, removal_request, saved_layout_fixture
from native_state_checkpoint import _store
from native_plugin_state_package import LIMITS
from ostf_sdk import inspect_edition_ostfp
from parameter_mcp import serve_parameter_mcp


async def serve(directory, journal, paths, *, mode):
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
            def before_save(action):
                phase = f"before-{action}"
                if not (directory / phase).exists():
                    wait_for_cancellation(phase)

            if mode == "insert":
                def seed(layout, vst):
                    return seed_saved_insert(store, layout, vst)[0]

                client, _, _, staged, discarded = stack.enter_context(native_insert_fixture(
                    paths, fail_readback=lambda: False, confirm=lambda *_: True, save=seed, before_save=before_save,
                ))
                original = store.read("native-insert").bytes
            else:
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

            def watch_guard(writer, action):
                def commit(expected, candidate, guard, *args):
                    def guard_after_staging():
                        before_save(action or ("apply" if store.read(PROJECT).revision == "1" else "undo"))
                        guard()

                    return writer(expected, candidate, guard_after_staging, *args)
                return commit

            stack.enter_context(patch.object(store, "replace", side_effect=observe_save))
            if mode == "remove":
                inverse = watch_guard(saved.restore_removed_effect, "undo")
                stack.enter_context(patch.object(saved, "restore_removed_effect", side_effect=inverse))
                session, client = effect_client(backends, saved, removal=watch_guard(saved.remove, "apply"))
            elif mode == "reorder":
                session, client = effect_client(backends, saved, watch_guard(saved.replace, None))

            def verify():
                active = store.read("native-insert" if mode == "insert" else PROJECT)
                assert active.revision == "3" and active.bytes.copy_bytes() == original.copy_bytes()
                if mode == "insert":
                    assert len(set(staged)) == 2 and discarded == staged
                    assert client.read_effect_insert_receipt("undo") == {"status": "denied"}
                    return
                assert session.catalog("vocal")["projectRevision"] == 3
                receipt = client.read_effect_removal_receipt if mode == "remove" else client.read_effect_chain_receipt
                assert receipt("undo") == {"status": "denied"}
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


async def check_insertion_client(process, directory):
    call, interrupt = await connect(process, directory)
    chain = (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"]
    assert "insert" in chain["supportedOperations"]
    apply = {"proposal": insertion_request(), "requestId": "apply"}
    undo = {"projectRevision": 2, "requestId": "undo"}

    def archive(revision):
        with closing(_store(directory / "session.sqlite")) as reader:
            active = reader.read("native-insert")
            assert active.revision == str(revision)
            return active.bytes.copy_bytes()

    original = archive(1)
    await interrupt("before-apply", "apply_effect_insert", **apply)
    assert await call("read_effect_insert_receipt", requestId="apply") == {"status": "not-found"}
    assert (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"] == chain
    assert archive(1) == original

    await interrupt("after-apply", "apply_effect_insert", **apply)
    applied = await call("read_effect_insert_receipt", requestId="apply")
    assert applied["status"] == "applied" and applied["revision"] == 2
    assert await call("apply_effect_insert", **apply) == applied
    key = applied["instanceId"]
    edited = (await call("read_effect_chain", trackId="vocal", projectRevision=2))["chain"]
    assert [slot["instanceId"] for slot in edited["effects"]] == ["vst", key]
    changed = archive(2)
    slots = inspect_edition_ostfp(changed, LIMITS).inspect_production_device_chain("vocal")
    assert [slot.device_id for slot in slots] == ["vst-gain", key] and slots[1].state_bytes is not None
    assert (await call("read_catalog", instanceId=key))["catalog"]["parameters"][0]["value"] == 75

    await interrupt("before-undo", "undo_effect_insert", **undo)
    assert await call("read_effect_insert_receipt", requestId="undo") == {"status": "not-found"}
    assert (await call("read_effect_chain", trackId="vocal", projectRevision=2))["chain"] == edited
    assert (await call("read_catalog", instanceId=key))["catalog"]["parameters"][0]["value"] == 75
    assert archive(2) == changed

    await interrupt("after-undo", "undo_effect_insert", **undo)
    result = {"status": "applied", "revision": 3}
    assert await call("read_effect_insert_receipt", requestId="undo") == result
    assert await call("undo_effect_insert", **undo) == result
    assert (await call("read_effect_chain", trackId="vocal", projectRevision=3))["chain"]["effects"] == chain["effects"]
    assert [item["instanceId"] for item in (await call("list_instances"))["instances"]] == ["vst"]
    assert archive(3) == original


async def check_removal_client(process, directory):
    call, interrupt = await connect(process, directory)
    chain = (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"]
    apply = {"proposal": removal_request("bass").decode(), "requestId": "apply"}
    undo = {"projectRevision": 2, "requestId": "undo"}

    def archive(revision):
        with closing(_store(directory / "session.sqlite")) as reader:
            active = reader.read(PROJECT)
            assert active.revision == str(revision)
            return active.bytes.copy_bytes()

    original = archive(1)
    await interrupt("before-apply", "apply_effect_remove", **apply)
    assert await call("read_effect_remove_receipt", requestId="apply") == {"status": "not-found"}
    assert (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"] == chain
    assert archive(1) == original

    await interrupt("after-apply", "apply_effect_remove", **apply)
    applied = {"status": "applied", "revision": 2, "instanceId": "bass"}
    assert await call("read_effect_remove_receipt", requestId="apply") == applied
    assert await call("apply_effect_remove", **apply) == applied
    edited = (await call("read_effect_chain", trackId="vocal", projectRevision=2))["chain"]
    assert edited["effects"] == chain["effects"][:1]
    changed = archive(2)
    slots = inspect_edition_ostfp(changed, LIMITS).inspect_production_device_chain("vocal")
    assert [slot.device_id for slot in slots] == ["vst3-gain"]

    await interrupt("before-undo", "undo_effect_remove", **undo)
    assert await call("read_effect_remove_receipt", requestId="undo") == {"status": "not-found"}
    assert (await call("read_effect_chain", trackId="vocal", projectRevision=2))["chain"] == edited
    assert archive(2) == changed

    await interrupt("after-undo", "undo_effect_remove", **undo)
    undone = {"status": "applied", "revision": 3}
    assert await call("read_effect_remove_receipt", requestId="undo") == undone
    assert await call("undo_effect_remove", **undo) == undone
    assert (await call("read_effect_chain", trackId="vocal", projectRevision=3))["chain"]["effects"] == chain["effects"]
    assert archive(3) == original


async def check(paths, *, mode="reorder"):
    for journal in ("delete", "wal"):
        with TemporaryDirectory() as path:
            process = await asyncio.create_subprocess_exec(
                sys.executable, str(Path(__file__).resolve()), "--serve", path, journal,
                mode, *paths,
                stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
            )
            try:
                verify = {"reorder": check_client, "insert": check_insertion_client, "remove": check_removal_client}[mode]
                await verify(process, Path(path))
                process.stdin.close()
                assert await asyncio.wait_for(process.wait(), timeout=10) == 0
            finally:
                if process.returncode is None:
                    process.kill()
                    await process.wait()
        print(f"{journal}: saved effect {mode} and Undo cancel before commit; receipts survive after commit")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"]:
        asyncio.run(serve(Path(sys.argv[2]), sys.argv[3], sys.argv[5:], mode=sys.argv[4]))
    elif len(sys.argv) == 6 and sys.argv[1] in ("--insert", "--remove"):
        asyncio.run(check(sys.argv[2:], mode=sys.argv[1][2:]))
    elif len(sys.argv) == 5:
        asyncio.run(check(sys.argv[1:]))
    else:
        raise SystemExit("Usage: check_saved_effect_mcp_cancellation.py [--insert | --remove] VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
