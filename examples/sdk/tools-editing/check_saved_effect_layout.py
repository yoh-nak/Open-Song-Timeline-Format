"""Save and Undo an effect reorder with native state assets intact."""

from contextlib import closing
from io import BytesIO
import json
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from check_global_mix_batch_saved import SaveFaults
from check_global_mix_batch_transport import PROJECT
from check_native_parameter import open_native
from check_parameter_pipe import prepare_native_inventory_capture
from effect_chain_remove import remove_effect_layout
from native_plugin_state_package import LIMITS, PRODUCTION, DeviceBinding, NativeState, build_package
from native_state_checkpoint import _store
from ostf_sdk import ByteSequence, inspect_edition_ostfp
from parameter_pipe import dispatch_parameter_frame
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from saved_effect_layout import SavedEffectLayout

EFFECT_BINDINGS = {"vocal": "vst3-gain", "bass": "clap-gain"}


def assert_preserved(original, edited):
    with ZipFile(BytesIO(original)) as before, ZipFile(BytesIO(edited)) as after:
        assert set(before.namelist()) == set(after.namelist())
        for member in set(before.namelist()) - {"manifest.json", PRODUCTION}:
            assert before.read(member) == after.read(member), member
        baseline = json.loads(before.read(PRODUCTION))
        updated = json.loads(after.read(PRODUCTION))
        assert updated["channels"][0]["deviceIds"] == ["clap-gain", "vst3-gain"]
        updated["channels"][0]["deviceIds"].reverse()
        assert baseline == updated
        before_manifest = json.loads(before.read("manifest.json"))
        after_manifest = json.loads(after.read("manifest.json"))
        assert after_manifest["documents"][0]["sha256"] != before_manifest["documents"][0]["sha256"]
        after_manifest["documents"][0]["sha256"] = before_manifest["documents"][0]["sha256"]
        assert before_manifest == after_manifest


def saved_layout_fixture(store, backends, **package_options):
    states = tuple(NativeState(device.format, device.plugin_id, device.capture_state()) for device in backends.values())
    bindings = tuple(DeviceBinding("vocal", f"{state.format}-gain") for state in states)
    original = ByteSequence.capture(build_package(states, bindings=bindings, **package_options), LIMITS.max_archive_bytes)
    assert store.replace(PROJECT, None, original, "seed").revision == "1"
    return SavedEffectLayout(store, PROJECT, effect_layout(backends), "vocal", "vocal", EFFECT_BINDINGS), original, states


def effect_layout(backends):
    layout = prepare_native_inventory_capture(backends)()
    for row in layout["instances"]:
        row.update(trackId="vocal", position=0 if row["instanceId"] == "vocal" else 1)
    return layout


def effect_client(backends, saved, commit=None, *, project_id=PROJECT, removal=None, confirm=None, removal_grant=None):
    writers = {} if removal is None else {"commit_effect_removal": removal,
                                         "restore_effect_removal": saved.restore_removed_effect}
    session = ReferencePluginSession(
        project_id, backends, lambda _: True, lambda _, access, _parameter: access == "read",
        capture_inventory_layout=saved.capture, commit_effect_layout=saved.replace if commit is None else commit,
        inspect_effect_removal=saved.inspect_removal, **writers,
    )
    client = ReferenceParameterClient(
        session, lambda _: True, lambda _, access, _parameter: access == "read", confirm or (lambda *_: True),
        allows_inventory_track=lambda _: True, allows_effect_reorder=lambda track: track == "vocal",
        allows_effect_remove=removal_grant or (lambda track, _: track == "vocal"),
    )
    return session, client


def proposal(revision, *, project_id=PROJECT, before=("vocal", "bass")):
    return json.dumps({
        "revision": 1, "operation": "reorder-effect-chain", "target": "effect-chain",
        "input": {"projectId": project_id, "projectRevision": revision, "trackId": "vocal",
                  "before": list(before), "after": list(reversed(before))},
    }).encode()


