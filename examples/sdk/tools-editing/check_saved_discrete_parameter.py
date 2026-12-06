"""Persist a typed native edit to OSTFP and reopen it through the common host."""

from argparse import ArgumentParser
from contextlib import closing, contextmanager
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from check_native_parameter import open_native, require
from check_native_switch import NativeSwitchAdapter, discrete_mapping
from native_plugin_state_package import DeviceBinding, LIMITS, NativeState, PRODUCTION, build_package, read_bound_states
from native_state_checkpoint import PROJECT, _store
from ostf_sdk import ByteSequence, ProjectSyncClient
from parameter_pipe import decode_parameter_json, dispatch_parameter_frame, encode_parameter_reply
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


BINDINGS = {
    "lead": DeviceBinding("lead-channel", "lead-effect"),
    "peer": DeviceBinding("peer-channel", "peer-effect"),
}


def capture_views(_archive, values):
    return {"all": ByteSequence.capture(json.dumps(values).encode(), 4096)}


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
    with closing(_store(directory / "discrete.sqlite")) as store:
        initial_archive = ByteSequence.capture(original, LIMITS.max_archive_bytes)
        require(store.replace(PROJECT, None, initial_archive, "seed").revision == "1", "seed did not save")
        session, sync = open_saved_plugin_session(
            "discrete-project", adapters, store, capture_views, lambda _: True, lambda *_: True, bindings=BINDINGS,
        )
        client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True)
        watcher = ProjectSyncClient(sync.subscribe("all"))

        def call(method, **arguments):
            frame = json.dumps({"method": method, "instanceId": "lead", **arguments}).encode() + b"\n"
            return decode_parameter_json(encode_parameter_reply(dispatch_parameter_frame(client, frame)).encode("ascii"))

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
            proposal = json.dumps({
                "revision": 1, "operation": "set-typed-plugin-parameter", "target": "plugin-parameter",
                "input": {**{key: catalog[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")},
                          "parameterId": descriptor["id"], "before": initial, "after": edited},
            })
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
        finally:
            client.close()
            sync.close()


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
    print(f"{args.format.upper()} {args.mode}: saved typed edit, fresh OSTFP reopen, Project Sync and exact Undo passed.")
