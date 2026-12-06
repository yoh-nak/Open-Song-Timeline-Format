"""Persist a typed native edit to OSTFP and reopen it through the common host."""

from argparse import ArgumentParser
from contextlib import closing, contextmanager, nullcontext
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

from check_native_parameter import open_native, require
from check_native_switch import NativeSwitchAdapter, discrete_mapping
from native_plugin_state_package import DeviceBinding, LIMITS, NativeState, PRODUCTION, build_package, read_bound_states
from native_state_checkpoint import PROJECT, _store, _undo
from ostf_sdk import ByteSequence, ProjectSyncClient, SdkError
from parameter_pipe import decode_parameter_json, dispatch_parameter_frame, encode_parameter_reply
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


BINDINGS = {
    "lead": DeviceBinding("lead-channel", "lead-effect"),
    "peer": DeviceBinding("peer-channel", "peer-effect"),
}


def capture_views(_archive, values):
    return {"all": ByteSequence.capture(json.dumps(values).encode(), 4096)}


def wire_edit(catalog, after):
    parameter, = catalog["parameters"]
    return json.dumps({
        "revision": 1, "operation": "set-typed-plugin-parameter", "target": "plugin-parameter",
        "input": {**{key: catalog[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")},
                  "parameterId": parameter["id"], "before": parameter["value"], "after": after},
    })


def wire_call(client, *, before_write=None, **request):
    frame = json.dumps(request).encode() + b"\n"
    reply = dispatch_parameter_frame(client, frame, before_write=before_write)
    return decode_parameter_json(encode_parameter_reply(reply).encode("ascii"))


def check_unrecoverable_write(natives, adapters, store, initial, edited, *, undo, revoke):
    session, sync = open_saved_plugin_session(
        "undo-rollback" if undo else "apply-rollback", adapters, store, capture_views,
        lambda _: True, lambda *_: True, bindings=BINDINGS,
    )
    save = store.replace
    write_allowed = True

    def interrupt_save(key, expected, candidate, operation):
        if key == PROJECT:
            require(natives["lead"].capture_state() != saved_state, "the fixture did not reach native staging")
            raise TimeoutError("simulated interruption before saving")
        return save(key, expected, candidate, operation)

    def revoke_after_staging():
        nonlocal write_allowed
        if natives["lead"].capture_state() != saved_state:
            write_allowed = False

    try:
        with closing(ReferenceParameterClient(
            session, lambda _: True, lambda _, access, __: access != "write" or write_allowed, lambda *_: True,
        )) as client:
            proposal = wire_edit(client.read_catalog("lead"), edited)
            if undo:
                require(wire_call(client, method="apply-change", instanceId="lead", proposal=proposal,
                                  requestId="for-undo") == {"status": "applied", "revision": 2, "value": edited},
                        "could not prepare the committed edit for Undo")
                request = {"method": "undo-change", "projectRevision": 2, "requestId": "rollback-failed"}
            else:
                request = {"method": "apply-change", "proposal": proposal, "requestId": "rollback-failed"}
            saved = store.read(PROJECT)
            saved_state = natives["lead"].capture_state()
            watcher = sync.subscribe("all")
            save_context = nullcontext() if revoke else patch.object(store, "replace", side_effect=interrupt_save)
            with (save_context,
                  patch.object(natives["lead"], "restore_state", return_value=False)):
                guard = revoke_after_staging if revoke else None
                require(wire_call(client, instanceId="lead", before_write=guard, **request) == {"status": "reopen-required"},
                        "the failed rollback did not return the documented wire status")
            require(write_allowed is not revoke, "the interrupted path did not use the requested authorization state")
            require(store.read(PROJECT).bytes.identify() == saved.bytes.identify()
                    and store.read(PROJECT).revision == saved.revision
                    and wire_call(client, method="list-instances") == {"instances": []}
                    and wire_call(client, method="read-catalog", instanceId="lead") == {"catalog": None}
                    and wire_call(client, method="read-change-receipt", instanceId="lead",
                                  requestId="rollback-failed") == {"status": "denied"},
                    "a terminal write retained client access or changed the committed project")
            try:
                sync.read(watcher.subscription_id, watcher.project_revision)
            except SdkError as error:
                require(error.diagnostic.code == "SDK.STALE_ARTIFACT", "a terminal write returned the wrong sync error")
            else:
                raise RuntimeError("a previous subscription survived an unrecoverable write")
    finally:
        sync.close()

    _, recovered = open_saved_plugin_session(
        "recovered-write", adapters, store, capture_views, lambda _: True, lambda *_: True, bindings=BINDINGS,
    )
    try:
        view = json.loads(recovered.subscribe("all").view.copy_bytes())
        expected = edited if undo else initial
        require(type(view["lead"]) is type(expected) and view["lead"] == expected
                and natives["lead"].capture_state() == saved_state, "reopen did not recover the committed device state")
    finally:
        recovered.close()


def check_saved_edit(backend, peer, reopen_pair, directory, *, choice, choice_unity=100):
    descriptor, domain, initial, edited, _ = discrete_mapping(choice, choice_unity)
    natives = {"lead": backend, "peer": peer}
    adapters = {key: NativeSwitchAdapter(native, descriptor, domain) for key, native in natives.items()}
    initial_states = {key: NativeState(native.format, native.plugin_id, native.capture_state())
                      for key, native in natives.items()}
    original = build_package(tuple(initial_states.values()), bindings=tuple(BINDINGS.values()))
    baseline_pcm = {key: native.render_pcm() for key, native in natives.items()}
    expected_edit = {"lead": edited, "peer": initial}
    opening = {"lead": initial, "peer": initial}
    database = directory / "discrete.sqlite"
    with closing(_store(database)) as store:
        initial_archive = ByteSequence.capture(original, LIMITS.max_archive_bytes)
        require(store.replace(PROJECT, None, initial_archive, "seed").revision == "1", "seed did not save")
        session, sync = open_saved_plugin_session(
            "discrete-project", adapters, store, capture_views, lambda _: True, lambda *_: True, bindings=BINDINGS,
        )
        before_confirm = None

        def confirm(*_):
            if before_confirm is not None:
                before_confirm()
            return True

        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm)
        watcher = ProjectSyncClient(sync.subscribe("all"))

        def call(method, **arguments):
            return wire_call(client, method=method, instanceId="lead", **arguments)

        def refresh(revision, values):
            current = watcher.snapshot
            notice = sync.notice(current.subscription_id, current.project_revision)
            require(notice is not None and watcher.notify(notice), "typed edit did not publish a notice")
            request = watcher.read_request()
            require(watcher.accept(sync.read(request["subscriptionId"], request["projectRevision"])),
                    "typed snapshot was not accepted")
            snapshot = watcher.snapshot
            observed = json.loads(snapshot.view.copy_bytes())
            require(snapshot.project_revision == revision and observed == values
                    and all(type(observed[key]) is type(value) for key, value in values.items()),
                    "Project Sync lost a typed value or revision")

        try:
            require(json.loads(watcher.snapshot.view.copy_bytes()) == opening, "opening view differs")
            catalog = call("read-catalog")["catalog"]
            proposal = wire_edit(catalog, edited)
            require(call("preview-change", proposal=proposal) == {"status": "checked"}, "preview failed")
            require(store.read(PROJECT).bytes.copy_bytes() == original, "preview changed the archive")
            applied = {"status": "applied", "revision": 2, "value": edited}
            require(call("apply-change", proposal=proposal, requestId="edit") == applied, "Apply failed")
            changes = store.read(PROJECT).bytes.copy_bytes()
            require(call("apply-change", proposal=proposal, requestId="edit") == applied
                    and call("read-change-receipt", requestId="edit") == applied
                    and store.read(PROJECT).revision == "2"
                    and adapters["lead"].applications == [domain[edited]], "retry repeated a native write or save")
            refresh(2, expected_edit)
            states = read_bound_states(changes, BINDINGS)
            require(states["peer"] == initial_states["peer"] and states["lead"].data == backend.capture_state()
                    and states["lead"] != initial_states["lead"], "saved state was assigned to the wrong device")
            with ZipFile(BytesIO(original)) as before, ZipFile(BytesIO(changes)) as after:
                require(before.namelist() == after.namelist(), "edit changed the package member list")
                changed_members = {name for name in before.namelist() if before.read(name) != after.read(name)}
                require(changed_members == {"manifest.json", PRODUCTION, "assets/lead-effect-state.bin"},
                        f"edit changed unexpected package members: {changed_members}")
            edited_pcm = backend.render_pcm()
            require(edited_pcm != baseline_pcm["lead"] and peer.render_pcm() == baseline_pcm["peer"],
                    "live edit did not isolate the changed audio")

            with reopen_pair() as (fresh_lead, fresh_peer):
                fresh_natives = {"lead": fresh_lead, "peer": fresh_peer}
                fresh_adapters = {key: NativeSwitchAdapter(native, descriptor, domain)
                                  for key, native in fresh_natives.items()}
                loaded, loaded_sync = open_saved_plugin_session(
                    "reopened-discrete-project", fresh_adapters, store, capture_views,
                    lambda _: True, lambda *_: True, bindings=BINDINGS,
                )
                try:
                    for key in BINDINGS:
                        row, = loaded.catalog(key)["parameters"]
                        require(row["value"] == expected_edit[key] and type(row["value"]) is type(expected_edit[key])
                                and fresh_natives[key].capture_state() == states[key].data,
                                f"fresh instance did not restore typed state for {key}")
                    require(fresh_lead.render_pcm() == edited_pcm and fresh_peer.render_pcm() == baseline_pcm["peer"],
                            "reopened audio differs from the saved edit")
                finally:
                    loaded_sync.close()

            undone = {"status": "applied", "revision": 3, "value": initial}
            for _ in range(2):
                require(call("undo-change", projectRevision=2, requestId="undo") == undone, "Undo failed")
            require(store.read(PROJECT).revision == "3" and store.read(PROJECT).bytes.copy_bytes() == original
                    and adapters["lead"].applications == [domain[edited], domain[initial]]
                    and not adapters["peer"].applications, "Undo did not restore the original archive once")
            require(all(native.render_pcm() == baseline_pcm[key] for key, native in natives.items()),
                    "Undo did not restore both audio outputs")
            refresh(3, opening)

            with reopen_pair() as (external_lead, external_peer), closing(_store(database)) as external_store:
                external_adapters = {key: NativeSwitchAdapter(native, descriptor, domain)
                                     for key, native in (("lead", external_lead), ("peer", external_peer))}
                external_session, external_sync = open_saved_plugin_session(
                    "competing-discrete-project", external_adapters, external_store, capture_views,
                    lambda _: True, lambda *_: True, bindings=BINDINGS,
                )
                external = ReferenceParameterClient(external_session, lambda _: True, lambda *_: True, lambda *_: True)
                try:
                    peer_proposal = wire_edit(external.read_catalog("peer"), edited).encode()

                    def commit_peer():
                        receipt = external.apply_change("peer", peer_proposal, request_id="peer-edit")
                        require(receipt == {"status": "applied", "revision": 2, "value": edited},
                                "competing peer save failed")

                    before_confirm = commit_peer
                    stale_proposal = wire_edit(call("read-catalog")["catalog"], edited)
                    require(call("apply-change", proposal=stale_proposal, requestId="lost-race") == {"status": "stale"},
                            "an older proposal overwrote the competing peer save")
                    require(call("read-change-receipt", requestId="lost-race") == {"status": "not-found"}
                            and store.read(PROJECT).revision == "4"
                            and adapters["lead"].applications == [domain[edited], domain[initial]]
                            and not adapters["peer"].applications,
                            "the stale proposal issued a receipt, save or local native write")
                    require(sync.notice(watcher.snapshot.subscription_id, 3) is None
                            and all(native.render_pcm() == baseline_pcm[key] for key, native in natives.items()),
                            "the session applied or published the unreviewed save")
                    winning_archive = external_store.read(PROJECT).bytes.copy_bytes()
                    winning_states = read_bound_states(winning_archive, BINDINGS)
                    require(winning_states["lead"] == initial_states["lead"]
                            and winning_states["peer"].data == external_peer.capture_state(),
                            "the saved winner differs from the competing edit")

                    restore_peer = peer.restore_state

                    def report_failure_after_restore(state):
                        restored = restore_peer(state)
                        require(restored, "the failure fixture could not load its test state")
                        return state != winning_states["peer"].data

                    with patch.object(peer, "restore_state", side_effect=report_failure_after_restore):
                        require(session.reconcile_saved_checkpoint() == {"status": "reload-failed"},
                                "the host published a restore whose adapter reported failure")
                    require(store.read(PROJECT).bytes.copy_bytes() == winning_archive
                            and sync.notice(watcher.snapshot.subscription_id, 3) is None
                            and peer.capture_state() == initial_states["peer"].data
                            and peer.render_pcm() == baseline_pcm["peer"],
                            "failed reload changed the saved winner, the live device or the published view")

                    require(session.reconcile_saved_checkpoint() == {"status": "reconciled", "revision": 4},
                            "the winning checkpoint did not reconcile")
                    refresh(4, {"lead": initial, "peer": edited})
                    require(store.read(PROJECT).bytes.copy_bytes() == winning_archive
                            and backend.render_pcm() == baseline_pcm["lead"]
                            and peer.render_pcm() == external_peer.render_pcm(),
                            "reconciliation changed the saved archive or restored the wrong audio")
                    require(call("undo-change", projectRevision=3, requestId="stale-undo") == {"status": "stale"}
                            and call("undo-change", projectRevision=4, requestId="no-undo") == {"status": "no-undo"}
                            and store.read(PROJECT).bytes.copy_bytes() == winning_archive,
                            "an ineligible Undo was able to change the competing save")

                    before_confirm = None
                    before_late_edit = backend.capture_state()
                    before_peer_undo = peer.capture_state()
                    save = store.replace
                    losing_operations = []

                    def undo_peer_before_save(key, expected, candidate, operation):
                        if key == PROJECT:
                            require(expected == "4" and not losing_operations
                                    and adapters["lead"].applications == [domain[edited], domain[initial], domain[edited]]
                                    and backend.capture_state() != before_late_edit,
                                    "the losing proposal did not reach the native device")
                            losing_operations.append(operation)
                            require(external.undo_change("peer", expected_revision=2, request_id="peer-undo") == {
                                "status": "applied", "revision": 3, "value": initial,
                            }, "the peer Undo did not win the final save race")
                        return save(key, expected, candidate, operation)

                    late_proposal = wire_edit(call("read-catalog")["catalog"], edited)
                    with patch.object(store, "replace", side_effect=undo_peer_before_save):
                        require(call("apply-change", proposal=late_proposal, requestId="late-race") == {"status": "stale"},
                                "a native edit was reported as saved after losing its conditional write")
                    require(store.read(PROJECT).revision == "5" and store.read(PROJECT).bytes.copy_bytes() == original
                            and backend.capture_state() == before_late_edit and peer.capture_state() == before_peer_undo
                            and backend.render_pcm() == baseline_pcm["lead"],
                            "rolling back the local staging changed the winner or retained staged audio")
                    require(len(losing_operations) == 1 and _undo(store, losing_operations[0]) == {"state": "uncommitted"}
                            and call("read-change-receipt", requestId="late-race") == {"status": "not-found"}
                            and sync.notice(watcher.snapshot.subscription_id, 4) is None,
                            "the uncommitted edit created an active Undo, receipt or Project Sync notice")
                    require(session.reconcile_saved_checkpoint() == {"status": "reconciled", "revision": 5},
                            "the winning peer Undo did not reconcile")
                    refresh(5, opening)
                    require(all(native.render_pcm() == baseline_pcm[key] for key, native in natives.items()),
                            "reconciling the peer Undo did not restore both audio outputs")

                    lead_proposal = wire_edit(external.read_catalog("lead"), edited).encode()
                    require(external.apply_change("lead", lead_proposal, request_id="reload-first") == {
                        "status": "applied", "revision": 4, "value": edited,
                    } and store.read(PROJECT).revision == "6", "could not save the state to reload")
                    lead_target = external_lead.capture_state()
                    restore_lead = backend.restore_state

                    def save_during_restore(state):
                        restored = restore_lead(state)
                        if restored and state == lead_target:
                            require(backend.capture_state() == lead_target and peer.capture_state() == initial_states["peer"].data,
                                    "the newer save did not land during native restore")
                            proposal = wire_edit(external.read_catalog("peer"), edited).encode()
                            require(external.apply_change("peer", proposal, request_id="reload-newer") == {
                                "status": "applied", "revision": 5, "value": edited,
                            }, "could not save a newer peer state during reload")
                        return restored

                    with patch.object(backend, "restore_state", side_effect=save_during_restore):
                        require(session.reconcile_saved_checkpoint() == {"status": "stale"},
                                "the host published a superseded checkpoint")
                    latest = external_store.read(PROJECT)
                    require(latest.revision == "7" and sync.notice(watcher.snapshot.subscription_id, 5) is None
                            and all(native.capture_state() == initial_states[key].data
                                    and native.render_pcm() == baseline_pcm[key] for key, native in natives.items()),
                            "superseded reload changed the old view, lost the new archive or left a staged native value")
                    require(session.reconcile_saved_checkpoint() == {"status": "reopen-required"},
                            "the old host skipped two revisions without reopening")

                    with reopen_pair() as (fresh_lead, fresh_peer):
                        fresh = {"lead": fresh_lead, "peer": fresh_peer}
                        fresh_adapters = {key: NativeSwitchAdapter(native, descriptor, domain) for key, native in fresh.items()}
                        fresh_session, fresh_sync = open_saved_plugin_session(
                            "fresh-discrete-project", fresh_adapters, store, capture_views,
                            lambda _: True, lambda *_: True, bindings=BINDINGS,
                        )
                        try:
                            view = json.loads(fresh_sync.subscribe("all").view.copy_bytes())
                            require(view == {"lead": edited, "peer": edited}
                                    and all(type(value) is type(edited) for value in view.values())
                                    and store.read(PROJECT).bytes.identify() == latest.bytes.identify()
                                    and fresh_lead.render_pcm() == external_lead.render_pcm()
                                    and fresh_peer.render_pcm() == external_peer.render_pcm(),
                                    "fresh reopen did not load the latest typed states and audio")

                            proposal = wire_edit(external.read_catalog("lead"), initial).encode()
                            require(external.apply_change("lead", proposal, request_id="failed-rollback-target") == {
                                "status": "applied", "revision": 6, "value": initial,
                            }, "could not save the state for the failed rollback")
                            latest = store.read(PROJECT)
                            subscription = fresh_sync.subscribe("all")
                            target = external_lead.capture_state()
                            restore = fresh_lead.restore_state

                            def refuse_restore_and_rollback(state):
                                if state == target:
                                    require(restore(state), "the failure fixture did not change the live device")
                                return False

                            with closing(ReferenceParameterClient(
                                fresh_session, lambda _: True, lambda *_: True, lambda *_: True,
                            )) as attached:
                                visible = wire_call(attached, method="list-instances")["instances"]
                                require({entry["instanceId"] for entry in visible} == set(fresh),
                                        "the client did not have access before the session closed")
                                catalog = wire_call(attached, method="read-catalog", instanceId="peer")["catalog"]
                                pending = wire_edit(catalog, initial)
                                with patch.object(fresh_lead, "restore_state", side_effect=refuse_restore_and_rollback):
                                    require(fresh_session.reconcile_saved_checkpoint() == {
                                        "status": "reopen-required", "sessionClosed": True,
                                    }, "a failed rollback left the session open")
                                require(wire_call(attached, method="list-instances") == {"instances": []}
                                        and wire_call(attached, method="read-catalog", instanceId="peer") == {"catalog": None},
                                        "the closed host exposed a live instance or catalog")
                                denied = {"status": "denied"}
                                for method, arguments in (
                                    ("preview-change", {"proposal": pending}),
                                    ("apply-change", {"proposal": pending, "requestId": "closed-apply"}),
                                    ("read-change-receipt", {"requestId": "closed-apply"}),
                                    ("undo-change", {"projectRevision": 1, "requestId": "closed-undo"}),
                                ):
                                    require(wire_call(attached, method=method, instanceId="peer", **arguments) == denied,
                                            f"the closed host did not deny {method}")
                            require(latest.revision == "8" and store.read(PROJECT).bytes.identify() == latest.bytes.identify(),
                                    "the closed host changed the saved archive")
                            try:
                                fresh_sync.read(subscription.subscription_id, subscription.project_revision)
                            except SdkError as error:
                                require(error.diagnostic.code == "SDK.STALE_ARTIFACT", "closed sync returned the wrong error")
                            else:
                                raise RuntimeError("a previous Project Sync subscription survived the failed rollback")

                            _, restored_sync = open_saved_plugin_session(
                                "recovered-discrete-project", fresh_adapters, store, capture_views,
                                lambda _: True, lambda *_: True, bindings=BINDINGS,
                            )
                            try:
                                restored = json.loads(restored_sync.subscribe("all").view.copy_bytes())
                                require(restored == {"lead": initial, "peer": edited}
                                        and all(type(value) is type(edited) for value in restored.values())
                                        and fresh_lead.render_pcm() == external_lead.render_pcm()
                                        and fresh_peer.render_pcm() == external_peer.render_pcm(),
                                        "the next session did not load the last saved values and audio")
                            finally:
                                restored_sync.close()
                        finally:
                            fresh_sync.close()
                finally:
                    before_confirm = None
                    external.close()
                    external_sync.close()
        finally:
            client.close()
            sync.close()

        for label, revoke in (("interrupted", False), ("revoked", True)):
            with closing(_store(directory / f"discrete-write-rollback-{label}.sqlite")) as isolated_store:
                require(isolated_store.replace(PROJECT, None, initial_archive, "seed").revision == "1",
                        "could not seed the write rollback fixture")
                for undo in (False, True):
                    check_unrecoverable_write(natives, adapters, isolated_store, initial, edited, undo=undo, revoke=revoke)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("format", choices=("vst3", "clap"))
    parser.add_argument("mode", choices=("switch", "choice"))
    parser.add_argument("probe")
    parser.add_argument("module")
    args = parser.parse_args()

    def reopen():
        return open_native((args.probe, args.module), clap=args.format == "clap", session=args.mode)

    @contextmanager
    def native_pair():
        with reopen() as lead, reopen() as peer:
            yield lead, peer

    with TemporaryDirectory(prefix="ostf-discrete-checkpoint-") as directory, native_pair() as (lead, peer):
        check_saved_edit(lead, peer, native_pair, Path(directory), choice=args.mode == "choice")
    print(f"{args.format.upper()} {args.mode}: saved edit, fresh reopen, exact Undo and competing-save recovery passed.")
