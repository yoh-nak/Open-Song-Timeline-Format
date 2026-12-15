# SPDX-License-Identifier: MIT
"""Recheck a detached routed frozen-track acceptance bundle with an installed SDK."""

from argparse import ArgumentParser
from base64 import b64decode, b64encode
from fractions import Fraction
from hashlib import file_digest, sha256
from importlib import import_module
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
from shutil import copytree
from struct import pack_into
import sys
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError

live = import_module("check-frozen-routed-live")


def verify_files(root):
    names = set()
    for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, name = line.split("  ", 1)
        member = PurePosixPath(name)
        path = (root / name).resolve(strict=True)
        if (not re.fullmatch(r"[0-9a-f]{64}", expected)
                or not re.fullmatch(r"[A-Za-z0-9._/ -]+", name) or member.as_posix() != name
                or member.is_absolute() or ".." in member.parts or name in names or not path.is_relative_to(root)):
            raise ValueError("Invalid acceptance checksum entry.")
        with path.open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != expected:
                raise ValueError(f"Acceptance file differs from its checksum: {name}")
        names.add(name)
    if "acceptance.json" not in names:
        raise ValueError("The acceptance manifest must be covered by the checksum list.")
    for folder, label in (("transit-switch", "Transit"), ("reaper-switch", "REAPER"),
                          ("reaper-vst3-switch", "REAPER VST3")):
        if any(path.relative_to(root).as_posix() not in names
               for path in (root / folder).rglob("*") if path.is_file()):
            raise ValueError(f"The {label} switch capture must be covered by the checksum list.")
    return len(names)


def verify_relocation(root, suite_sha256):
    record = json.loads((root / "capture-relocation.json").read_bytes())
    seek = "originalSeekReportSha256" in record
    projects = {f"evidence/refused/{phase}.project" for phase in ("first", "reopen")}
    if seek:
        projects.update(f"daw-seek/{phase}{suffix}" for phase in ("seek-stale", "seek-current")
                        for suffix in (".rpp", "-completed.rpp"))
    if "originalReaperSwitchReportSha256" in record:
        projects.update(f"reaper-switch/{size}/{stage}.rpp"
                        for size in ("128", "1024") for stage in ("before", "after"))
    if "originalReaperVst3ReportSha256" in record:
        projects.update(f"reaper-vst3-switch/{size}/{stage}.rpp"
                        for size in ("128", "1024") for stage in ("before", "after", "restored/restored"))
    if (record["format"] != "OSTF-FrozenCaptureRelocation-1" or record["suiteSha256"] != suite_sha256
            or set(record["files"]) != projects):
        raise ValueError("The relocation record differs from the bundled capture scope.")
    for name in sorted(projects):
        payload = (root / name).read_bytes()
        if sha256(payload).hexdigest() != record["files"][name]["relocatedSha256"]:
            raise ValueError(f"Relocated project differs from its capture record: {name}")
        text = payload.decode("utf-8")
        media = re.findall(r'(?m)^[ \t]+FILE "([^"\r\n]+)"\r?$', text)
        if name.startswith("daw-seek/"):
            allowed = {"lead.wav", "peer.wav"}
        elif name.startswith(("reaper-switch/", "reaper-vst3-switch/")):
            allowed = {"lead.wav"}
        else:
            allowed = {"media-1.wav", "media-2.wav"}
        if (set(media) != allowed or re.search(r'(?im)^[ \t]*[A-Z0-9_]+[ \t]+"(?:[A-Z]:[/\\]|[/\\])', text)
                or any(not (root / name).with_name(asset).is_file() for asset in media)):
            raise ValueError(f"Relocated media references are invalid: {name}")
    return record


def replay_seek(root, suite_sha256, relocation):
    checker = import_module("check-frozen-daw-mixer-live")
    capture = root / "daw-seek"
    original_bytes = (capture / "original-result.json").read_bytes()
    if sha256(original_bytes).hexdigest() != relocation["originalSeekReportSha256"]:
        raise ValueError("The original seek report differs from the reviewed observation hash.")
    original = json.loads(original_bytes)
    if original["sourceSuiteSha256"] != relocation["sourceSuiteSha256"]:
        raise ValueError("The original seek report refers to another reviewed source.")
    original["sourceSuiteSha256"] = suite_sha256
    for phase, result in original["phases"].items():
        for field, suffix in (("projectSha256", ".rpp"), ("completedProjectSha256", "-completed.rpp")):
            record = relocation["files"][f"daw-seek/{phase}{suffix}"]
            if result[field] != record["originalSha256"]:
                raise ValueError(f"The original {phase} project differs from the reviewed report.")
            result[field] = record["relocatedSha256"]
        relative_route = f'fixture/{phase}/{result["projectSha256"]}'
        observation = result["seek"]
        observation["binding"]["routeId"] = relative_route
        for key in ("previousReceipt", "preparedReceipt", "retainedReceipt"):
            observation[key]["binding"]["routeId"] = relative_route
    observed = checker.verify(root / "evidence", suite_sha256, capture, seek=True)
    if observed != original:
        raise ValueError("The seek comparison changed after relocating project paths.")
    return observed


