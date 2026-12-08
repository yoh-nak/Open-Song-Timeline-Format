"""Cancel saved Global Mix requests on both sides of the SQLite commit."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep
from unittest.mock import patch

from check_global_mix_batch_saved import capture_states
from check_global_mix_batch_transport import make_proposal
from check_native_parameter import open_native
from check_parameter_mcp_saved import connect, preserved_members, saved_archive
from check_parameter_pipe import prepare_native_inventory_capture
from native_plugin_state_package import LIMITS, build_package, fixture_binding, read_states
from native_state_checkpoint import PROJECT, _store
from ostf_sdk import ByteSequence
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from saved_global_mix import SavedGlobalMix


async def serve(directory, paths):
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
            if marker.exists():
                return
            marker.touch()
            deadline = monotonic() + 10
            while not cancelled():
                assert monotonic() < deadline, f"No cancellation received for {phase}"
                sleep(0.01)

        def setup():
            store = stack.enter_context(closing(_store(directory / "session.sqlite")))
            vocal = stack.enter_context(open_native(paths[:2], clap=False))
            bass = stack.enter_context(open_native(paths[2:], clap=True))
            devices = {"vocal": vocal, "bass": bass}
            original = capture_states(devices)
            archive = ByteSequence.capture(build_package(original), LIMITS.max_archive_bytes)
            assert store.replace(PROJECT, None, archive, "seed").revision == "1"
            commit = SavedGlobalMix(store, PROJECT, devices,
                                    {key: fixture_binding(device.format) for key, device in devices.items()})
            replace = store.replace

            def observe_save(project, revision, candidate, operation_id):
                result = replace(project, revision, candidate, operation_id)
                assert result.state == "saved"
                action = operation_id.split(":")[1]
                wait_for_cancellation(f"after-{action}")
                return result

            def commit_batch(action, revision, states, guard):
                def guard_after_staging():
                    wait_for_cancellation(f"before-{action}")
                    return guard()
                return commit(action, revision, states, guard_after_staging)

            stack.enter_context(patch.object(store, "replace", side_effect=observe_save))
            session = ReferencePluginSession(
                PROJECT, devices, lambda _: True, lambda *_: True,
                capture_inventory_layout=prepare_native_inventory_capture(devices),
                enable_global_mix_transactions=True, commit_global_mix=commit_batch,
            )
            client = ReferenceParameterClient(
                session, lambda _: True, lambda *_: True, lambda *_: True,
                allows_inventory_track=lambda _: True, allows_inventory_endpoint=lambda _: True,
            )
            return client, devices, original, session

        try:
            client, devices, initial, session = owner.submit(setup).result()
            await serve_parameter_mcp(client, run_on_host=run_on_host)

            def verify():
                assert capture_states(devices) == initial
                assert [device.applications for device in devices.values()] == [[25, 25], [75, 75]]
                assert session.catalog("vocal")["projectRevision"] == 3
                assert client.read_global_mix_batch_receipt("apply") == {"status": "denied"}

            owner.submit(verify).result()
        finally:
            owner.submit(stack.close).result()


async def client_check(process, directory):
    call, interrupt = await connect(process, directory)
    inventory = (await call("read_global_plugin_inventory"))["inventory"]
    source = saved_archive(directory, 1)
    proposal = make_proposal(inventory)
    apply = {"proposal": proposal, "requestId": "apply"}
    undo = {"projectRevision": 2, "requestId": "undo"}

    await interrupt("before-apply", "apply_global_mix_batch", **apply)
    assert await call("read_global_mix_batch_receipt", requestId="apply") == {"status": "not-found"}
    assert (await call("read_global_plugin_inventory"))["inventory"] == inventory
    assert saved_archive(directory, 1) == source

    await interrupt("after-apply", "apply_global_mix_batch", **apply)
    applied = {"status": "applied", "revision": 2, "changed": 2}
    assert await call("read_global_mix_batch_receipt", requestId="apply") == applied
    assert await call("apply_global_mix_batch", **apply) == applied
    changed = saved_archive(directory, 2)
    assert preserved_members(changed) == preserved_members(source)
    assert all(new.data != old.data for new, old in zip(read_states(changed), read_states(source), strict=True))
    edited = (await call("read_global_plugin_inventory"))["inventory"]
    assert edited["projectRevision"] == 2

    await interrupt("before-undo", "undo_global_mix_batch", **undo)
    assert await call("read_global_mix_batch_receipt", requestId="undo") == {"status": "not-found"}
    assert (await call("read_global_plugin_inventory"))["inventory"] == edited
    assert saved_archive(directory, 2) == changed

    await interrupt("after-undo", "undo_global_mix_batch", **undo)
    undone = {"status": "applied", "revision": 3, "changed": 2}
    assert await call("read_global_mix_batch_receipt", requestId="undo") == undone
    assert await call("undo_global_mix_batch", **undo) == undone
    assert saved_archive(directory, 3) == source


async def check(paths):
    with TemporaryDirectory() as path:
        directory = Path(path)
        process = await asyncio.create_subprocess_exec(
            sys.executable, str(Path(__file__).resolve()), "--serve", path, *paths,
            stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        )
        try:
            await client_check(process, directory)
            process.stdin.close()
            assert await asyncio.wait_for(process.wait(), timeout=10) == 0
        finally:
            if process.returncode is None:
                process.kill()
                await process.wait()
    print("Saved MCP batch: pre-commit cancellation restored both live states; post-commit receipts survived")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"]:
        asyncio.run(serve(Path(sys.argv[2]), sys.argv[3:]))
    elif len(sys.argv) == 5:
        asyncio.run(check(sys.argv[1:]))
    else:
        raise SystemExit("Usage: check_global_mix_mcp_cancellation.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
