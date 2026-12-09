"""Reopen a saved effect order and native state in a fresh MCP process."""

import asyncio
from contextlib import closing
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
from uuid import uuid4

from check_native_parameter import open_native
from check_parameter_mcp_saved import connect
from check_saved_effect_layout import (
    EFFECT_BINDINGS, PROJECT, assert_preserved, effect_client, effect_layout, proposal, saved_layout_fixture,
)
from native_state_checkpoint import _store
from parameter_mcp import serve_parameter_mcp
from saved_effect_layout import SavedEffectLayout


def states(backends):
    return [device.capture_state() for device in backends.values()]


async def serve(mode, directory, paths):
    with (open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass,
          closing(_store(directory / "session.sqlite")) as store):
        backends = {"vocal": vocal, "bass": bass}
        if mode == "seed":
            for device, after in zip(backends.values(), (25, 75), strict=True):
                catalog = device.snapshot()
                parameter = catalog["parameters"][0]
                assert device.compare_and_set(catalog["catalogRevision"], parameter["id"], parameter["value"], after) == {
                    "status": "applied", "value": after,
                }
            saved, _, _ = saved_layout_fixture(store, backends)
        else:
            original = states(backends)
            args = (store, PROJECT, effect_layout(backends), "vocal", "vocal", EFFECT_BINDINGS, backends)
            restore_vocal = vocal.restore_state
            with patch.object(vocal, "restore_state",
                              side_effect=lambda data: restore_vocal(data) if data == original[0] else False):
                try:
                    SavedEffectLayout.reopen(*args)
                except RuntimeError as error:
                    assert "rolled-back" in str(error)
                else:
                    raise AssertionError("Failed startup restored only part of the chain")
            assert states(backends) == original
            saved = SavedEffectLayout.reopen(*args)
            assert all(a != b for a, b in zip(states(backends), original, strict=True))
        session, client = effect_client(backends, saved, project_id=uuid4().hex)
        await serve_parameter_mcp(client)
        assert client.read_effect_chain_receipt("apply") == {"status": "denied"}
        assert session.catalog("vocal")["projectRevision"] == (2 if mode == "seed" else 3)


def archive(directory, revision):
    with closing(_store(directory / "session.sqlite")) as store:
        active = store.read(PROJECT)
        assert active.revision == str(revision)
        return active.bytes.copy_bytes()


async def host(mode, directory, paths, earlier=None):
    process = await asyncio.create_subprocess_exec(
        sys.executable, str(Path(__file__).resolve()), "--serve", mode, str(directory), *paths,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
    )
    try:
        call, _ = await connect(process, directory)
        chain = (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"]
        order = [effect["instanceId"] for effect in chain["effects"]]
        for instance, gain in (("vocal", 25), ("bass", 75)):
            catalog = (await call("read_catalog", instanceId=instance))["catalog"]
            assert catalog["parameters"][0]["value"] == gain and catalog["projectRevision"] == 1
        request = proposal(1, project_id=chain["projectId"], before=order).decode()
        if mode == "seed":
            assert order == ["vocal", "bass"]
            original = archive(directory, 1)
            result = await call("apply_effect_chain", proposal=request, requestId="apply")
            assert result == {"status": "applied", "revision": 2}
            assert await call("read_effect_chain_receipt", requestId="apply") == result
            assert_preserved(original, archive(directory, 2))
        else:
            assert order == ["bass", "vocal"]
            assert await call("preview_effect_chain", proposal=earlier) == {"status": "wrong-target"}
            assert await call("read_effect_chain_receipt", requestId="apply") == {"status": "not-found"}
            assert await call("undo_effect_chain", projectRevision=1, requestId="old-undo") == {"status": "no-undo"}
            reopened = archive(directory, 2)
            assert await call("apply_effect_chain", proposal=request, requestId="apply") == {
                "status": "applied", "revision": 2,
            }
            assert archive(directory, 3) != reopened
            assert await call("undo_effect_chain", projectRevision=2, requestId="undo") == {
                "status": "applied", "revision": 3,
            }
            assert archive(directory, 4) == reopened
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
        return request
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()


async def check(paths):
    with TemporaryDirectory() as directory:
        path = Path(directory)
        earlier = await host("seed", path, paths)
        await host("reopen", path, paths, earlier=earlier)
    print("Fresh MCP effect host: restored saved order and native states, then applied and undid a new reorder")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--serve"]:
        asyncio.run(serve(sys.argv[2], Path(sys.argv[3]), sys.argv[4:]))
    elif len(sys.argv) == 5:
        asyncio.run(check(sys.argv[1:]))
    else:
        raise SystemExit("Usage: check_saved_effect_reopen.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