def check_transit_project_paths(capture):
    def check(value):
        if isinstance(value, dict):
            for child in value.values():
                check(child)
        elif isinstance(value, list):
            for child in value:
                check(child)
        elif isinstance(value, str):
            path = PureWindowsPath(value)
            if path.drive or path.root or ".." in path.parts:
                raise ValueError("The Transit switch project contains a machine-specific path.")

    for project in sorted(capture.glob("*.transit")):
        value = json.loads(project.read_bytes())
        check(value)
        for source in value["sources"]:
            path = source["path"]
            if path not in ("Audio Files/lead.wav", "Audio Files/peer.wav") or not (capture / path).is_file():
                raise ValueError("The Transit switch project has an invalid media reference.")


def replay_transit_switch(root, suite_sha256, relocation):
    checker = import_module("check-frozen-transit-active-switch")
    capture = root / "transit-switch"
    check_transit_project_paths(capture)
    original_bytes = (capture / "original-result.json").read_bytes()
    if sha256(original_bytes).hexdigest() != relocation["originalTransitSwitchReportSha256"]:
        raise ValueError("The original Transit switch report differs from the reviewed observation hash.")
    original = json.loads(original_bytes)
    if original["suiteSha256"] != relocation["sourceSuiteSha256"]:
        raise ValueError("The Transit switch report refers to another reviewed source.")
    original["suiteSha256"] = suite_sha256
    evidence = root / "evidence"
    observed = checker.verify(evidence, suite_sha256, capture)
    if observed != original:
        raise ValueError("The Transit switch comparison changed in the detached capture.")
    with TemporaryDirectory(prefix="ostf-transit-switch-negative-") as directory:
        modified = Path(directory) / "capture"
        copytree(capture, modified)
        entry, = observed["runs"]["switch"]["nativeEntryFrames"]
        for prefix in ("mix", "source-select"):
            path, trace = checker.seek.playing_trace(modified / "switch", prefix)
            offset, = (start for start, time in trace["playingTimeline"]["blocks"]
                       if round(Fraction(time * checker.audio.RATE, checker.seek.CLAP_SECTIME_FACTOR)) == entry)
            pcm = path.with_suffix(".f32")
            payload = bytearray(pcm.read_bytes())
            pack_into("<f", payload, offset * 8, 0.45)
            pcm.write_bytes(payload)
        try:
            checker.verify(evidence, suite_sha256, modified)
        except ValueError as error:
            if str(error) != f"Callback at frame {entry} did not match either complete source.":
                raise
        else:
            raise ValueError("The Transit switch replay accepted a sample from neither source.")
    return observed


