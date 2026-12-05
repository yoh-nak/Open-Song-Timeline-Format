"""Verify a typed edit and Undo from native audio through saved OSTFP and Project Sync."""

from argparse import ArgumentParser
from contextlib import closing
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from check_native_parameter import open_native, require
from native_parameter_sync import _views
from native_plugin_state_package import LIMITS, NativeState, build_package, read_states
from native_state_checkpoint import PROJECT, _prepare, _restart_undo, _stage, _store, _write_from_node
from ostf_sdk import ByteSequence, ProjectSyncClient, ProjectSyncHost, encode_draft_tool_proposal_request
from parameter_attachment import ParameterAttachment
from plugin_parameter_host import TARGET, TYPED_OPERATION, ReferenceParameterHost
from saved_parameter_backend import SavedParameterBackend


def witness(state):
    return f"{state.format}:{state.plugin_id}:{state.receipt()['sha256']}"


def check_saved_edit(native, database, initial, rival_state):
    archive = build_package(initial)
    observed = {witness(state): 25 for state in initial}
    sync = ProjectSyncHost("saved-gain", _views(archive, observed))
    with closing(_store(database)) as store:
        original = ByteSequence.capture(archive, LIMITS.max_archive_bytes)
        require(store.replace(PROJECT, None, original, "seed").revision == "1", "seed revision differs")
        backend = SavedParameterBackend(
            native, store, sync, lambda data, state, value: _views(data, {**observed, witness(state): value}),
        )
        host = ReferenceParameterHost("saved-gain", "device", backend, lambda access, key: key == native.parameter_id)
        editor = ParameterAttachment(sync, host, "all", lambda access, key: True)
        watcher = ProjectSyncClient(sync.subscribe("all"))
        capabilities = {"revisions": [1], "operations": [
            {"operation": TYPED_OPERATION, "target": TARGET, "requiredHostFeatures": []},
        ]}
        fields = {
            "projectId": "saved-gain", "instanceId": "device", "parameterId": native.parameter_id,
            "projectRevision": 1, "catalogRevision": 1, "before": 25, "after": 50, "unit": "percent",
        }

        def wire(**changes):
            return encode_draft_tool_proposal_request(
                capabilities, capabilities, TARGET, set(), TYPED_OPERATION,
                json.dumps({**fields, **changes}, separators=(",", ":")).encode(),
            )

        def no_notice(revision):
            require(store.read(PROJECT).revision == str(revision)
                    and sync.notice(watcher.snapshot.subscription_id, revision) is None,
                    "an uncommitted request published a change")

        def refresh(revision, expected):
            previous = watcher.snapshot
            notice = sync.notice(previous.subscription_id, previous.project_revision)
            require(notice is not None and notice["projectRevision"] == revision and watcher.notify(notice),
                    "watcher did not receive the committed revision")
            request = watcher.read_request()
            require(watcher.accept(sync.read(request["subscriptionId"], request["projectRevision"])),
                    "watcher did not accept the saved view")
            require(json.loads(watcher.snapshot.view.copy_bytes())["devices"] == [
                {"format": state.format, "gainPercent": expected if state.format == native.format else 25}
                for state in initial
            ], "watcher observed the wrong saved gains")

        require(editor.proposal(wire()) == {"status": "checked"}, "valid preview was rejected")
        require(editor.proposal(wire(unit="ratio"), True) == {"status": "invalid-value"}, "wrong unit was accepted")
        no_notice(1)
        request = wire()
        applied = editor.proposal(request, True, request_id="gain")
        require(applied == {"status": "applied", "revision": 2, "value": 50}, "live Apply did not commit")
        committed = store.read(PROJECT)
        require(committed.revision == "2" and native.snapshot()["parameters"][0]["value"] == 50
                and read_states(committed.bytes.copy_bytes()) == tuple(
                    NativeState(state.format, state.plugin_id, native.capture_state()) if state.format == native.format
                    else state for state in initial
                ), "committed package differs from the native state or changed the other device")
        refresh(2, 50)
        require(editor.proposal(request, True, request_id="gain") == applied, "replay lost the receipt")
        require(editor.proposal(request, True) == {"status": "stale"}, "previous revision could still write")
        no_notice(2)
        require(host.undo(True) == {"status": "applied", "revision": 3, "value": 25}, "live Undo did not commit")
        require(store.read(PROJECT).bytes.copy_bytes() == archive
                and native.snapshot()["parameters"][0]["value"] == 25, "Undo did not restore the ZIP and native gain")
        refresh(3, 25)
        require(editor.proposal(request, True, request_id="gain") == applied, "Undo lost the historical Apply receipt")
        no_notice(3)

        base = store.read(PROJECT)
        winner = _stage(base, rival_state)
        old_native_state = native.capture_state()
        prior_writes = len(native.applications)

        def prepare_with_competing_save(storage, checkpoint, candidate, operation):
            _prepare(storage, checkpoint, candidate, operation)
            require(native.snapshot()["parameters"][0]["value"] == 50,
                    "the losing edit did not reach native staging before the competing save")
            competing = _write_from_node(database.parent, database, base.revision, winner,
                                         f"other-{native.format}")
            require(competing == {"state": "saved", "revision": "4"}, "competing process did not commit")

        later = wire(projectRevision=3)
        with patch("saved_parameter_backend._prepare", side_effect=prepare_with_competing_save):
            require(editor.proposal(later, True, request_id="losing") == {"status": "stale"},
                    "the losing typed edit did not report the checkpoint conflict")
        current = store.read(PROJECT)
        require(current.revision == "4" and current.bytes.copy_bytes() == winner.copy_bytes(),
                "rejected typed edit changed the competing checkpoint")
        require(native.snapshot()["parameters"][0]["value"] == 25 and native.capture_state() == old_native_state,
                "the losing typed edit did not restore its live device")
        require(host.undo(True) == {"status": "no-undo"}
                and _restart_undo(database, f"typed:{native.format}:3") == {"state": "uncommitted"},
                "the losing typed edit created an active Undo")
        require(editor.proposal(later, True, request_id="losing") == {"status": "stale"}
                and native.applications[prior_writes:] == [50], "retry wrote again or created an Apply receipt")
        require(sync.project_revision == 3 and sync.notice(watcher.snapshot.subscription_id, 3) is None,
                "the losing edit published a Project Sync notice")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("vst3_host")
    parser.add_argument("vst3_module")
    parser.add_argument("clap_host")
    parser.add_argument("clap_module")
    args = parser.parse_args()
    with (TemporaryDirectory(prefix="ostf-typed-save-") as directory,
          open_native((args.vst3_host, args.vst3_module), clap=False) as vst3,
          open_native((args.clap_host, args.clap_module), clap=True) as clap):
        devices = (vst3, clap)
        for device in devices:
            before = device.snapshot()["parameters"][0]["value"]
            require(device.compare_and_set(1, device.parameter_id, before, 25)["status"] == "applied",
                    "could not seed the 25 percent native gain")
        initial = tuple(NativeState(device.format, device.plugin_id, device.capture_state()) for device in devices)
        changed = []
        for device, original in zip(devices, initial):
            require(device.compare_and_set(1, device.parameter_id, 25, 50)["status"] == "applied",
                    "could not capture the competing device edit")
            changed.append(NativeState(device.format, device.plugin_id, device.capture_state()))
            require(device.restore_state(original.data), "could not restore the baseline after capture")
        for device, competing in zip(devices, reversed(changed)):
            check_saved_edit(device, Path(directory) / f"typed-{device.format}.sqlite", initial, competing)
            print(f"{device.format}: saved Apply and exact Undo published revisions 2 and 3 only.")
            print(f"{device.format}: competing save won without a notice or Undo for the losing edit.")


if __name__ == "__main__":
    main()