def check(paths, database, journal):
    with closing(sqlite3.connect(database)) as connection:
        assert connection.execute(f"PRAGMA journal_mode={journal}").fetchone() == (journal,)
    with (open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass,
          closing(_store(database)) as store, closing(_store(database)) as peer):
        backends = {"vocal": vocal, "bass": bass}
        faults = SaveFaults(store)
        saved, original, states = saved_layout_fixture(faults, backends)
        session, client = effect_client(backends, saved)
        try:
            faults.fault = "before"
            assert client.apply_effect_chain(proposal(1), request_id="apply") == {"status": "stale"}
            assert client.read_effect_chain_receipt("apply") == {"status": "not-found"}
            assert store.read(PROJECT).bytes.identify() == original.identify()
            assert session.catalog("vocal")["projectRevision"] == 1

            faults.fault = "after"
            assert client.apply_effect_chain(proposal(1), request_id="apply") == {"status": "applied", "revision": 2}
            committed = peer.read(PROJECT)
            assert committed.revision == "2"
            assert_preserved(original.copy_bytes(), committed.bytes.copy_bytes())
            reopened = inspect_edition_ostfp(committed.bytes.copy_bytes(), LIMITS)
            slots = reopened.inspect_production_device_chain("vocal")
            assert [slot.device_id for slot in slots] == ["clap-gain", "vst3-gain"]
            assert [slot.state_bytes.copy_bytes() for slot in slots] == [states[1].data, states[0].data]

            assert client.undo_effect_chain(2, request_id="undo") == {"status": "applied", "revision": 3}
            assert client.undo_effect_chain(2, request_id="undo") == {"status": "applied", "revision": 3}
            restored = peer.read(PROJECT)
            assert restored.revision == "3" and restored.bytes.copy_bytes() == original.copy_bytes()
            assert peer.replace(PROJECT, "3", committed.bytes, "other-host").revision == "4"
            faults.fault = None
            assert client.apply_effect_chain(proposal(3), request_id="conflict") == {"status": "stale"}
            assert client.read_effect_chain_receipt("conflict") == {"status": "not-found"}
            assert session.catalog("vocal")["projectRevision"] == 3
            assert peer.read(PROJECT).bytes.copy_bytes() == committed.bytes.copy_bytes()
            assert all(device.capture_state() == state.data for device, state in zip(backends.values(), states, strict=True))
        finally:
            client.close()
    print(f"{journal}: saved effect order and exact Undo; state assets, routing and competing archive preserved")


def removal_request(instance, **options):
    fields = {"projectId": PROJECT, "projectRevision": 1, "trackId": "vocal",
              "before": ["vocal", "bass"], "instanceId": instance}
    return json.dumps({"revision": 1, "operation": "remove-effect", "target": "effect-chain",
                       "input": fields | options}).encode()


