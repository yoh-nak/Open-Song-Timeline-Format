"""Insert a live CLAP effect through the reference host's checked factory."""

import asyncio
from contextlib import ExitStack, closing, contextmanager
from copy import deepcopy
from io import BytesIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from check_native_parameter import open_native
from effect_chain_insert import StagedEffect, insert_effect_layout
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


CLAP_GAIN = "org.ostf.portable-dsp.gain-preview"
CHAIN_INPUT = [-0.5, 0.375, 0.25, -0.125]


def initial_layout():
    return {
        "tracks": [{"trackId": "vocal", "trackType": "audio", "name": "Vocal",
                    "enabled": True, "mute": False, "solo": False}],
        "instances": [{"instanceId": "vst", "trackId": "vocal", "kind": "effect", "position": 0, "bypass": False}],
        "connections": [],
    }


def candidate_catalog(_):
    return {"catalogRevision": 1, "effects": [{"format": "clap", "pluginId": CLAP_GAIN, "displayName": "Gain"}]}


def configure_gain(backend, after):
    catalog = backend.snapshot()
    parameter = catalog["parameters"][0]
    assert backend.compare_and_set(catalog["catalogRevision"], parameter["id"], parameter["value"], after) == {
        "status": "applied", "value": after,
    }


def render_reference_chain(chain, backends):
    """Process a fixture block in the host's published chain order."""
    block = [CHAIN_INPUT]
    for device in chain["effects"]:
        if device["bypass"]:
            continue
        native = backends[device["instanceId"]]
        # The reference VST3 has one channel and the CLAP has two. Duplicate mono before CLAP.
        if native.format == "clap" and len(block) == 1:
            block = [block[0], block[0]]
        block = native.process_pcm(block)
    return block


