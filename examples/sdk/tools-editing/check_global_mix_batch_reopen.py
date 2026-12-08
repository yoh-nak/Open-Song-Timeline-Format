"""Reopen saved Global Mix state in a fresh MCP host process."""

import asyncio
from contextlib import closing
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
from uuid import uuid4

from check_global_mix_batch_saved import capture_states
from check_global_mix_batch_transport import make_proposal
from check_native_parameter import open_native
from check_parameter_mcp_saved import connect, saved_archive
from check_parameter_pipe import prepare_native_inventory_capture
from native_plugin_state_package import LIMITS, build_package, fixture_binding, read_states
from native_state_checkpoint import PROJECT, _store
from ostf_sdk import ByteSequence
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from saved_global_mix import SavedGlobalMix


async def serve(mode, directory, paths):
    with (open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass,
          closing(_store(directory / "session.sqlite")) as store):
        devices = {"vocal": vocal, "bass": bass}
        fresh_states = capture_states(devices)
        if mode == "seed":
            archive = ByteSequence.capture(build_package(fresh_states), LIMITS.max_archive_bytes)
            assert store.replace(PROJECT, None, archive, "seed").revision == "1"
        bindings = {key: fixture_binding(device.format) for key, device in devices.items()}
        if mode == "reopen":
            restore_bass = bass.restore_state
            with patch.object(bass, "restore_state", side_effect=lambda data: (
                restore_bass(data) if data == fresh_states[1].data else False
            )):
                try:
                    SavedGlobalMix.reopen(store, PROJECT, devices, bindings)
                except RuntimeError as error:
                    assert "rolled-back" in str(error)
                else:
                    raise AssertionError("a failed device restore opened a partial session")
            assert capture_states(devices) == fresh_states
        mix = SavedGlobalMix.reopen(store, PROJECT, devices, bindings)
        opened = capture_states(devices)
        stored = store.read(PROJECT)
        assert opened == read_states(stored.bytes.copy_bytes())
        assert all((fresh.data == restored.data) == (mode == "seed")
                   for fresh, restored in zip(fresh_states, opened, strict=True))

        session = ReferencePluginSession(
            uuid4().hex, devices, lambda _: True, lambda *_: True,
            capture_inventory_layout=prepare_native_inventory_capture(devices), enable_global_mix_transactions=True,
            commit_global_mix=mix, reconcile_checkpoint=mix.reconcile_checkpoint,
        )

        def capture_views():
            return {key: ByteSequence.capture(device.capture_state(), LIMITS.max_archive_bytes)
                    for key, device in devices.items()}

        sync = session.enable_project_sync(capture_views)
        subscriptions = [sync.subscribe(key) for key in devices]
        assert [snapshot.view.copy_bytes() for snapshot in subscriptions] == [state.data for state in opened]
        (directory / f"{mode}-ready.json").write_text(json.dumps({
            "storageRevision": stored.revision,
            "subscriptions": [snapshot.subscription_id for snapshot in subscriptions],
            "revision": sync.project_revision,
        }), encoding="utf-8")
        client = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, lambda *_: True,
            allows_inventory_track=lambda _: True, allows_inventory_endpoint=lambda _: True,
        )
        await serve_parameter_mcp(client)
        assert client.read_global_mix_batch_receipt("batch") == {"status": "denied"}
        if mode == "reopen":
            assert capture_states(devices) == opened and sync.project_revision == 3


async def run_host(mode, directory, paths, *, earlier_proposal=None):
    process = await asyncio.create_subprocess_exec(
        sys.executable, str(Path(__file__).resolve()), "--serve", mode, str(directory), *paths,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
    )
    try:
        call, _ = await connect(process, directory)
        inventory = (await call("read_global_plugin_inventory"))["inventory"]
        assert inventory["projectRevision"] == 1
        ready = json.loads((directory / f"{mode}-ready.json").read_text(encoding="utf-8"))
        assert ready["revision"] == 1
        proposal = make_proposal(inventory)
        if mode == "seed":
            assert ready["storageRevision"] == "1"
            applied = await call("apply_global_mix_batch", proposal=proposal, requestId="batch")
            assert applied == {"status": "applied", "revision": 2, "changed": 2}
            assert await call("read_global_mix_batch_receipt", requestId="batch") == applied
        else:
            assert ready["storageRevision"] == "2"
            opened_archive = saved_archive(directory, 2)
            for instance_id, expected in (("vocal", 25), ("bass", 75)):
                catalog = (await call("read_catalog", instanceId=instance_id))["catalog"]
                assert catalog["projectRevision"] == 1 and catalog["parameters"][0]["value"] == expected
            assert await call("read_global_mix_batch_receipt", requestId="batch") == {"status": "not-found"}
            assert await call("preview_global_mix_batch", proposal=earlier_proposal) == {"status": "wrong-target"}
            assert await call("undo_global_mix_batch", projectRevision=1, requestId="old-undo") == {"status": "no-undo"}
            next_proposal = json.loads(proposal)
            for change in next_proposal["input"]["changes"]:
                change["after"] = 50
            applied = await call("apply_global_mix_batch", proposal=json.dumps(next_proposal), requestId="batch")
            assert applied == {"status": "applied", "revision": 2, "changed": 2}
            assert saved_archive(directory, 3) != opened_archive
            assert await call("undo_global_mix_batch", projectRevision=2, requestId="undo") == {
                "status": "applied", "revision": 3, "changed": 2,
            }
            assert saved_archive(directory, 4) == opened_archive
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
        return set(ready["subscriptions"]), proposal
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()


async def check(paths):
    with TemporaryDirectory() as path:
        directory = Path(path)
        first, earlier_proposal = await run_host("seed", directory, paths)
        reopened, _ = await run_host("reopen", directory, paths, earlier_proposal=earlier_proposal)
        assert first.isdisjoint(reopened)
    print("Fresh MCP host: restored native VST3 and CLAP, established new subscriptions, and saved and undid a new batch")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"]:
        asyncio.run(serve(sys.argv[2], Path(sys.argv[3]), sys.argv[4:]))
    elif len(sys.argv) == 5:
        asyncio.run(check(sys.argv[1:]))
    else:
        raise SystemExit("Usage: check_global_mix_batch_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
