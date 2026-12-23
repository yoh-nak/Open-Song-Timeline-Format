# SPDX-License-Identifier: MIT
"""Discover native gain fixtures in a private installation tree and reopen an OSTFP."""
import argparse
from contextlib import closing
from functools import partial
from unittest.mock import Mock
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory

from check_native_parameter import open_native, require
from check_saved_replacement import allow, observe, views
from discovered_effects import open_discovered_session
from effect_roots import scan_effect_roots
from native_parameter_checkpoint_adapter import FileCheckpoint
from native_plugin_state_package import NativeState, build_package, fixture_binding
from native_state_checkpoint import PROJECT


def check(directory, paths):
    root = directory / "Audio Plug-Ins"
    vendor = root / "Vendor"
    vendor.mkdir(parents=True)
    installed, baseline, states = {}, {}, []
    bindings = {key: fixture_binding(key) for key in paths}
    for key, (probe, module) in paths.items():
        with open_native((probe, module), clap=key == "clap") as worker:
            baseline[key] = observe(worker)
            states.append(NativeState(key, worker.plugin_id, baseline[key][0]))
        target = vendor / module.name
        installed[key] = target
        (shutil.copytree if module.is_dir() else shutil.copy2)(module, target)
    archive = build_package(tuple(states))
    (vendor / "ignored.txt").write_bytes(b"not a module")
    def scans():
        return scan_effect_roots([root, vendor, root])

    scan = scans()
    require(not scan.issues and len(scan.candidates) == 2, str(scan.issues))

    def approve(result):
        return {candidate: partial(open_native, (paths[candidate.format][0], candidate.path),
                                   clap=candidate.format == "clap")
                for candidate in result.candidates if candidate.path == installed[candidate.format]}

    require(not scan.inventory({}).failures, "empty inventory")
    path = directory / "mix.ostfp"
    with closing(FileCheckpoint(path, False)) as store:
        require(store.replace(PROJECT, None, views(archive, {})["project"], "seed").revision == "1", "seed")
        approved = {candidate: Mock(side_effect=factory) for candidate, factory in approve(scan).items()}
        complete = scan.inventory(approved)
        require(all(factory.call_count == 1 for factory in approved.values()), "expected one probe per candidate")
        for key, target in installed.items():
            parked = directory / target.name
            target.rename(parked)
            absent = scans()
            require(len(absent.candidates) == 1, "removed module still present")
            with open_discovered_session(store, bindings, absent.inventory(approve(absent)),
                                         views, allow, allow) as host:
                require(host.unresolved == {key: "not-found"}, "wrong missing module")
                target.write_bytes(b"unapproved replacement")
                require(host.recover(key, complete, expected_revision=1) == "load-failed", "changed approval")
                require(all(factory.call_count == 1 for factory in approved.values()), "changed file executed")
                changed = scans()
                try:
                    changed.inventory(approve(scan))
                except ValueError as error:
                    require("outside scan" in str(error), "unexpected rejection")
                else:
                    raise AssertionError("stale approval accepted")
                target.unlink()
                parked.rename(target)
                refreshed = scans()
                require(host.recover(key, refreshed.inventory(approve(refreshed)), expected_revision=1)
                        == "recovered", "recovery failed")
                require({k: observe(w) for k, w in host.workers.items()} == baseline
                        and path.read_bytes() == archive and store.read(PROJECT).revision == "1", "changed mix")
                print(key, "folder discovery: removal, stale approval, rescan, state and PCM verified")
    bundle = vendor / "Sample.vst3" / "Contents"
    bundle.mkdir(parents=True)
    resource = bundle / "nested.clap"
    resource.write_bytes(b"one")
    first = scans()
    resource.write_bytes(b"two")
    require(len(first.candidates) == 3 and first != scans(), "bundle contents not bound")
    deep = directory / "deep"
    deep.joinpath(*(["folder"] * 16)).mkdir(parents=True)
    require(scan_effect_roots([deep]).issues[0][1] == "root-depth", "unbounded traversal")
    try:
        scan_effect_roots([Path("relative")])
    except ValueError:
        pass
    else:
        raise AssertionError("relative root accepted")
    failed = scan_effect_roots([root, directory / "missing"])
    require(bool(failed.issues), "missing root ignored")
    try:
        failed.inventory({})
    except ValueError as error:
        require("incomplete scan" in str(error), "unexpected scan error")
    else:
        raise AssertionError("partial inventory accepted")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vst3", type=Path, nargs=2)
    parser.add_argument("clap", type=Path, nargs=2)
    args = parser.parse_args()
    with TemporaryDirectory() as temp:
        check(Path(temp).resolve(), {"vst3": args.vst3, "clap": args.clap})