@contextmanager
def native_insert_fixture(paths, *, fail_readback, confirm, save=None, before_save=None, native_devices=None):
    with open_native(paths[:2], clap=False) as vst, ExitStack() as leases:
        layout = initial_layout()
        original = deepcopy(layout)
        if native_devices is not None:
            configure_gain(vst, 50)
            native_devices["vst"] = vst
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
            if save is not None:
                configure_gain(backend, 75)
            staged.append(key)
            if native_devices is not None:
                native_devices[key] = backend

            def discard():
                lease.close()
                discarded.append(key)
                if native_devices is not None:
                    del native_devices[key]

            return StagedEffect(backend, discard)

        writer = {"capture_inventory_layout": lambda: layout, "replace_effect_layout": replace}
        if save is not None:
            saved = save(layout, vst)

            def guarded(writer, action):
                def commit(expected, candidate, guard, *state):
                    def before_commit():
                        if before_save is not None:
                            before_save(action)
                        guard()

                    return writer(expected, candidate, before_commit, *state)
                return commit

            writer = {"capture_inventory_layout": saved.capture, "commit_effect_layout": guarded(saved.replace, "undo"),
                      "commit_effect_insertion": guarded(saved.insert, "apply")}
        session = ReferencePluginSession(
            "native-insert", {"vst": vst}, lambda _: True, lambda *_: True,
            capture_effect_insert_candidates=candidate_catalog,
            stage_effect_insert=stage, **writer,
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


def seed_saved_insert(store, layout, vst):
    from native_plugin_state_package import LIMITS, DeviceBinding, NativeState, build_package
    from ostf_sdk import ByteSequence
    from saved_effect_layout import SavedEffectLayout

    state = NativeState(vst.format, vst.plugin_id, vst.capture_state())
    package = build_package((state,), bindings=(DeviceBinding("vocal", "vst-gain"),))
    original = ByteSequence.capture(package, LIMITS.max_archive_bytes)
    assert store.replace("native-insert", None, original, "seed").revision == "1"
    saved = SavedEffectLayout(store, "native-insert", layout, "vocal", "vocal", {"vst": "vst-gain"})
    return saved, original


def check_saved(paths):
    from check_global_mix_batch_saved import SaveFaults
    from native_plugin_state_package import LIMITS, PRODUCTION
    from native_state_checkpoint import _store
    from ostf_sdk import inspect_edition_ostfp

    project = "native-insert"
    with TemporaryDirectory() as directory:
        db = Path(directory) / "native-effect-insert.sqlite"
        with closing(_store(db)) as store, closing(_store(db)) as peer:
            faults = SaveFaults(store)

            def seed(layout, vst):
                nonlocal original
                saved, original = seed_saved_insert(faults, layout, vst)
                return saved

            original = None
            natives = {}
            with native_insert_fixture(paths, fail_readback=lambda: False, confirm=lambda *_: True,
                                       save=seed, native_devices=natives) as fixture:
                client, _, layout, staged, discarded = fixture
                request = insertion_request().encode()
                assert natives["vst"]._send("process-pcm 1 0 0 0") == ["invalid"]
                assert natives["vst"]._send("process-pcm 2 0 0 0 0 0 0 0 0") == ["invalid"]
                starting = client.read_effect_chain("vocal", 1)["chain"]
                mono = [sample * 0.5 for sample in CHAIN_INPUT]
                assert render_reference_chain(starting, natives) == [mono]
                faults.fault = "before"
                assert client.apply_effect_insertion(request, request_id="insert") == {"status": "stale"}
                assert store.read(project).bytes.identify() == original.identify()
                assert discarded == staged and len(staged) == 1
                assert render_reference_chain(client.read_effect_chain("vocal", 1)["chain"], natives) == [mono]
                faults.fault = "after"
                result = client.apply_effect_insertion(request, request_id="insert")
                assert result["status"] == "applied" and result["revision"] == 2, result
                assert client.apply_effect_insertion(request, request_id="insert") == result
                key = result["instanceId"]
                inserted = client.read_effect_chain("vocal", 2)["chain"]
                stereo = [sample * 0.75 for sample in mono]
                assert render_reference_chain(inserted, natives) == [stereo, stereo]
                clap = natives[key]
                assert clap._send("process-pcm 1 0 0 0 0") == ["invalid"]
                assert clap.process_pcm([mono, mono[::-1]]) == [stereo, stereo[::-1]]
                checkpoint = peer.read(project)
                assert checkpoint.revision == "2"
                package = inspect_edition_ostfp(checkpoint.bytes.copy_bytes(), LIMITS)
                slots = package.inspect_production_device_chain("vocal")
                assert [slot.device_id for slot in slots] == ["vst-gain", key]
                with open_native(paths[2:], clap=True) as fresh:
                    configure_gain(fresh, 75)
                    assert slots[1].state_bytes.copy_bytes() == fresh.capture_state()
                reopened_db = Path(directory) / "reopened-wire.sqlite"
                with closing(_store(reopened_db)) as reopened:
                    assert reopened.replace(project, None, checkpoint.bytes, "seed").revision == "1"
                asyncio.run(check_reopened_mcp(paths, reopened_db, key))
                with closing(_store(reopened_db)) as reopened:
                    final = reopened.read(project)
                    assert final.revision == "3" and final.bytes == checkpoint.bytes
                member = f"assets/{key}-state.bin"
                with ZipFile(BytesIO(original.copy_bytes())) as before, ZipFile(BytesIO(checkpoint.bytes.copy_bytes())) as after:
                    assert set(after.namelist()) - set(before.namelist()) == {member}
                    for path in set(before.namelist()) - {"manifest.json", PRODUCTION}:
                        assert before.read(path) == after.read(path), path
                    changed = json.loads(after.read(PRODUCTION))
                    assert changed["channels"][0]["deviceIds"].pop() == key
                    assert changed["devices"].pop()["id"] == key
                    assert changed["assets"].pop()["uri"] == member
                    assert changed == json.loads(before.read(PRODUCTION))
                assert client.undo_effect_insertion(2, request_id="undo") == {"status": "applied", "revision": 3}
                restored = peer.read(project)
                assert restored.revision == "3" and restored.bytes.copy_bytes() == original.copy_bytes()
                assert client.read_effect_chain("vocal", 3)["chain"]["effects"][0]["instanceId"] == layout["instances"][0]["instanceId"]
                assert render_reference_chain(client.read_effect_chain("vocal", 3)["chain"], natives) == [mono]
                assert client.read_catalog(key) is None and discarded == staged
                faults.fault = None
                assert peer.replace(project, restored.revision, checkpoint.bytes, "peer").revision == "4"
                retry = json.loads(request)
                retry["input"]["projectRevision"] = 3
                conflict = client.apply_effect_insertion(json.dumps(retry).encode())
                assert conflict == {"status": "stale"}, conflict
                assert store.read(project).bytes.identify() == checkpoint.bytes.identify()
                assert len(staged) == 3 and discarded == staged
    print("Native effect insert save: processed PCM, state binding, reply recovery, exact ZIP Undo and competing writer verified")


async def serve_reopened_mcp(paths, database):
    from native_plugin_state_package import LIMITS
    from native_state_checkpoint import _store
    from ostf_sdk import inspect_edition_ostfp
    from parameter_mcp import serve_parameter_mcp
    from saved_effect_layout import SavedEffectLayout

    with closing(_store(database)) as store, ExitStack() as leases:
        checkpoint = store.read("native-insert")
        package = inspect_edition_ostfp(checkpoint.bytes.copy_bytes(), LIMITS)
        slots = package.inspect_production_device_chain("vocal")
        vst = leases.enter_context(open_native(paths[:2], clap=False))
        # The local fixture allowlist appoints the factory by exact identity. The package supplies no module path.
        expected_plugins = [("vst3", vst.plugin_id), ("clap", CLAP_GAIN)]
        if len(slots) != 2 or any(
            slot.role != "effect" or slot.state_bytes is None or slot.plugin is None
            or (slot.plugin["format"], slot.plugin["pluginId"]) != expected
            for slot, expected in zip(slots, expected_plugins, strict=True)
        ):
            raise ValueError("Saved chain contains an unapproved or unbound effect")
        assert slots[0].device_id == "vst-gain"
        key = slots[1].device_id
        clap = leases.enter_context(open_native(paths[2:], clap=True))
        assert clap.snapshot()["parameters"][0]["value"] == 100
        backends = {"vst": vst, key: clap}
        layout = insert_effect_layout(initial_layout(), {"trackId": "vocal", "effectIndex": 1}, key)
        saved = SavedEffectLayout.reopen(
            store, "native-insert", layout, "vocal", "vocal", {"vst": "vst-gain", key: key}, backends,
        )
        assert clap.capture_state() == slots[1].state_bytes.copy_bytes()

        def stage(_, review):
            lease = leases.enter_context(ExitStack())
            assert review["plugin"]["pluginId"] == CLAP_GAIN
            return StagedEffect(lease.enter_context(open_native(paths[2:], clap=True)), lease.close)

        session = ReferencePluginSession(
            "native-reopen", backends, lambda _: True, lambda *_: True, capture_inventory_layout=saved.capture,
            commit_effect_layout=saved.replace, commit_effect_insertion=saved.insert,
            capture_effect_insert_candidates=candidate_catalog, stage_effect_insert=stage,
            inspect_effect_removal=saved.inspect_removal, commit_effect_removal=saved.remove,
            restore_effect_removal=saved.restore_removed_effect,
        )
        approvals = []

        def confirm(action, track, _):
            approvals.append((action, track))
            return len(approvals) > 1

        client = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, confirm,
            allows_inventory_track=lambda _: True, allows_effect_insert=lambda *_: True, allows_effect_remove=lambda *_: True,
        )
        chain = client.read_effect_chain("vocal", 1)["chain"]
        processed = [sample * 0.5 * 0.75 for sample in CHAIN_INPUT]
        assert render_reference_chain(chain, backends) == [processed, processed]
        await serve_parameter_mcp(client)
        assert approvals == [("remove-effect", "vocal"), ("remove-effect", "vocal"), ("undo-effect-remove", "vocal")]