def check_removal(paths, database):
    request = removal_request
    sidechain = {"id": "detector-input", "sourceChannelId": "key-track", "targetDeviceId": "vst3-gain",
                 "targetPortId": "vst3-input.1", "tapPoint": "preFader", "followMute": False,
                 "gainDb": 0, "enabled": False}
    with (open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass,
          closing(_store(database)) as store, closing(_store(database)) as peer):
        backends = {"vocal": vocal, "bass": bass}
        parameter_id = vocal.snapshot()["parameters"][0]["id"]
        lane = {"id": "vocal-automation",
                "target": {"kind": "device", "deviceId": "vst3-gain", "parameterId": parameter_id},
                "valueType": "number", "interpolation": "step", "points": [{"atTick": 0, "value": 0.5}]}
        faults = SaveFaults(store)
        saved, original, states = saved_layout_fixture(faults, backends, automation=[lane], sidechain=sidechain)
        session, client = effect_client(backends, saved)
        hidden = ReferenceParameterClient(
            session, lambda key: key == "vocal", lambda *_: True, lambda *_: True,
            allows_inventory_track=lambda _: True, allows_effect_remove=lambda *_: True,
        )
        try:
            assert client.preview_effect_removal(request("vocal")) == {
                "status": "blocked", "dependencyKinds": ["automation", "sidechain"],
            }
            frame = json.dumps({"method": "preview-effect-remove", "proposal": request("vocal").decode()}).encode() + b"\n"
            assert dispatch_parameter_frame(client, frame) == {
                "status": "blocked", "dependencyKinds": ["automation", "sidechain"],
            }
            assert dispatch_parameter_frame(hidden, frame) == {"status": "denied"}
            assert dispatch_parameter_frame(object(), frame) == {"status": "invalid-request"}
            assert client.preview_effect_removal(request("bass")) == {
                "status": "checked", "projectRevision": 1, "trackId": "vocal",
                "instanceId": "bass", "before": ["vocal", "bass"], "after": ["vocal"],
            }
            assert hidden.preview_effect_removal(request("vocal")) == {"status": "denied"}
            assert client.preview_effect_removal(request("bass", projectRevision=2)) == {"status": "stale"}
            assert client.preview_effect_removal(request("bass", before=["bass", "vocal"])) == {"status": "stale"}
            assert client.preview_effect_removal(request("bass", before=["vocal"])) == {"status": "invalid-proposal"}
            assert client.preview_effect_removal(b"{}") == {"status": "invalid-proposal"}
            current = store.read(PROJECT)
            assert current.revision == "1" and current.bytes.copy_bytes() == original.copy_bytes()
            layout = saved.capture()
            remaining = remove_effect_layout(layout, "vocal", "bass")
            without_vst = remove_effect_layout(layout, "vocal", "vocal")

            def must_not_write():
                raise AssertionError("The save guard should never run for an invalid stage")

            assert not saved.remove(layout, without_vst, must_not_write, "vocal")
            assert not saved.remove(layout, without_vst, must_not_write, "bass")
            faults.fault = "before"
            assert not saved.remove(layout, remaining, lambda: None, "bass")
            assert saved.capture() == layout and peer.read(PROJECT) == current
            faults.fault = "after"
            assert saved.remove(layout, remaining, lambda: None, "bass")
            assert saved.capture() == remaining
            committed = peer.read(PROJECT)
            assert committed.revision == "2"
            package = inspect_edition_ostfp(committed.bytes.copy_bytes(), LIMITS)
            slots = package.inspect_production_device_chain("vocal")
            assert [slot.device_id for slot in slots] == ["vst3-gain"]
            with ZipFile(BytesIO(original.copy_bytes())) as before, ZipFile(BytesIO(committed.bytes.copy_bytes())) as after:
                assert set(before.namelist()) == set(after.namelist())
                for member in set(before.namelist()) - {"manifest.json", PRODUCTION}:
                    assert before.read(member) == after.read(member), member
                production = json.loads(before.read(PRODUCTION))
                assert production["channels"][0]["deviceIds"].pop() == "clap-gain"
                assert production["devices"].pop()["id"] == "clap-gain"
                assert production == json.loads(after.read(PRODUCTION))
                manifest = json.loads(before.read("manifest.json"))
                updated_manifest = json.loads(after.read("manifest.json"))
                manifest["documents"][0]["sha256"] = updated_manifest["documents"][0]["sha256"]
                assert manifest == updated_manifest

            assert not saved.restore_removed_effect(remaining, layout, must_not_write, "vocal")
            assert not saved.replace(remaining, layout, must_not_write)
            assert saved.restore_removed_effect(remaining, layout, lambda: None, "bass")
            restored = peer.read(PROJECT)
            assert restored.revision == "3" and restored.bytes.copy_bytes() == original.copy_bytes()
            assert saved.capture() == layout
            faults.fault = None
            assert peer.replace(PROJECT, "3", original, "peer").revision == "4"
            assert not saved.remove(layout, remaining, lambda: None, "bass")
            assert client.preview_effect_removal(request("vocal")) == {"status": "stale"}
            assert peer.read(PROJECT).revision == "4" and saved.capture() == layout
            assert all(device.capture_state() == state.data for device, state in zip(backends.values(), states, strict=True))

            single = ByteSequence.capture(
                build_package((states[1],), bindings=(DeviceBinding("vocal", "clap-gain"),)), LIMITS.max_archive_bytes,
            )
            assert store.replace("single-effect", None, single, "seed").revision == "1"
            one = SavedEffectLayout(store, "single-effect", without_vst, "vocal", "vocal", {"bass": "clap-gain"})
            empty = remove_effect_layout(without_vst, "vocal", "bass")
            assert one.remove(without_vst, empty, lambda: None, "bass")
            archive = peer.read("single-effect").bytes.copy_bytes()
            assert inspect_edition_ostfp(archive, LIMITS).inspect_production_device_chain("vocal") == ()
            assert one.restore_removed_effect(empty, without_vst, lambda: None, "bass")
            assert peer.read("single-effect").bytes.copy_bytes() == single.copy_bytes()
        finally:
            hidden.close()
            client.close()
    print("Saved effect removal: blocked dependencies, conditional save, retained assets and exact Undo verified")


