"""Verify a typed edit and Undo from native audio through saved OSTFP and Project Sync."""

from argparse import ArgumentParser
from contextlib import closing
from dataclasses import replace
import json
from io import BytesIO
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

from check_native_parameter import open_native, require
from native_parameter_sync import _views
from native_plugin_state_package import (
    DeviceBinding, LIMITS, SOURCE_WAV, NativeState, build_package, fixture_binding, read_bound_states, read_states,
)
from native_state_checkpoint import PROJECT, _prepare, _restart_undo, _stage, _store, _write_from_node
from ostf_sdk import ByteSequence, ProjectSyncClient, ProjectSyncHost, SdkError, encode_draft_tool_proposal_request
from parameter_attachment import ParameterAttachment, PluginSessionAttachment
from plugin_parameter_host import TARGET, TYPED_OPERATION, ReferenceParameterHost
from saved_parameter_backend import SavedParameterBackend, open_saved_plugin_session


def witness(state):
    return f"{state.format}:{state.plugin_id}:{state.receipt()['sha256']}"


def check_saved_edit(native, database, initial, rival_state, winning_device, native_paths, sync_probe):
    archive = build_package(initial)
    observed = {witness(state): 25 for state in initial}
    instance_id = "saved-gain"
    sync = ProjectSyncHost(instance_id, _views(archive, observed))
    observed[witness(rival_state)] = 50
    with closing(_store(database)) as store:
        original = ByteSequence.capture(archive, LIMITS.max_archive_bytes)
        require(store.replace(PROJECT, None, original, "seed").revision == "1", "seed revision differs")
        def project_views(data, state, value):
            observed[witness(state)] = value
            return _views(data, observed)

        backend = SavedParameterBackend(native, store, sync, project_views)
        host = ReferenceParameterHost("saved-gain", "device", backend, lambda access, key: key == native.parameter_id)
        editor = ParameterAttachment(sync, host, "all", lambda access, key: True)
        watcher = ProjectSyncClient(sync.subscribe("all"))
        trace_directory = database.with_suffix("")
        trace_directory.mkdir()
        steps, expected_trace, python_views = [], [], []

        def record(stage, event):
            checkpoint = store.read(PROJECT)
            snapshot = watcher.snapshot
            path = trace_directory / f"{stage}.ostfp"
            path.write_bytes(checkpoint.bytes.copy_bytes())
            entry = {"stage": stage, "instanceId": instance_id, "storageRevision": checkpoint.revision}
            steps.append({**entry, "event": event, "path": str(path)})
            view = snapshot.view.copy_bytes()
            python_views.append(view)
            expected_trace.append({
                **entry, "identity": checkpoint.bytes.identify().as_dict(), "viewRevision": snapshot.project_revision,
                "notified": event == "publish", "view": json.loads(view),
            })

        record("open", "open")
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

        def no_notice(stage, revision):
            require(store.read(PROJECT).revision == str(revision)
                    and sync.notice(watcher.snapshot.subscription_id, revision) is None,
                    "an uncommitted request published a change")
            record(stage, "unchanged")

        def refresh(stage, revision, expected, other=25):
            previous = watcher.snapshot
            notice = sync.notice(previous.subscription_id, previous.project_revision)
            require(notice is not None and notice["projectRevision"] == revision and watcher.notify(notice),
                    "watcher did not receive the committed revision")
            request = watcher.read_request()
            require(watcher.accept(sync.read(request["subscriptionId"], request["projectRevision"])),
                    "watcher did not accept the saved view")
            require(json.loads(watcher.snapshot.view.copy_bytes())["devices"] == [
                {"format": state.format, "gainPercent": expected if state.format == native.format else other}
                for state in initial
            ], "watcher observed the wrong saved gains")
            record(stage, "publish")

        require(editor.proposal(wire()) == {"status": "checked"}, "valid preview was rejected")
        require(editor.proposal(wire(unit="ratio"), True) == {"status": "invalid-value"}, "wrong unit was accepted")
        no_notice("preview-and-denial", 1)
        replace_checkpoint = store.replace
        original_native = native.capture_state()
        starting_writes = len(native.applications)

        def interrupted_save(namespace, expected, candidate, operation=None):
            if namespace == PROJECT:
                raise TimeoutError("save request interrupted before commit")
            return replace_checkpoint(namespace, expected, candidate, operation)

        with patch.object(store, "replace", side_effect=interrupted_save):
            require(editor.proposal(wire(after=37.5), True, request_id="gain") == {"status": "save-failed"},
                    "a save without a receipt was reported as committed")
        require(native.capture_state() == original_native and host.undo(True) == {"status": "no-undo"},
                "interrupted save without a receipt retained an edit")
        no_notice("interrupted-apply", 1)

        def lost_save_response(namespace, expected, candidate, operation=None):
            saved = replace_checkpoint(namespace, expected, candidate, operation)
            if namespace == PROJECT:
                require(saved.state == "saved", "lost-response fixture did not commit")
                raise TimeoutError("SQLite committed but the caller lost the response")
            return saved

        request = wire()
        with (patch.object(store, "replace", side_effect=lost_save_response) as save,
              patch.object(store, "read_save_receipt", wraps=store.read_save_receipt) as lookup):
            applied = editor.proposal(request, True, request_id="gain")
            project_saves = [call.args for call in save.call_args_list if call.args[0] == PROJECT]
            require(len(project_saves) == 1 and lookup.call_count == 1 and lookup.call_args.args == project_saves[0],
                    "recovery must read the exact save receipt without retrying the write")
        require(applied == {"status": "applied", "revision": 2, "value": 50}, "live Apply did not commit")
        committed = store.read(PROJECT)
        require(committed.revision == "2" and native.snapshot()["parameters"][0]["value"] == 50
                and read_states(committed.bytes.copy_bytes()) == tuple(
                    NativeState(state.format, state.plugin_id, native.capture_state()) if state.format == native.format
                    else state for state in initial
                ), "committed package differs from the native state or changed the other device")
        refresh("apply", 2, 50)
        require(editor.proposal(request, True, request_id="gain") == applied, "replay lost the receipt")
        require(editor.proposal(request, True) == {"status": "stale"}, "previous revision could still write")
        require(native.applications[starting_writes:] == [37.5, 50],
                "recovering or replaying the saved receipt wrote to the device again")
        no_notice("apply-retry", 2)

        edited_native = native.capture_state()
        before_undo = len(native.applications)
        with patch.object(store, "replace", side_effect=interrupted_save):
            require(host.undo(True) == {"status": "save-failed"}, "interrupted Undo was reported as committed")
        require(native.capture_state() == edited_native, "pre-commit interruption lost the applied native state")
        no_notice("interrupted-undo", 2)
        with (patch.object(store, "replace", side_effect=lost_save_response) as save,
              patch.object(store, "read_save_receipt", wraps=store.read_save_receipt) as lookup):
            require(host.undo(True) == {"status": "applied", "revision": 3, "value": 25}, "live Undo did not commit")
            writes = [call.args for call in save.call_args_list if call.args[0] == PROJECT]
            require(len(writes) == 1, "recovering Undo retried the checkpoint write")
            recorded = lookup.call_args.args
            written = writes[0]
            require(recorded[:2] == written[:2] and recorded[2].identify() == written[2].identify()
                    and recorded[3] == written[3] and written[3].startswith("undo:"),
                    "Undo recovery did not read the exact saved receipt")
        require(_restart_undo(database, written[3].removeprefix("undo:")) == {
            "state": "already-saved", "revision": "3",
        }, "fresh process did not retrieve the original Undo revision")
        require(host.undo(True) == {"status": "no-undo"} and native.applications[before_undo:] == [25, 25],
                "recovering or replaying Undo wrote to the device again")
        require(store.read(PROJECT).bytes.copy_bytes() == archive
                and native.snapshot()["parameters"][0]["value"] == 25, "Undo did not restore the ZIP and native gain")
        refresh("undo", 3, 25)
        require(editor.proposal(request, True, request_id="gain") == applied, "Undo lost the historical Apply receipt")
        no_notice("undo-retry", 3)

        base = store.read(PROJECT)
        winner = _stage(replace(base, bytes=_stage(base, winning_device)), rival_state)
        old_native_state = native.capture_state()
        prior_writes = len(native.applications)

        losing_operations = []

        def prepare_with_competing_save(storage, checkpoint, candidate, operation):
            _prepare(storage, checkpoint, candidate, operation)
            losing_operations.append(operation)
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
                and _restart_undo(database, losing_operations[0]) == {"state": "uncommitted"},
                "the losing typed edit created an active Undo")
        require(editor.proposal(later, True, request_id="losing") == {"status": "stale"}
                and native.applications[prior_writes:] == [50], "retry wrote again or created an Apply receipt")
        require(sync.project_revision == 3 and sync.notice(watcher.snapshot.subscription_id, 3) is None,
                "the losing edit published a Project Sync notice")
        record("lost-race", "unchanged")
        require(host.reconcile_saved_checkpoint() == {"status": "reconciled", "revision": 4, "value": 37.5},
                "the host could not reload the competing checkpoint")
        require(native.capture_state() == winning_device.data, "reload restored the wrong native state bytes")
        refresh("reload-winner", 4, 37.5, 50)
        require(host.reconcile_saved_checkpoint() == {"status": "unchanged", "revision": 4}
                and editor.proposal(later, True, request_id="losing") == {"status": "stale"},
                "repeat reload emitted a change or made the losing request current")
        catalog = editor.catalog()
        require(catalog["projectRevision"] == 4 and catalog["parameters"][0]["value"] == 37.5,
                "the attached caller did not read the winning value and revision")
        require(editor.proposal(request, True, request_id="gain") == applied,
                "reload discarded the historical receipt or reapplied it")
        no_notice("reload-retry", 4)
        fresh = editor.proposal(wire(projectRevision=4, before=37.5, after=62.5), True, request_id="rebased")
        require(fresh == {"status": "applied", "revision": 5, "value": 62.5}, "fresh proposal failed after reload")
        refresh("rebased-apply", 5, 62.5, 50)
        require(host.undo(True) == {"status": "applied", "revision": 6, "value": 37.5}
                and store.read(PROJECT).bytes.copy_bytes() == winner.copy_bytes()
                and native.capture_state() == winning_device.data, "Undo did not restore the exact winning ZIP")
        refresh("rebased-undo", 6, 37.5, 50)
        before_superseded = len(native.applications)
        superseded = []

        def lost_response_after_later_save(namespace, expected, candidate, operation=None):
            saved = replace_checkpoint(namespace, expected, candidate, operation)
            if namespace == PROJECT:
                require(saved.state == "saved" and saved.revision == "7", "superseded Apply did not commit first")
                superseded.append((expected, candidate, operation))
                competing = _write_from_node(database.parent, database, saved.revision, original,
                                             f"superseded-{native.format}")
                require(competing == {"state": "saved", "revision": "8"}, "later independent save did not commit")
                raise TimeoutError("typed save response was lost after another writer superseded it")
            return saved

        latest_request = wire(projectRevision=6, before=37.5, after=62.5)
        with patch.object(store, "replace", side_effect=lost_response_after_later_save):
            require(editor.proposal(latest_request, True, request_id="superseded") == {"status": "reopen-required"},
                    "a superseded receipt was reported as the current Apply")
        expected, candidate, operation = superseded[0]
        receipt = store.read_save_receipt(PROJECT, expected, candidate, operation)
        require(receipt is not None and receipt.revision == "7"
                and candidate.identify() != original.identify(),
                "the superseded receipt was missing or referred to the newer bytes")
        require(editor.proposal(latest_request) == {"status": "reopen-required"}
                and editor.proposal(latest_request, True, request_id="superseded") == {"status": "reopen-required"}
                and native.applications[before_superseded:] == [62.5],
                "preview or retry used the old revision after the project required reopening")
        require(editor.proposal(request, True, request_id="gain") == applied
                and host.undo(True) == {"status": "no-undo"},
                "a superseded operation lost a historical receipt or activated its Undo")
        require(host.reconcile_saved_checkpoint() == {"status": "reopen-required"}
                and sync.project_revision == 6 and sync.notice(watcher.snapshot.subscription_id, 6) is None
                and native.capture_state() == winning_device.data
                and store.read(PROJECT).revision == "8" and store.read(PROJECT).bytes.copy_bytes() == archive,
                "a skipped interval rewrote the active view, native state, or saved checkpoint")
        clean_backend = SavedParameterBackend(native, store, sync, project_views)
        require(clean_backend.reconcile_checkpoint(6) == {"status": "reopen-required"},
                "the typed reload accepted a gap without reopening")
        record("superseded", "unchanged")

        previous_subscription = watcher.snapshot.subscription_id
        sync.close()
        watcher.disconnect()
        require(editor.catalog() is None, "closing the old session left its parameter catalog open")
        with open_native(native_paths, clap=native.format == "clap") as reopened:
            instance_id = "reopened-saved-gain"
            backend, sync = SavedParameterBackend.reopen(reopened, store, instance_id, project_views)
            host = ReferenceParameterHost(instance_id, "device", backend, lambda access, key: key == reopened.parameter_id)
            editor = ParameterAttachment(sync, host, "all", lambda access, key: True)
            watcher = ProjectSyncClient(sync.subscribe("all"))
            saved_device = next(state for state in initial if state.format == reopened.format)
            catalog = editor.catalog()
            require(watcher.snapshot.subscription_id != previous_subscription
                    and watcher.snapshot.project_revision == catalog["projectRevision"] == 1
                    and catalog["parameters"][0]["value"] == 25
                    and reopened.capture_state() == saved_device.data,
                    "reopening did not restore the latest device bytes under a fresh project scope")
            require(editor.proposal(request, True, request_id="gain") == {"status": "wrong-target"},
                    "the new session accepted a retired proposal or receipt")
            record("reopened", "open")
            saved_again = editor.proposal(wire(projectId=instance_id), True, request_id="gain")
            require(saved_again == {"status": "applied", "revision": 2, "value": 50}
                    and store.read(PROJECT).revision == "9", "reopened Apply did not advance the saved checkpoint")
            refresh("reopened-apply", 2, 50)
            require(host.undo(True) == {"status": "applied", "revision": 3, "value": 25}
                    and reopened.capture_state() == saved_device.data
                    and store.read(PROJECT).revision == "10"
                    and store.read(PROJECT).bytes.copy_bytes() == archive,
                    "reopened Undo did not restore the exact winning archive at the next storage revision")
            refresh("reopened-undo", 3, 25)

        manifest = trace_directory / "views.json"
        manifest.write_text(json.dumps({"steps": steps, "observed": observed}), encoding="utf-8")
        replay = subprocess.run(
            ["node", str(Path(__file__).with_name("saved-typed-parameter-sync.mjs")), str(manifest)],
            stdout=subprocess.PIPE, check=True, timeout=20,
        )
        replay_trace = json.loads(replay.stdout)
        javascript_views = [step.pop("viewJson").encode("utf-8") for step in replay_trace]
        require(replay_trace == expected_trace, "JavaScript replay differs from the live session trace")
        print(f"{native.format}: Python and JavaScript matched {len(expected_trace)} saved-device stages.")
        if sync_probe:
            probe, module = (str(Path(path).resolve(strict=True)) for path in sync_probe)
            for language, views in (("python", python_views), ("javascript", javascript_views)):
                native_trace = trace_directory / language
                native_trace.mkdir()
                for index, (step, view) in enumerate(zip(expected_trace, views)):
                    (native_trace / f"stage-{index}-revision.txt").write_text(str(step["viewRevision"]), encoding="ascii")
                    (native_trace / f"stage-{index}-view.json").write_bytes(view)
                result = subprocess.run(
                    [probe, module, str(native_trace), "--saved-typed-parameter-sync"],
                    stdout=subprocess.PIPE, check=True, timeout=20, text=True,
                )
                require(f"Native saved typed parameter views: {len(expected_trace)} stages, 2 Tool instances" in result.stdout,
                        f"the native probe did not replay all {language} stages")
            print(f"{native.format}: both language traces passed the live VST3 Project Sync ABI.")


