# SPDX-License-Identifier: MIT
"""Rebind a saved device, then shut down all workers and reopen the OSTFP."""
import argparse
from contextlib import ExitStack, closing
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from check_native_parameter import open_native, require
from immediate_parameter_replay import make_typed_request
from native_parameter_checkpoint_adapter import FileCheckpoint
from native_plugin_state_package import LIMITS, DeviceBinding, NativeState, build_package
from native_state_checkpoint import PROJECT
from ostf_sdk import ByteSequence, SdkError
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


def allow(*_):
    return True


def views(data, _gains):
    return {"project": ByteSequence.capture(data, LIMITS.max_archive_bytes)}


def observe(device):
    return device.capture_state(), device.render_pcm()


def check(paths, clap, path):
    bindings = {key: DeviceBinding("shared-channel", key + "-effect") for key in ("lead", "backing")}

    def start(stack, reopen):
        store = stack.enter_context(closing(FileCheckpoint(path, reopen)))
        devices = {key: stack.enter_context(open_native(paths, clap=clap)) for key in bindings}
        if not reopen:
            states = tuple(NativeState(d.format, d.plugin_id, d.capture_state()) for d in devices.values())
            archive = build_package(states, bindings=tuple(bindings.values()))
            require(store.replace(PROJECT, None, views(archive, {})["project"], "seed").revision == "1", "seed")
        session, sync = open_saved_plugin_session("saved-" + uuid4().hex, devices, store, views,
                                                  allow, allow, bindings=bindings)
        stack.callback(sync.close)
        client = stack.enter_context(closing(ReferenceParameterClient(session, allow, allow, allow)))
        return store, devices, session, client, sync

    with ExitStack() as stack:
        store, devices, session, old, old_sync = start(stack, False)
        source = make_typed_request(old.read_catalog("lead"), 25)
        require(old.apply_change("lead", source, request_id="first")["status"] == "applied", "save lead")
        before = path.read_bytes()
        baseline = {key: observe(device) for key, device in devices.items()}
        candidate = stack.enter_context(open_native(paths, clap=clap))
        initial = observe(candidate)

        def replace(revision):
            return session.replace_saved_instance("lead", devices["lead"], candidate, expected_revision=revision)

        try:
            replace(1)
        except RuntimeError as error:
            require("stale session" in str(error), "unexpected revision rejection")
        else:
            raise AssertionError("stale replacement accepted")
        snapshot = candidate.snapshot
        def broken_snapshot():
            raise OSError("unavailable worker")

        candidate.snapshot = broken_snapshot
        try:
            replace(2)
        except OSError:
            pass
        else:
            raise AssertionError("failed worker accepted")
        finally:
            candidate.snapshot = snapshot
        require(observe(candidate) == initial and old.read_catalog("lead")["projectRevision"] == 2
                and path.read_bytes() == before, "failed handoff changed the project")
        old_sync.subscribe("project")
        fresh, sync = replace(2)
        try:
            old_sync.subscribe("project")
        except SdkError as error:
            require(error.diagnostic.code == "SDK.STALE_ARTIFACT", str(error))
        else:
            raise AssertionError("retired Project Sync still accepts subscriptions")
        require(sync.subscribe("project").project_revision == 1, "fresh project subscription")
        stack.callback(sync.close)
        client = stack.enter_context(closing(ReferenceParameterClient(fresh, allow, allow, allow)))
        require(old.list_instances() == [] and old.undo_change("lead")["status"] == "denied"
                and old.apply_change("lead", source)["status"] == "denied", "old session still active")
        require(client.undo_change("lead")["status"] == "no-undo"
                and client.read_change_receipt("lead", "first")["status"] == "not-found", "old history")
        require(observe(candidate) == baseline["lead"] and observe(devices["backing"]) == baseline["backing"]
                and store.read(PROJECT).revision == "2" and path.read_bytes() == before, "handoff changed project")
        pending = make_typed_request(client.read_catalog("lead"), 50)
        for slot in bindings:
            change = make_typed_request(client.read_catalog(slot), 50)
            require(client.apply_change(slot, change)["status"] == "applied", "edit after handoff")
            require(client.undo_change(slot)["status"] == "applied", "undo after handoff")
        require(sync.project_revision == 5 and store.read(PROJECT).revision == "6"
                and path.read_bytes() == before, "saved Undo or sync revision mismatch")

    with ExitStack() as stack:
        store, devices, session, client, _ = start(stack, True)
        require(client.read_catalog("lead")["projectRevision"] == 1, "expected a fresh session")
        rejected = client.apply_change("lead", pending)
        require(rejected["status"] in ("stale", "wrong-target", "wrong-project"), str(rejected))
        require({key: observe(d) for key, d in devices.items()} == baseline and path.read_bytes() == before
                and store.read(PROJECT).revision == "6", "restart changed saved state or PCM")
        # The sibling commits after the initial checkpoint read, while loading the candidate.
        candidate = stack.enter_context(open_native(paths, clap=clap))
        initial = observe(candidate)
        snapshot = candidate.snapshot
        change = make_typed_request(client.read_catalog("backing"), 50)

        def concurrent_save():
            candidate.snapshot = snapshot
            require(client.apply_change("backing", change)["status"] == "applied", "concurrent edit")
            return snapshot()

        candidate.snapshot = concurrent_save
        try:
            session.replace_saved_instance("lead", devices["lead"], candidate, expected_revision=1)
        except RuntimeError as error:
            require("checkpoint changed during open" in str(error), str(error))
        else:
            raise AssertionError("handoff crossed a concurrent save")
        require(observe(candidate) == initial and store.read(PROJECT).revision == "7"
                and observe(devices["lead"]) == baseline["lead"] and observe(devices["backing"]) != baseline["backing"],
                "failed handoff overwrote concurrent edit")
        require(client.undo_change("backing")["status"] == "applied" and path.read_bytes() == before,
                "lost sibling Undo after concurrent save")
        print(devices["lead"].format, "saved replacement: rollback, fresh grants, Undo, restart and PCM verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("format", choices=["vst3", "clap"])
    parser.add_argument("probe")
    parser.add_argument("module")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        check([args.probe, args.module], args.format == "clap", Path(directory) / "pair.ostfp")