def replay_reaper_switch(root, suite_sha256, relocation, selector_format="clap"):
    checker = import_module("check-frozen-reaper-clap-switch")
    vst3 = selector_format == "vst3"
    capture = root / ("reaper-vst3-switch" if vst3 else "reaper-switch")
    evidence = root / "evidence"
    original_bytes = (capture / "original-result.json").read_bytes()
    report_key = "originalReaperVst3ReportSha256" if vst3 else "originalReaperSwitchReportSha256"
    if sha256(original_bytes).hexdigest() != relocation[report_key]:
        raise ValueError("The original REAPER switch report differs from the reviewed observation hash.")
    original = json.loads(original_bytes)
    if original["sourceSuiteSha256"] != relocation["sourceSuiteSha256"]:
        raise ValueError("The REAPER switch report refers to another reviewed source.")
    original["sourceSuiteSha256"] = suite_sha256
    for size, run in original["runs"].items():
        for stage, digest in run["projectSha256"].items():
            key = "restored/restored" if stage == "restored" else stage
            record = relocation["files"][f"{capture.name}/{size}/{key}.rpp"]
            if digest != record["originalSha256"]:
                raise ValueError("The original REAPER switch project differs from its reviewed report.")
            run["projectSha256"][stage] = record["relocatedSha256"]
        state = checker.routes.read(capture / size / "native-state.b64", 1024)
        if b64decode(state, validate=True) != checker.active.native.approved_fixture_state(evidence):
            raise ValueError("The packaged instrument state differs from the reviewed switch fixture.")
    observed = checker.verify(evidence, suite_sha256, capture, selector_format)
    if observed != original:
        raise ValueError("The REAPER switch comparison changed after relocating project paths.")
    with TemporaryDirectory(prefix="ostf-reaper-switch-negative-") as directory:
        modified = Path(directory) / "capture"
        copytree(capture, modified)
        project = modified / "128/after.rpp"
        data = project.read_bytes()
        route = b"AUXRECV 2 0 1 0 0 0 0 0 2 "
        if data.count(route) != 1:
            raise ValueError("The REAPER switch test did not find exactly one alternate stereo route.")
        project.write_bytes(data.replace(route, b"AUXRECV 2 0 1 0 0 0 0 0 0 "))
        try:
            checker.verify(evidence, suite_sha256, modified, selector_format)
        except ValueError as error:
            if str(error) != "The two stereo inputs must reach separate pin pairs with no direct source output.":
                raise
        else:
            raise ValueError("The REAPER switch replay accepted merged stereo inputs.")
        if vst3:
            project.write_bytes(data)
            project = modified / "128/restored/restored.rpp"
            restored = project.read_bytes()
            original_state = bytes.fromhex("0c000000010000005044535301000000000000000c00000000000000504453530100000000000000")
            saved = b64encode(original_state)
            if restored.count(saved) != 1:
                raise ValueError("The VST3 restore test did not find exactly one controller state.")
            changed = original_state[:-1] + b"\x01"
            project.write_bytes(restored.replace(saved, b64encode(changed)))
            try:
                checker.verify(evidence, suite_sha256, modified, selector_format)
            except ValueError as error:
                if str(error) != "The saved VST3 class, selector state or active slot differs.":
                    raise
            else:
                raise ValueError("The VST3 restore replay accepted corrupted controller state.")
    return observed


def replay(root, suite_sha256):
    evidence = root / "evidence"
    primary, peer = root / "reaper", root / "transit"
    offline = live.routes.verify(evidence, suite_sha256)
    observed = live.verify(evidence, suite_sha256, primary, peer)
    with TemporaryDirectory(prefix="ostf-frozen-negative-") as directory:
        modified = Path(directory) / "reaper"
        copytree(primary, modified)
        capture = modified / "restore/callback.f32le"
        block_bytes = live.audio.FRAMES * 8
        data = capture.read_bytes()
        # Replace only the peer-only cycle with stereo digital silence.
        capture.write_bytes(data[:block_bytes] + bytes(block_bytes) + data[2 * block_bytes:])
        try:
            live.verify(evidence, suite_sha256, modified, peer)
        except ValueError as error:
            if not str(error).startswith("restore: the live mix differs from the reviewed lead and peer"):
                raise
        else:
            raise ValueError("The live replay accepted the removed peer-only cycle.")
    report = {"offline": offline, "live": observed, "negative": {"silencedPeerCycle": "rejected"}}
    if (root / "capture-relocation.json").exists():
        relocation = verify_relocation(root, suite_sha256)
        if "originalSeekReportSha256" in relocation:
            report["dawSeek"] = replay_seek(root, suite_sha256, relocation)
        if "originalTransitSwitchReportSha256" in relocation:
            report["transitSwitch"] = replay_transit_switch(root, suite_sha256, relocation)
            report["negative"]["transitMixedBlock"] = "rejected"
        if "originalReaperSwitchReportSha256" in relocation:
            report["reaperSwitch"] = replay_reaper_switch(root, suite_sha256, relocation)
            report["negative"]["reaperMergedInputs"] = "rejected"
        if "originalReaperVst3ReportSha256" in relocation:
            report["reaperVst3Switch"] = replay_reaper_switch(root, suite_sha256, relocation, "vst3")
            report["negative"]["reaperVst3MergedInputs"] = "rejected"
            report["negative"]["reaperVst3CorruptControllerState"] = "rejected"
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        root = args.directory.resolve(strict=True)
        count = verify_files(root)
        manifest = json.loads((root / "acceptance.json").read_bytes())
        if (manifest["format"] != "OSTF-FrozenRoutedAcceptance-1" or manifest["sdkVersion"] != SDK_VERSION):
            raise ValueError("Use the SDK version declared in the bundled manifest.")
        report = replay(root, manifest["suiteSha256"])
        if report != json.loads((root / "verified-result.json").read_bytes()):
            raise ValueError("Replay differs from the saved acceptance results.")
        print(json.dumps({"status": "verified", "files": count, "sdkVersion": SDK_VERSION, **report}, indent=2))
    except (EOFError, KeyError, OSError, TypeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not replay frozen acceptance: {error}\n")


if __name__ == "__main__":
    main()