def check_host_removal(paths, database):
    with (open_native(paths[:2], clap=False) as vocal, open_native(paths[2:], clap=True) as bass,
          closing(_store(database)) as store):
        backends = {"vocal": vocal, "bass": bass}
        saved, original, states = saved_layout_fixture(store, backends)
        permitted = True
        approval = False
        revoke_on_write = False

        def remove(expected, candidate, guard, key):
            def verify_grant():
                nonlocal permitted
                if revoke_on_write:
                    permitted = False
                guard()

            return saved.remove(expected, candidate, verify_grant, key)

        session, client = effect_client(backends, saved, removal=remove, confirm=lambda *_: approval,
                                        removal_grant=lambda *_: permitted)
        peer = ReferenceParameterClient(
            session, lambda _: True, lambda *_: True, lambda *_: True,
            allows_inventory_track=lambda _: True, allows_effect_remove=lambda *_: True,
        )
        initial = saved.capture()
        sync = session.enable_project_sync(
            lambda: {"all": ByteSequence.capture(json.dumps(saved.capture()).encode(), 65536)}
        )
        subscription = sync.subscribe("all").subscription_id
        request = removal_request("bass")
        try:
            assert client.apply_effect_removal(request) == {"status": "confirmation-declined"}
            approval = True
            revoke_on_write = True
            assert client.apply_effect_removal(request) == {"status": "denied"}
            assert store.read(PROJECT).revision == "1" and saved.capture() == initial
            assert sync.notice(subscription, 1) is None and peer.read_catalog("bass") is not None
            permitted = True
            revoke_on_write = False
            frame = json.dumps({"method": "apply-effect-remove", "proposal": request.decode(), "requestId": "remove"})
            applied = {"status": "applied", "revision": 2, "instanceId": "bass"}
            assert dispatch_parameter_frame(client, frame.encode() + b"\n") == applied
            assert dispatch_parameter_frame(client, frame.encode() + b"\n") == applied
            assert client.apply_effect_removal(request) == {"status": "stale"}
            assert sync.notice(subscription, 1)["projectRevision"] == 2
            assert peer.read_catalog("bass") is None and client.read_catalog("bass") is None
            assert peer.undo_effect_removal(2) == {"status": "no-undo"}
            assert peer.read_effect_removal_receipt("remove") == {"status": "not-found"}
            permitted = False
            assert client.read_effect_removal_receipt("remove") == {"status": "denied"}
            assert client.undo_effect_removal(2) == {"status": "denied"}
            permitted = True
            approval = False
            assert client.undo_effect_removal(2) == {"status": "confirmation-declined"}
            approval = True
            assert client.undo_effect_removal(2) == {"status": "applied", "revision": 3}
            assert client.undo_effect_removal(2) == {"status": "no-undo"}
            assert sync.notice(subscription, 2)["projectRevision"] == 3
            assert peer.read_catalog("bass")["projectRevision"] == 3
            assert client.read_catalog("bass") == peer.read_catalog("bass")
            assert store.read(PROJECT).bytes.copy_bytes() == original.copy_bytes()
            assert saved.capture() == initial
            assert all(device.capture_state() == state.data for device, state in zip(backends.values(), states, strict=True))
        finally:
            peer.close()
            client.close()
    print("Host removal: approval, commit-time authorization, scoped Undo, sync and native state verified")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("Usage: check_saved_effect_layout.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE")
    with TemporaryDirectory() as directory:
        for mode in ("delete", "wal"):
            check(sys.argv[1:], Path(directory) / f"chain-{mode}.sqlite", mode)
        check_removal(sys.argv[1:], Path(directory) / "removal.sqlite")
        check_host_removal(sys.argv[1:], Path(directory) / "host-removal.sqlite")