async def check_reopened_mcp(paths, database, instance_id):
    from check_parameter_mcp_saved import connect
    from native_plugin_state_package import LIMITS, PRODUCTION
    from native_state_checkpoint import _store
    from ostf_sdk import inspect_edition_ostfp

    with closing(_store(database)) as store:
        before = inspect_edition_ostfp(store.read("native-insert").bytes.copy_bytes(), LIMITS)
    resource_id = f"{instance_id}-state"
    prior_state = before.resolve_resource(PRODUCTION, "productionAsset", resource_id)
    process = await asyncio.create_subprocess_exec(
        sys.executable, str(Path(__file__).resolve()), "--serve-reopened-mcp", str(database), *paths,
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
    )
    try:
        call, _ = await connect(process, database.parent)
        chain = (await call("read_effect_chain", trackId="vocal", projectRevision=1))["chain"]
        assert [effect["instanceId"] for effect in chain["effects"]] == ["vst", instance_id]
        catalog = (await call("read_catalog", instanceId=instance_id))["catalog"]
        assert catalog["parameters"][0]["value"] == 75
        removal = json.dumps({"revision": 1, "operation": "remove-effect", "target": "effect-chain",
                              "input": {"projectId": chain["projectId"], "projectRevision": 1, "trackId": "vocal",
                                        "instanceId": instance_id, "before": ["vst", instance_id]}})
        assert await call("preview_effect_remove", proposal=removal) == {
            "status": "checked", "trackId": "vocal", "projectRevision": 1,
            "instanceId": instance_id, "before": ["vst", instance_id], "after": ["vst"],
        }
        assert await call("read_effect_insert_receipt", requestId="insert") == {"status": "not-found"}
        assert await call("undo_effect_insert", projectRevision=1, requestId="old-undo") == {"status": "no-undo"}
        assert await call("preview_effect_insert", proposal=insertion_request()) == {"status": "wrong-target"}
        args = {"proposal": removal, "requestId": "remove"}
        assert await call("apply_effect_remove", **args) == {"status": "confirmation-declined"}
        assert await call("read_effect_remove_receipt", requestId="remove") == {"status": "not-found"}
        applied = {"status": "applied", "revision": 2, "instanceId": instance_id}
        assert await call("apply_effect_remove", **args) == applied
        assert await call("apply_effect_remove", **args) == applied
        assert await call("read_effect_remove_receipt", requestId="remove") == applied
        assert await call("apply_effect_remove", proposal=removal + " ", requestId="remove") == {
            "status": "request-id-conflict",
        }
        with closing(_store(database)) as store:
            saved = store.read("native-insert")
            assert saved.revision == "2"
            removed = inspect_edition_ostfp(saved.bytes.copy_bytes(), LIMITS)
        assert removed.resolve_resource(PRODUCTION, "productionAsset", resource_id) == prior_state
        # Give a fresh host only the VST3 factory. The retained CLAP asset cannot supply a module.
        probe = await asyncio.create_subprocess_exec(
            sys.executable, str(Path(__file__).resolve()), "--reopen-after-removal", str(database), *paths[:2],
        )
        try:
            assert await asyncio.wait_for(probe.wait(), timeout=10) == 0
        finally:
            if probe.returncode is None:
                probe.kill()
                await probe.wait()
        undone = {"status": "applied", "revision": 3}
        assert await call("undo_effect_remove", projectRevision=2, requestId="undo-remove") == undone
        assert await call("undo_effect_remove", projectRevision=2, requestId="undo-remove") == undone
        assert await call("read_effect_remove_receipt", requestId="undo-remove") == undone
        assert (await call("read_catalog", instanceId=instance_id))["catalog"]["parameters"][0]["value"] == 75
        assert await call("apply_effect_remove", **args) == applied
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()
    print("Fresh MCP host restored chain and gain, then removed and undid once with scoped receipt replays")


