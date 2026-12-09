"""Insert a live CLAP effect through the reference host's checked factory."""

import asyncio
from contextlib import ExitStack, contextmanager
from copy import deepcopy
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_native_parameter import open_native
from effect_chain_insert import StagedEffect
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


CLAP_GAIN = "org.ostf.portable-dsp.gain-preview"


@contextmanager
def native_insert_fixture(paths, *, fail_readback, confirm):
    with open_native(paths[:2], clap=False) as vst, ExitStack() as leases:
        layout = {
            "tracks": [{"trackId": "vocal", "trackType": "audio", "name": "Vocal",
                        "enabled": True, "mute": False, "solo": False}],
            "instances": [{"instanceId": "vst", "trackId": "vocal", "kind": "effect", "position": 0, "bypass": False}],
            "connections": [],
        }
        original = deepcopy(layout)
        vst_state = vst.capture_state()
        discarded = []
        staged = []

        def replace(expected, candidate):
            assert layout == expected
            layout.update(candidate)
            if fail_readback() and len(candidate["instances"]) == 2:
                layout["instances"][1]["bypass"] = True
            return True

        def stage(key, review):
            assert review["plugin"]["pluginId"] == CLAP_GAIN
            lease = leases.enter_context(ExitStack())
            backend = lease.enter_context(open_native(paths[2:], clap=True))
            staged.append(key)

            def discard():
                lease.close()
                discarded.append(key)

            return StagedEffect(backend, discard)

        session = ReferencePluginSession(
            "native-insert", {"vst": vst}, lambda _: True, lambda *_: True,
            capture_inventory_layout=lambda: layout, replace_effect_layout=replace,
            capture_effect_insert_candidates=lambda _: {
                "catalogRevision": 1, "effects": [{"format": "clap", "pluginId": CLAP_GAIN, "displayName": "Gain"}],
            },
            stage_effect_insert=stage,
        )
        client = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, confirm,
            allows_inventory_track=lambda _: True, allows_effect_insert=lambda *_: True,
        )
        try:
            yield client, layout, original, staged, discarded
            assert vst.capture_state() == vst_state
        finally:
            client.close()


def insertion_request():
    return json.dumps({
        "revision": 1, "operation": "insert-effect", "target": "effect-chain",
        "input": {"projectId": "native-insert", "projectRevision": 1, "catalogRevision": 1,
                  "trackId": "vocal", "before": ["vst"], "afterInstanceId": "vst",
                  "plugin": {"format": "clap", "pluginId": CLAP_GAIN}},
    })


def check(paths):
    fail_readback = True
    with native_insert_fixture(paths, fail_readback=lambda: fail_readback, confirm=lambda *_: True) as fixture:
        client, layout, original, staged, discarded = fixture
        request = insertion_request().encode()
        assert client.apply_effect_insertion(request) == {"status": "rolled-back", "cause": "topology-readback"}
        assert discarded == staged and len(discarded) == 1 and layout == original
        assert client.read_catalog(discarded[0]) is None
        fail_readback = False
        result = client.apply_effect_insertion(request)
        assert result["status"] == "applied" and result["revision"] == 2
        key = result["instanceId"]
        assert key == staged[-1] and key not in discarded
        chain = client.read_effect_chain("vocal", 2)["chain"]
        assert [row["instanceId"] for row in chain["effects"]] == ["vst", key]
        catalog = client.read_catalog(key)
        assert catalog["plugin"] == {"format": "clap", "pluginId": CLAP_GAIN}
        assert catalog["parameters"][0]["value"] == 100
        assert client.undo_effect_insertion(2) == {"status": "applied", "revision": 3}
        assert layout == original and discarded == staged
        assert client.read_catalog(key) is None
        assert {row["instanceId"] for row in client.list_instances()} == {"vst"}
    print("Native effect insert and Undo: CLAP was registered then released; original VST3 state was preserved")


async def serve_mcp(paths):
    from parameter_mcp import serve_parameter_mcp

    approvals = []

    def confirm(action, track, _details):
        approvals.append((action, track))
        return len(approvals) > 1

    with native_insert_fixture(paths, fail_readback=lambda: False, confirm=confirm) as fixture:
        client, layout, original, staged, discarded = fixture
        await serve_parameter_mcp(client)
        assert layout == original and staged == discarded and len(staged) == 1
        assert approvals == [("insert-effect", "vocal"), ("insert-effect", "vocal"), ("undo-effect-insert", "vocal")]
        assert client.read_effect_insert_receipt("insert") == {"status": "denied"}


async def check_mcp(paths):
    from check_parameter_mcp_saved import connect

    process = await asyncio.create_subprocess_exec(
        sys.executable, str(Path(__file__).resolve()), "--serve-mcp", *paths,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
    )
    try:
        with TemporaryDirectory() as directory:
            call, _ = await connect(process, Path(directory))
            chain = (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"]
            assert chain["supportedOperations"] == ["insert"]
            args = {"proposal": insertion_request(), "requestId": "insert"}
            assert await call("apply_effect_insert", **args) == {"status": "confirmation-declined"}
            assert await call("read_effect_insert_receipt", requestId="insert") == {"status": "not-found"}
            result = await call("apply_effect_insert", **args)
            assert result["status"] == "applied" and result["revision"] == 2
            assert await call("apply_effect_insert", **args) == result
            assert await call("read_effect_insert_receipt", requestId="insert") == result
            current = (await call("read_effect_chain", trackId="vocal", projectRevision=2))["chain"]
            assert [effect["instanceId"] for effect in current["effects"]] == ["vst", result["instanceId"]]
            undo = {"projectRevision": 2, "requestId": "undo"}
            undone = {"status": "applied", "revision": 3}
            assert await call("undo_effect_insert", **undo) == undone
            assert await call("undo_effect_insert", **undo) == undone
            assert await call("read_effect_insert_receipt", requestId="undo") == undone
            assert await call("apply_effect_insert", **args) == result
            restored = (await call("read_effect_chain", trackId="vocal", projectRevision=3))["chain"]
            assert restored["effects"] == chain["effects"]
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()
    print("Native MCP insertion: one CLAP instance, one Undo and replayed results verified")


if __name__ == "__main__":
    if len(sys.argv) == 6 and sys.argv[1] == "--serve-mcp":
        asyncio.run(serve_mcp(sys.argv[2:]))
    elif len(sys.argv) == 6 and sys.argv[1] == "--mcp":
        asyncio.run(check_mcp(sys.argv[2:]))
    elif len(sys.argv) == 5:
        check(sys.argv[1:])
    else:
        raise SystemExit("Usage: check_native_effect_insert.py [--mcp] VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
