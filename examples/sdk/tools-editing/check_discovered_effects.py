# SPDX-License-Identifier: MIT
"""Independent mixed VST3/CLAP discovery and recovery consumer."""
import argparse
from contextlib import closing
from functools import partial
from pathlib import Path
from tempfile import TemporaryDirectory

from check_native_parameter import open_native, require
from check_saved_replacement import allow, observe, views
from discovered_effects import EffectInventory, open_discovered_session
from immediate_parameter_replay import make_typed_request
from native_parameter_checkpoint_adapter import FileCheckpoint
from native_plugin_state_package import NativeState, build_package, fixture_binding
from native_state_checkpoint import PROJECT
from plugin_parameter_host import ReferenceParameterClient


def check(path, factories):
    bindings = {key: fixture_binding(key) for key in factories}
    states, baseline, original_values = [], {}, {}
    for key, factory in factories.items():
        with factory() as worker:
            baseline[key] = observe(worker)
            original_values[key] = worker.snapshot()["parameters"][0]["value"]
            states.append(NativeState(key, worker.plugin_id, baseline[key][0]))
    archive = build_package(tuple(states))
    with closing(FileCheckpoint(path, False)) as store:
        require(store.replace(PROJECT, None, views(archive, {})["project"], "seed").revision == "1", "seed")

    def broken():
        raise FileNotFoundError("worker removed")

    def client(host):
        return closing(ReferenceParameterClient(host.session, allow, allow, allow))

    complete = EffectInventory(factories)
    for missing, sibling in (("vst3", "clap"), ("clap", "vst3")):
        partial_scan = EffectInventory({"other": factories[sibling], "removed": broken})
        require(partial_scan.failures == {"removed": "FileNotFoundError"}, "lost scan diagnostic")
        with closing(FileCheckpoint(path, True)) as store, open_discovered_session(
                store, bindings, partial_scan, views, allow, allow) as host, client(host) as old:
            require(host.unresolved == {missing: "not-found"} and old.read_catalog(missing) is None, "missing")
            change = make_typed_request(old.read_catalog(sibling), 25)
            require(old.apply_change(sibling, change)["status"] == "applied", "sibling edit")
            edited = path.read_bytes()
            active = observe(host.workers[sibling])
            duplicate = EffectInventory({"a": factories[missing], "b": factories[missing]})
            require(host.recover(missing, duplicate, expected_revision=2) == "ambiguous", "ambiguous")
            for second, expected in ((broken, "load-failed"), (factories[sibling], "identity-changed")):
                attempts = iter((factories[missing], second))
                changed = EffectInventory({"changed": lambda: next(attempts)()})
                require(host.recover(missing, changed, expected_revision=2) == expected, expected)
            try:
                host.recover(missing, complete, expected_revision=1)
            except RuntimeError as error:
                require("stale session" in str(error), str(error))
            else:
                raise AssertionError("stale recovery accepted")
            require(old.read_catalog(sibling)["projectRevision"] == 2 and path.read_bytes() == edited,
                    "failed recovery mutated project")
            require(old.undo_change(sibling)["status"] == "applied" and path.read_bytes() == archive,
                    "failed recovery lost Undo")
            change = make_typed_request(old.read_catalog(sibling), 25)
            require(old.apply_change(sibling, change)["status"] == "applied", "second edit")
            saved = path.read_bytes()
            require(host.recover(missing, complete, expected_revision=4) == "recovered", "recovery")
            require(not old.list_instances() and not host.unresolved and path.read_bytes() == saved
                    and observe(host.workers[missing]) == baseline[missing]
                    and observe(host.workers[sibling]) == active, "recovery state")
            with client(host) as fresh:
                require(len(fresh.list_instances()) == 2, "fresh grants")
        with closing(FileCheckpoint(path, True)) as store, open_discovered_session(
                store, bindings, complete, views, allow, allow) as host, client(host) as fresh:
            require(not host.unresolved and observe(host.workers[sibling]) == active
                    and observe(host.workers[missing]) == baseline[missing], "restart PCM")
            change = make_typed_request(fresh.read_catalog(sibling), original_values[sibling])
            require(fresh.apply_change(sibling, change)["status"] == "applied"
                    and observe(host.workers[sibling]) == baseline[sibling], "restore sibling")
            archive = path.read_bytes()
            print(missing, "discovery: missing, ambiguous, changed, stale, recovery, restart PCM verified")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vst3", nargs=2)
    parser.add_argument("clap", nargs=2)
    args = parser.parse_args()
    with TemporaryDirectory() as directory:
        check(Path(directory) / "mix.ostfp", {"vst3": partial(open_native, args.vst3, clap=False),
                                              "clap": partial(open_native, args.clap, clap=True)})