def check_shared_checkpoint(database, devices, initial, *, device_bindings=None):
    project = "two-saved-devices"
    natives = dict(zip(("channel-a", "channel-b"), devices, strict=True))
    bindings = dict(zip(natives, device_bindings or tuple(fixture_binding(state.format) for state in initial), strict=True))
    archive = build_package(initial, bindings=device_bindings)
    original = ByteSequence.capture(archive, LIMITS.max_archive_bytes)
    capabilities = {"revisions": [1], "operations": [
        {"operation": TYPED_OPERATION, "target": TARGET, "requiredHostFeatures": []},
    ]}

    def views(data, gains):
        states = read_bound_states(data, bindings)
        rows = {key: {"gain": gain, "state": states[key].receipt()} for key, gain in gains.items()}
        return {scope: ByteSequence.capture(json.dumps({key: rows[key] for key in keys}).encode(), 4096)
                for scope, keys in (("both", natives), ("channel-a", ("channel-a",)), ("channel-b", ("channel-b",)))}

    def open_session(store, instance):
        return open_saved_plugin_session(instance, natives, store, views, lambda _key: True,
                                         lambda _key, _access, _parameter: True, bindings=bindings)

    def encode(attachment, key, after):
        catalog = attachment.catalog(key)
        parameter, = catalog["parameters"]
        fields = {name: catalog[name] for name in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
        fields.update(parameterId=parameter["id"], before=parameter["value"], after=after, unit=parameter["unit"])
        return encode_draft_tool_proposal_request(capabilities, capabilities, TARGET, set(), TYPED_OPERATION,
                                                  json.dumps(fields).encode())

    def preserved_members(data):
        with ZipFile(BytesIO(data)) as package:
            score_path = json.loads(package.read("manifest.json"))["score"]["path"]
            return package.read(score_path), package.read(SOURCE_WAV)

    with closing(_store(database)) as store:
        require(store.replace(PROJECT, None, original, "seed").revision == "1", "multi-device seed failed")
        if device_bindings is not None:
            preopen = tuple(native.capture_state() for native in devices)
            aliased = dict.fromkeys(natives, device_bindings[0])
            try:
                open_saved_plugin_session(project, natives, store, views, lambda _key: True,
                                          lambda _key, _access, _parameter: True, bindings=aliased)
            except RuntimeError as error:
                require(str(error) == "each live instance needs a distinct saved device binding",
                        "opening the aliased device map failed for an unexpected reason")
            else:
                raise RuntimeError("two live instances shared the same saved binding")
            require(tuple(native.capture_state() for native in devices) == preopen,
                    "rejecting an aliased device map modified native state")
        session, sync = open_session(store, project)
        editors = {key: PluginSessionAttachment(sync, session, key, lambda selected, key=key: selected == key,
                                               lambda _key, _access, _parameter: True) for key in natives}
        watcher = ProjectSyncClient(sync.subscribe("both"))

        def read_commit(revision, gains):
            notice = sync.notice(watcher.snapshot.subscription_id, watcher.snapshot.project_revision)
            require(notice is not None and notice["projectRevision"] == revision and watcher.notify(notice),
                    "committed multi-device view did not advance once")
            request = watcher.read_request()
            require(watcher.accept(sync.read(request["subscriptionId"], request["projectRevision"])),
                    "watcher refused the committed multi-device view")
            checkpoint = store.read(PROJECT)
            data = checkpoint.bytes.copy_bytes()
            require(checkpoint.revision == str(revision), "the archive and view revisions differed")
            require(json.loads(watcher.snapshot.view.copy_bytes()) == json.loads(views(data, gains)["both"].copy_bytes()),
                    "the observer received different gains or device digests from the saved checkpoint")
            require(preserved_members(data) == preserved_members(archive), "the Score or WAV changed")
            fixture = database.with_name(f"two-devices-{revision}.ostfp")
            fixture.write_bytes(data)
            selection = [[binding.channel_id, binding.device_id, natives[key].format] for key, binding in bindings.items()]
            javascript = subprocess.run(
                ["node", str(Path(__file__).with_name("read-native-state-package.mjs")), str(fixture),
                 "--bindings", json.dumps(selection)],
                stdout=subprocess.PIPE, check=True, timeout=10,
            )
            require(json.loads(javascript.stdout) == [state.receipt() for state in read_bound_states(data, bindings).values()],
                    "the SDKs reopened different shared-checkpoint state bindings")
            return data

        first, second = editors.values()
        require(devices[1].compare_and_set(1, devices[1].parameter_id, 25, 37.5)["status"] == "applied",
                "could not precondition an unsaved change on the other device")
        try:
            first.propose("channel-a", encode(first, "channel-a", 50), confirmed=True, request_id="unsaved-peer")
        except RuntimeError as error:
            require(str(error) == "live native device state differs from the checkpoint being projected",
                    "unexpected failure while checking the unsaved peer")
        else:
            raise RuntimeError("a saved view included an unsaved device value")
        require(store.read(PROJECT).bytes.copy_bytes() == archive and sync.project_revision == 1
                and devices[0].capture_state() == initial[0].data
                and devices[1].snapshot()["parameters"][0]["value"] == 37.5,
                "rejecting a mismatched view modified the checkpoint or the unsaved peer")
        require(devices[1].restore_state(initial[1].data), "could not restore the peer baseline")
        stale_second = encode(second, "channel-b", 37.5)
        first_request = encode(first, "channel-a", 50)
        require(first.propose("channel-a", first_request, confirmed=True, request_id="gain") ==
                {"status": "applied", "revision": 2, "value": 50}, "first save did not advance the common checkpoint")
        first_saved = read_commit(2, {"channel-a": 50, "channel-b": 25})
        first_written, second_untouched = read_bound_states(first_saved, bindings).values()
        require(first_written.data == devices[0].capture_state() and second_untouched == initial[1],
                "first save changed the untouched device")
        require(second.propose("channel-b", stale_second, confirmed=True) == {"status": "stale"},
                "an earlier proposal survived the first save")
        second_request = encode(second, "channel-b", 37.5)
        result = second.propose("channel-b", second_request, confirmed=True, request_id="gain")
        require(result == {"status": "applied", "revision": 3, "value": 37.5}
                and second.propose("channel-b", second_request, confirmed=True, request_id="gain") == result,
                "second save or receipt replay did not use the shared checkpoint")
        mixed = read_commit(3, {"channel-a": 50, "channel-b": 37.5})
        require(tuple(read_bound_states(mixed, bindings).values()) ==
                (first_written, NativeState(devices[1].format, devices[1].plugin_id, devices[1].capture_state())),
                "second save changed the previously saved device state")
        require(first.undo("channel-a", confirmed=True) == {"status": "stale"}
                and sync.notice(watcher.snapshot.subscription_id, 3) is None, "older Undo overwrote the second save")
        require(second.undo("channel-b", confirmed=True) == {"status": "applied", "revision": 4, "value": 25},
                "latest Undo failed")
        require(read_commit(4, {"channel-a": 50, "channel-b": 25}) == first_saved
                and tuple(native.capture_state() for native in devices) == (first_written.data, initial[1].data),
                "Undo failed to restore the preceding ZIP and retain the first device")
        sync.close()

    for native, state in zip(devices, initial, strict=True):
        require(native.restore_state(state.data), "failed to precondition the devices for reopen")
    with closing(_store(database)) as store:
        reopened, new_sync = open_session(store, project + "-reopened")
        require(new_sync.project_revision == 1 and store.read(PROJECT).revision == "4"
                and reopened.catalog("channel-a")["parameters"][0]["value"] == 50
                and reopened.catalog("channel-b")["parameters"][0]["value"] == 25,
                "reopen did not restore saved device states and reset the open project revision")
        editor = PluginSessionAttachment(new_sync, reopened, "channel-b", lambda key: key == "channel-b",
                                         lambda _key, _access, _parameter: True)
        request = encode(editor, "channel-b", 37.5)
        require(editor.propose("channel-b", request, confirmed=True, request_id="gain") ==
                {"status": "applied", "revision": 2, "value": 37.5}
                and new_sync.project_revision == 2 and store.read(PROJECT).revision == "5",
                "reopened session did not advance both revision domains")
        require(editor.undo("channel-b", confirmed=True) == {"status": "applied", "revision": 3, "value": 25}
                and new_sync.project_revision == 3 and store.read(PROJECT).revision == "6"
                and store.read(PROJECT).bytes.copy_bytes() == first_saved,
                "Undo after reopen did not retain the earlier device save")
        check_shared_reload(database.parent, database, store, devices, bindings, reopened, new_sync, editor, encode, views)
        check_shared_reload_race(database, store, devices, bindings, reopened, new_sync, editor, encode, open_session)
    print(f"One OSTFP retained both {devices[0].format}/{devices[1].format} device bindings, Score and WAV across save, Undo and reopen.")


def check_shared_reload(directory, database, store, devices, bindings, session, sync, editor, encode, views):
    watcher = sync.subscribe("both")
    before = tuple(native.capture_state() for native in devices)
    base = store.read(PROJECT)
    staged = base.bytes
    targets = []
    for native, binding, value, new_value, previous in zip(
            devices, bindings.values(), (50, 25), (62.5, 37.5), before, strict=True):
        require(native.compare_and_set(1, native.parameter_id, value, new_value)["status"] == "applied",
                "could not prepare the external state fixture")
        state = NativeState(native.format, native.plugin_id, native.capture_state())
        targets.append(state.data)
        require(native.restore_state(previous), "could not restore pre-reload native state")
        staged = _stage(replace(base, bytes=staged), state, binding)
    stale = encode(editor, "channel-b", 50)
    written = _write_from_node(directory, database, base.revision, staged, f"reload-{database.stem}")
    require(written["state"] == "saved" and written["revision"] == "7", "external shared save did not commit")
    require(editor.propose("channel-b", stale, confirmed=True) == {"status": "stale"},
            "an edit reached an externally changed checkpoint before reload")

    restore_second = devices[1].restore_state

    def refuse_new_state(state):
        if state == targets[1]:
            require(devices[0].capture_state() == targets[0], "the first device did not restore before the second")
            return False
        return restore_second(state)

    with patch.object(devices[1], "restore_state", side_effect=refuse_new_state):
        require(session.reconcile_saved_checkpoint() == {"status": "reload-failed"},
                "a partially failed restore was reported as successful")
    require(tuple(native.capture_state() for native in devices) == before
            and store.read(PROJECT).bytes.identify() == staged.identify()
            and sync.read(watcher.subscription_id, 3) == watcher
            and session.catalog("channel-a")["projectRevision"] == 3,
            "partial restore changed live bytes, the authoritative ZIP or the published view")

    require(session.reconcile_saved_checkpoint() == {"status": "reconciled", "revision": 4}
            and tuple(native.capture_state() for native in devices) == tuple(targets)
            and sync.notice(watcher.subscription_id, 3) == {
                "subscriptionId": watcher.subscription_id, "projectRevision": 4,
            }, "both devices did not restore and publish one revision")
    expected = views(staged.copy_bytes(), {"channel-a": 62.5, "channel-b": 37.5})["both"]
    require(sync.read(watcher.subscription_id, 4).view == expected
            and session.reconcile_saved_checkpoint() == {"status": "unchanged", "revision": 4}
            and sync.notice(watcher.subscription_id, 4) is None,
            "repeat reload changed the committed device view")
    require(editor.propose("channel-b", stale, confirmed=True) == {"status": "stale"}, "old proposal survived reload")
    fresh = encode(editor, "channel-b", 50)
    require(editor.propose("channel-b", fresh, confirmed=True) == {"status": "applied", "revision": 5, "value": 50}
            and editor.undo("channel-b", confirmed=True) == {"status": "applied", "revision": 6, "value": 37.5}
            and store.read(PROJECT).bytes.identify() == staged.identify(),
            "fresh edit and Undo did not preserve the external save")
    print(f"{database.stem}: external reload restored both devices, recovered from a failed second restore, and published once.")


def stage_shared_gains(base, devices, bindings, gains):
    staged = base.bytes
    for native, binding, gain in zip(devices, bindings.values(), gains, strict=True):
        previous = native.capture_state()
        try:
            current = native.snapshot()["parameters"][0]["value"]
            require(native.compare_and_set(1, native.parameter_id, current, gain)["status"] == "applied",
                    "could not prepare the external save")
            state = NativeState(native.format, native.plugin_id, native.capture_state())
        finally:
            require(native.restore_state(previous), "could not restore the live state after preparing the external save")
        staged = _stage(replace(base, bytes=staged), state, binding)
    return staged


def check_shared_reload_race(database, store, devices, bindings, session, sync, editor, encode, open_session):
    watcher = sync.subscribe("both")
    base = store.read(PROJECT)
    before = tuple(native.capture_state() for native in devices)
    prepared = stage_shared_gains(base, devices, bindings, (25, 50))
    winner = stage_shared_gains(base, devices, bindings, (37.5, 62.5))
    initial_write = _write_from_node(database.parent, database, base.revision, prepared, f"prepare-{database.stem}")
    require(initial_write["state"] == "saved" and initial_write["revision"] == "10",
            "the archive under restore did not become the immediate next checkpoint")
    first_prepared = read_bound_states(prepared.copy_bytes(), bindings)["channel-a"].data
    stale_request = encode(editor, "channel-b", 25)
    restore_first = devices[0].restore_state
    racing_write = None

    def restore_and_race(state):
        nonlocal racing_write
        restored = restore_first(state)
        if restored and state == first_prepared:
            require(devices[0].capture_state() == first_prepared and devices[1].capture_state() == before[1],
                    "the race did not land between the two restores")
            racing_write = _write_from_node(database.parent, database, initial_write["revision"], winner,
                                            f"overtake-{database.stem}")
            require(racing_write["state"] == "saved" and racing_write["revision"] == "11",
                    "the competing Node save did not win")
        return restored

    with patch.object(devices[0], "restore_state", side_effect=restore_and_race):
        require(session.reconcile_saved_checkpoint() == {"status": "stale"} and racing_write is not None,
                "reload published or ignored an archive overtaken during restore")
    checkpoint = store.read(PROJECT)
    require(checkpoint.revision == "11" and checkpoint.bytes.copy_bytes() == winner.copy_bytes()
            and tuple(native.capture_state() for native in devices) == before
            and sync.notice(watcher.subscription_id, watcher.project_revision) is None
            and sync.read(watcher.subscription_id, watcher.project_revision) == watcher,
            "the race lost the winning ZIP, original live values, or prior visible revision")
    require(session.reconcile_saved_checkpoint() == {"status": "reopen-required"}
            and editor.propose("channel-b", stale_request, confirmed=True) == {"status": "stale"},
            "a session behind two saves allowed a partial reload or a stale write")
    sync.close()

    reopened, current = open_session(store, "race-winner-reopened")
    require(current.project_revision == 1 and store.read(PROJECT).revision == "11"
            and tuple(native.capture_state() for native in devices) ==
            tuple(state.data for state in read_bound_states(winner.copy_bytes(), bindings).values()),
            "reopen did not start from both winning device bindings")
    fresh_editor = PluginSessionAttachment(current, reopened, "channel-b", lambda key: key == "channel-b",
                                           lambda _key, _access, _parameter: True)
    require(fresh_editor.propose("channel-b", stale_request, confirmed=True) == {"status": "wrong-target"},
            "an old project proposal reached the new open instance")
    fresh = encode(fresh_editor, "channel-b", 25)
    result = fresh_editor.propose("channel-b", fresh, confirmed=True, request_id="gain")
    require(result == {"status": "applied", "revision": 2, "value": 25}
            and store.read(PROJECT).revision == "12", "a new edit did not use the winning save baseline")
    require(fresh_editor.undo("channel-b", confirmed=True) == {"status": "applied", "revision": 3, "value": 62.5}
            and store.read(PROJECT).revision == "13" and store.read(PROJECT).bytes.copy_bytes() == winner.copy_bytes(),
            "Undo after reopening did not restore the winning ZIP")
    print(f"{database.stem}: a write between native restores won; the old view stayed unchanged and reopen resumed revision 11.")
    check_shared_rollback_failure(database, store, devices, bindings, reopened, current, fresh_editor, fresh, encode, open_session)


def check_shared_rollback_failure(database, store, devices, bindings, session, sync, editor, prior, encode, open_session):
    base = store.read(PROJECT)
    before = tuple(native.capture_state() for native in devices)
    staged = stage_shared_gains(base, devices, bindings, (75, 25))
    targets = tuple(state.data for state in read_bound_states(staged.copy_bytes(), bindings).values())
    watcher = sync.subscribe("both")
    local = session.open_client(lambda _key: True, lambda _key, _access, _parameter: True)
    peer = PluginSessionAttachment(sync, session, "channel-a", lambda key: key == "channel-a",
                                   lambda _key, _access, _parameter: True)
    require(editor.propose("channel-b", prior, confirmed=True, request_id="gain") ==
            {"status": "applied", "revision": 2, "value": 25}, "the earlier receipt was unavailable before failure")
    written = _write_from_node(database.parent, database, base.revision, staged, f"rollback-failure-{database.stem}")
    require(written["state"] == "saved" and written["revision"] == "14", "could not save a reload target")
    restore_first, restore_second = (native.restore_state for native in devices)

    with (patch.object(devices[0], "restore_state", side_effect=lambda state: state != before[0] and restore_first(state)),
          patch.object(devices[1], "restore_state", side_effect=lambda state: state != targets[1] and restore_second(state))):
        failed = session.reconcile_saved_checkpoint()
    require(failed == {"status": "reopen-required", "sessionClosed": True}
            and tuple(native.capture_state() for native in devices) == (targets[0], before[1])
            and sync.project_revision == watcher.project_revision
            and store.read(PROJECT).bytes.copy_bytes() == staged.copy_bytes(),
            "failed rollback did not preserve the latest ZIP or stop publication")

    for handle in (None, local):
        require(session.list_instances(caller_scope=handle) == []
                and session.catalog("channel-a", caller_scope=handle) is None
                and session.propose("channel-b", prior, confirmed=True, request_id="gain", caller_scope=handle) ==
                {"status": "denied"} and session.undo("channel-a", confirmed=True, caller_scope=handle) == {"status": "denied"},
                "terminal session exposed a live route or historical receipt")
    require(peer.list_instances() == [] and peer.catalog("channel-a") is None
            and editor.propose("channel-b", prior, confirmed=True, request_id="gain") == {"status": "denied"}
            and editor.undo("channel-b", confirmed=True) == {"status": "denied"}
            and session.reconcile_saved_checkpoint() == failed,
            "the closed project retained an attachment or resumed its incomplete restore")
    for action in (
        lambda: sync.read(watcher.subscription_id, watcher.project_revision),
        lambda: sync.notice(watcher.subscription_id, watcher.project_revision),
        lambda: session.open_client(lambda _key: True, lambda _key, _access, _parameter: True),
    ):
        try:
            action()
        except SdkError as error:
            require(error.diagnostic.code == "SDK.STALE_ARTIFACT", "an invalidated session returned the wrong diagnostic")
        else:
            raise RuntimeError("the unrecoverable session still granted access")

    reopened, current = open_session(store, "rollback-failure-reopened")
    require(current.project_revision == 1 and store.read(PROJECT).revision == "14"
            and tuple(native.capture_state() for native in devices) == targets,
            "the fresh session did not restore both saved states")
    fresh = PluginSessionAttachment(current, reopened, "channel-a", lambda key: key == "channel-a",
                                    lambda _key, _access, _parameter: True)
    require(fresh.propose("channel-a", encode(fresh, "channel-a", 50), confirmed=True) ==
            {"status": "applied", "revision": 2, "value": 50}
            and fresh.undo("channel-a", confirmed=True) == {"status": "applied", "revision": 3, "value": 75}
            and store.read(PROJECT).revision == "16" and store.read(PROJECT).bytes.copy_bytes() == staged.copy_bytes(),
            "the fresh session did not resume Apply and exact Undo from the saved checkpoint")
    current.close()
    print(f"{database.stem}: failed native rollback revoked all routes; reopening restored both devices and editing.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("vst3_host")
    parser.add_argument("vst3_module")
    parser.add_argument("clap_host")
    parser.add_argument("clap_module")
    parser.add_argument("--vst3-sync", nargs=2, metavar=("PROBE", "MODULE"))
    args = parser.parse_args()
    with (TemporaryDirectory(prefix="ostf-typed-save-") as directory,
          open_native((args.vst3_host, args.vst3_module), clap=False) as vst3,
          open_native((args.clap_host, args.clap_module), clap=True) as clap):
        devices = (vst3, clap)
        paths = ((args.vst3_host, args.vst3_module), (args.clap_host, args.clap_module))
        for device in devices:
            before = device.snapshot()["parameters"][0]["value"]
            require(device.compare_and_set(1, device.parameter_id, before, 25)["status"] == "applied",
                    "could not seed the 25 percent native gain")
        initial = tuple(NativeState(device.format, device.plugin_id, device.capture_state()) for device in devices)
        changed = []
        winners = []
        for device, original in zip(devices, initial):
            require(device.compare_and_set(1, device.parameter_id, 25, 50)["status"] == "applied",
                    "could not capture the competing device edit")
            changed.append(NativeState(device.format, device.plugin_id, device.capture_state()))
            require(device.compare_and_set(1, device.parameter_id, 50, 37.5)["status"] == "applied",
                    "could not capture the winning value for the active device")
            winners.append(NativeState(device.format, device.plugin_id, device.capture_state()))
            require(device.restore_state(original.data), "could not restore the baseline after capture")
        for device, competing, winning_device, native_paths in zip(devices, reversed(changed), winners, paths):
            check_saved_edit(device, Path(directory) / f"typed-{device.format}.sqlite",
                             initial, competing, winning_device, native_paths, args.vst3_sync)
            print(f"{device.format}: exact receipt recovered Apply after the save response was lost.")
            print(f"{device.format}: exact receipt recovered Undo after the save response was lost.")
            print(f"{device.format}: saved Apply and exact Undo published revisions 2 and 3.")
            print(f"{device.format}: competing save won without a notice or Undo for the losing edit.")
            print(f"{device.format}: reload published revision 4 once; Apply and exact Undo published revisions 5 and 6.")
            print(f"{device.format}: newer revision 8 stayed intact while historical Apply revision 7 required reopen.")
            print(f"{device.format}: fresh native session reopened revision 8, then saved and undid at 9 and 10.")
        check_shared_checkpoint(Path(directory) / "two-devices.sqlite", devices, initial)
        with open_native(paths[0], clap=False) as second_vst3:
            check_shared_checkpoint(
                Path(directory) / "same-product.sqlite", (vst3, second_vst3), (initial[0], initial[0]),
                device_bindings=(DeviceBinding("vocal", "gain-a"), DeviceBinding("vocal", "gain-b")),
            )


if __name__ == "__main__":
    main()
