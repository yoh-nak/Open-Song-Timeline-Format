# SPDX-License-Identifier: MIT
"""Open a saved project with unavailable effects, edit its sibling and recover."""
import argparse
from contextlib import ExitStack, closing
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from uuid import uuid4

from check_native_parameter import open_native, require
from check_saved_replacement import allow, observe, views
from immediate_parameter_replay import make_typed_request
from native_parameter_checkpoint_adapter import FileCheckpoint
from native_plugin_state_package import DeviceBinding, NativeState, build_package, read_bound_states
from native_state_checkpoint import PROJECT
from plugin_parameter_host import ReferenceParameterClient
from saved_parameter_backend import open_saved_plugin_session


def check(paths, clap, directory):
    bindings = {key: DeviceBinding("shared-channel", key + "-effect") for key in ("lead", "backing")}
    with open_native(paths, clap=clap) as worker:
        backing = NativeState(worker.format, worker.plugin_id, worker.capture_state())
        before = worker.snapshot()["parameters"][0]["value"]
        require(worker.compare_and_set(worker.catalog_revision, "gain", before, 25)["status"] == "applied", "seed")
        lead = NativeState(worker.format, worker.plugin_id, worker.capture_state())
        baseline = observe(worker)

    def connect(session):
        return stack.enter_context(closing(ReferenceParameterClient(session, allow, allow, allow)))

    for policy in ("reportAndPreserve", "preserveAndBypass", "preserveAndSilence"):
        path = directory / (policy + ".ostfp")
        saved = (replace(bindings["lead"], on_unavailable=policy), bindings["backing"])
        archive = build_package((lead, backing), bindings=saved)
        with ExitStack() as stack:
            store = stack.enter_context(closing(FileCheckpoint(path, False)))
            require(store.replace(PROJECT, None, views(archive, {})["project"], "seed").revision == "1", "save")
            sibling = stack.enter_context(open_native(paths, clap=clap))
            session, sync = open_saved_plugin_session("offline-" + uuid4().hex, {"lead": None, "backing": sibling},
                                                       store, views, allow, allow, bindings=bindings)
            stack.callback(sync.close)
            report, = session.unavailable_effects
            require((report.instance_id, report.channel_id, report.device_id, report.format, report.plugin_id,
                     report.state_sha256, report.on_unavailable) ==
                    ("lead", "shared-channel", "lead-effect", lead.format, lead.plugin_id,
                     sha256(lead.data).hexdigest(), policy), "wrong unavailable report")
            client = connect(session)
            require([item["instanceId"] for item in client.list_instances()] == ["backing"]
                    and client.read_catalog("lead") is None and client.undo_change("lead")["status"] == "denied",
                    "missing device received a grant")
            change = make_typed_request(client.read_catalog("backing"), 50)
            require(client.apply_change("backing", change)["status"] == "applied", "sibling edit")
            require(read_bound_states(path.read_bytes(), bindings)["lead"] == lead, "lost missing effect")
            require(client.undo_change("backing")["status"] == "applied" and path.read_bytes() == archive,
                    "exact Undo failed")
            change = make_typed_request(client.read_catalog("backing"), 50)
            require(client.apply_change("backing", change)["status"] == "applied", "save sibling")
            edited = path.read_bytes()
            expected = observe(sibling)

        with ExitStack() as stack:
            store = stack.enter_context(closing(FileCheckpoint(path, True)))
            session, sync = open_saved_plugin_session("offline-" + uuid4().hex, dict.fromkeys(reversed(bindings)),
                                                       store, views, allow, allow, bindings=bindings)
            stack.callback(sync.close)
            old = connect(session)
            require(not old.list_instances() and session.unavailable_effects[0] == report
                    and len(session.unavailable_effects) == 2, "offline restart")
            restored = stack.enter_context(open_native(paths, clap=clap))
            restored.plugin_id = "wrong.product"
            try:
                session.replace_saved_instance("lead", None, restored, expected_revision=1)
            except ValueError as error:
                require("identity" in str(error), str(error))
            else:
                raise AssertionError("accepted an unrelated product")
            restored.plugin_id = lead.plugin_id
            session, sync = session.replace_saved_instance("lead", None, restored, expected_revision=1)
            stack.callback(sync.close)
            interim = connect(session)
            require(observe(restored) == baseline and len(session.unavailable_effects) == 1
                    and interim.read_catalog("backing") is None, "partial recovery")
            sibling = stack.enter_context(open_native(paths, clap=clap))
            session, sync = session.replace_saved_instance("backing", None, sibling, expected_revision=1)
            stack.callback(sync.close)
            fresh = connect(session)
            require(not interim.list_instances() and not session.unavailable_effects
                    and len(fresh.list_instances()) == 2 and path.read_bytes() == edited
                    and store.read(PROJECT).revision == "4" and observe(restored) == baseline
                    and observe(sibling) == expected, "recovery modified the saved mix")
            change = make_typed_request(fresh.read_catalog("lead"), 75)
            require(fresh.apply_change("lead", change)["status"] == "applied"
                    and fresh.undo_change("lead")["status"] == "applied" and path.read_bytes() == edited,
                    "recovered effect not editable")
            print(lead.format, policy, "offline edit, exact Undo and staged recovery verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("format", choices=["vst3", "clap"])
    parser.add_argument("probe")
    parser.add_argument("module")
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        check([args.probe, args.module], args.format == "clap", Path(directory))