def check_reopen_after_removal(paths, database):
    from native_plugin_state_package import LIMITS
    from native_state_checkpoint import _store
    from ostf_sdk import inspect_edition_ostfp
    from saved_effect_layout import SavedEffectLayout

    with closing(_store(database)) as store, open_native(paths, clap=False) as vst:
        active = store.read("native-insert")
        assert active.revision == "2"
        package = inspect_edition_ostfp(active.bytes.copy_bytes(), LIMITS)
        slots = package.inspect_production_device_chain("vocal")
        assert [slot.device_id for slot in slots] == ["vst-gain"]
        assert vst.capture_state() != slots[0].state_bytes.copy_bytes()
        backends = {"vst": vst}
        saved = SavedEffectLayout.reopen(
            store, "native-insert", initial_layout(), "vocal", "vocal", {"vst": "vst-gain"}, backends,
        )
        session = ReferencePluginSession(
            "native-reopen-after-remove", backends, lambda _: True, lambda *_: True,
            capture_inventory_layout=saved.capture,
        )
        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: False,
                                          allows_inventory_track=lambda _: True)
        try:
            assert [device["instanceId"] for device in client.list_instances()] == ["vst"]
            assert vst.capture_state() == slots[0].state_bytes.copy_bytes()
            assert client.read_catalog("vst")["parameters"][0]["value"] == 50
            chain = client.read_effect_chain("vocal", 1)["chain"]
            assert render_reference_chain(chain, backends) == [[sample * 0.5 for sample in CHAIN_INPUT]]
            assert store.read("native-insert") == active
        finally:
            client.close()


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
    if len(sys.argv) == 7 and sys.argv[1] == "--serve-reopened-mcp":
        asyncio.run(serve_reopened_mcp(sys.argv[3:], Path(sys.argv[2])))
    elif len(sys.argv) == 5 and sys.argv[1] == "--reopen-after-removal":
        check_reopen_after_removal(sys.argv[3:], Path(sys.argv[2]))
    elif len(sys.argv) == 6 and sys.argv[1] == "--serve-mcp":
        asyncio.run(serve_mcp(sys.argv[2:]))
    elif len(sys.argv) == 6 and sys.argv[1] == "--mcp":
        asyncio.run(check_mcp(sys.argv[2:]))
    elif len(sys.argv) == 6 and sys.argv[1] == "--saved":
        check_saved(sys.argv[2:])
    elif len(sys.argv) == 5:
        check(sys.argv[1:])
    else:
        raise SystemExit("Usage: check_native_effect_insert.py [--mcp | --saved] VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
