# SPDX-License-Identifier: MIT
"""Exercise host-owned slot replacement with real native parameter workers."""
import argparse
from contextlib import ExitStack, closing

from check_native_parameter import open_native, require
from immediate_parameter_replay import make_typed_request
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


def check(paths, clap):
    def allow(*_):
        return True

    with ExitStack() as live:
        sibling = live.enter_context(open_native(paths, clap=clap))
        untouched = (sibling.capture_state(), sibling.render_pcm())
        with open_native(paths, clap=clap) as old:
            session = ReferencePluginSession("live-mix", {"lead": old, "backing": sibling}, allow, allow)
            client = live.enter_context(closing(ReferenceParameterClient(session, allow, allow, allow)))
            observer = session.open_client(allow, allow)
            live.callback(session.close_client, observer)
            require(len(session.poll_catalog_changes(caller_scope=observer)["updated"]) == 2, "initial discovery")
            source = make_typed_request(client.read_catalog("lead"), 25)
            result = client.apply_change("lead", source, request_id="first")
            require(result["status"] == "applied" and result["revision"] == 2, "first edit")
            pending = make_typed_request(client.read_catalog("lead"), 50)
            require(client.preview_change("lead", pending)["status"] == "checked", "preview")
            new = live.enter_context(open_native(paths, clap=clap))
            # Identical product, parameter ID, catalog revision AND current value.
            require(new.compare_and_set(new.catalog_revision, "gain", new.snapshot()["parameters"][0]["value"],
                                        25)["status"] == "applied", "prepare matching replacement")
            baseline = (new.capture_state(), new.render_pcm())
            require(baseline == (old.capture_state(), old.render_pcm()), "matching fixture state")
            require(session.replace_live_instance("lead", old, new, expected_revision=2) ==
                    {"status": "replaced", "revision": 3}, "host replacement")
        # The first process is gone. No operation below may access it.
        changes = session.poll_catalog_changes(caller_scope=observer)
        require(changes["removed"] == ["lead"] and not changes["updated"], "scope invalidation")
        require([x["instanceId"] for x in client.list_instances()] == ["backing"], "inherited discovery")
        require(client.read_catalog("lead") is None and
                client.read_change_receipt("lead", "first") == {"status": "denied"} and
                client.apply_change("lead", pending) == {"status": "denied"} and
                client.undo_change("lead") == {"status": "denied"}, "inherited authority")
        fresh = live.enter_context(closing(ReferenceParameterClient(session, allow, allow, allow)))
        require(fresh.apply_change("lead", pending)["status"] == "stale", "old proposal accepted")
        require(fresh.read_change_receipt("lead", "first") == {"status": "not-found"} and
                fresh.undo_change("lead")["status"] == "no-undo", "inherited history")
        require((new.capture_state(), new.render_pcm()) == baseline and new.applications == [25],
                "stale operation reached new device")
        for owner, slot in ((client, "backing"), (fresh, "lead")):
            proposal = make_typed_request(owner.read_catalog(slot), 50)
            require(owner.apply_change(slot, proposal, request_id="first")["status"] == "applied", "new edit")
            require(owner.undo_change(slot)["status"] == "applied", "new undo")
            require((new.capture_state(), new.render_pcm()) == baseline and
                    (sibling.capture_state(), sibling.render_pcm()) == untouched, "failed state or PCM restore")
        require(fresh.read_catalog("lead")["projectRevision"] == 7, "unexpected revision")
        print(new.format, "live replacement: retired grant, receipt, proposal and Undo; both PCM streams restored")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("format", choices=["vst3", "clap"])
    parser.add_argument("probe")
    parser.add_argument("module")
    args = parser.parse_args()
    check([args.probe, args.module], args.format == "clap")
