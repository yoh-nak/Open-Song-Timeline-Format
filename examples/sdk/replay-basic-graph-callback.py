# SPDX-License-Identifier: MIT
"""Replay one retained PCM observation without loading the host or plug-in."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
import re
from shutil import copyfile
from zipfile import BadZipFile

from adoption_bundle_inventory import check_archive, check_inventory, file_identity

callback = import_module("check-basic-graph-callback")
ALIGNMENT = {
    "timeline": "clap-playing-timeline",
    "seek": "clap-forward-seek",
    "loop": "clap-loop-clock",
    "bypass": "clap-downstream-tap",
}


def evidence_file(directory, name):
    path = directory / name
    if directory.is_symlink() or path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected an ordinary evidence file for {name}.")
    return path


def receipt_identity(value):
    if (not isinstance(value, dict) or set(value) != {"sha256", "byteLength"}
            or type(value["byteLength"]) is not int or value["byteLength"] <= 0
            or not isinstance(value["sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", value["sha256"])):
        raise ValueError("Invalid recorded source identity.")
    return value


def frame_range(value):
    if not isinstance(value, list) or len(value) != 2 or any(type(item) is not int for item in value):
        raise ValueError("Expected a recorded range with two project frames.")
    return value


def replay(case, directory, *, sources=None):
    receipt = evidence_file(directory, "report.json")
    trace = evidence_file(directory, "trace.json")
    dry = evidence_file(directory, "dry.wav")
    report = json.loads(callback.reader.read_bounded(receipt, 32_000))
    if (not isinstance(report, dict) or report.get("status") != "matched" or report.get("independentHosts") is not False
            or not isinstance(report.get("captures"), list) or len(report["captures"]) != 1):
        raise ValueError("Expected one matching recorded capture.")
    saved = report["captures"][0]
    if type(saved["sampleRateHz"]) is not int or not 1 <= saved["sampleRateHz"] <= 768_000:
        raise ValueError("Invalid recorded sample rate.")
    comparison = saved["pcmComparison"]
    if not isinstance(comparison, dict) or comparison.get("alignment") != ALIGNMENT[case]:
        raise ValueError(f"The receipt is not a {case} observation.")
    source = {name: receipt_identity(saved.get(name)) for name in ("host", "module", "project")}
    options = {}
    if case == "timeline":
        options["use_timeline"] = True
    elif case == "seek":
        options["use_seek"] = True
    elif case == "loop":
        options["loop_range"] = frame_range(comparison["loop"]["projectRange"])
    else:
        source["bypassedEffect"] = receipt_identity(saved.get("bypassedEffect"))
        options["bypass_window"] = frame_range(comparison["bypass"]["requestedProjectRange"])
        tolerance = comparison["bypass"]["toleranceFrames"]
        if type(tolerance) is not int or tolerance < 0:
            raise ValueError("Invalid recorded bypass tolerance.")
        options["bypass_tolerance"] = tolerance
    identity_scope = "recorded-source-identities-not-reopened"
    if sources is not None:
        for role, path in zip(("host", "module", "project"), sources, strict=True):
            expected = source[role]
            if (path.is_symlink() or not path.is_file() or path.stat().st_size != expected["byteLength"]
                    or callback.playback.binary_identity(path) != expected):
                raise ValueError(f"Supplied {role} bytes differ from the recorded source identity.")
        identity_scope = "supplied-host-module-project-matched"
    trace_data = json.loads(callback.reader.read_bounded(trace, 256_000))
    name = trace_data["callbackPcm"]["file"]
    if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_-]+\.f32", name):
        raise ValueError("Invalid retained PCM sidecar filename.")
    pcm = evidence_file(directory, name)
    observed = callback.replay_capture(dry, trace, pcm, saved["sampleRateHz"], **options)
    # Round-trip numeric block-size keys to the JSON representation in the receipt.
    observed = json.loads(json.dumps(observed))
    if any(saved.get(key) != value for key, value in observed.items()):
        raise ValueError("Replayed timing, inputs or PCM differ from the recorded result.")
    if (observed["pcmComparison"]["firstDifference"] is not None
            or observed["callbackTiming"]["status"] != "matched"):
        raise ValueError("The capture does not meet the PCM and callback-period conditions.")
    return {
        "case": case, "status": "evidence-matched", "sourceIdentities": source,
        "identityScope": identity_scope,
        "observation": observed,
    }, (receipt, trace, dry, pcm)


def compare_timelines(first, second, *, compare_hosts=False, retain=None, first_sources=None, second_sources=None):
    """Compare one frame-domain stimulus across sample rates or recorded hosts."""
    captures = [(*replay("timeline", directory, sources=sources), sources)
                for directory, sources in ((first, first_sources), (second, second_sources))]
    captures.sort(key=lambda item: (item[0]["observation"]["sampleRateHz"],
                                    item[0]["sourceIdentities"]["host"]["sha256"]))
    (left, left_files, left_sources), (right, right_files, right_sources) = captures
    a, b = left["observation"], right["observation"]
    same_rate = a["sampleRateHz"] == b["sampleRateHz"]
    same_host = left["sourceIdentities"]["host"] == right["sourceIdentities"]["host"]
    if compare_hosts:
        if same_host or not same_rate:
            raise ValueError("A host comparison requires distinct recorded hosts at the same observed rate.")
    elif same_rate:
        raise ValueError("A sample-rate comparison requires two different observed rates.")
    if left["sourceIdentities"]["module"] != right["sourceIdentities"]["module"]:
        raise ValueError("The two captures require the same recorded module bytes.")
    inputs = []
    for observation, (_, _, dry, _) in ((a, left_files), (b, right_files)):
        payload = callback.reader.read_bounded(dry, callback.playback.MAX_WAVE)
        if callback.playback.identify(payload) != observation["dry"]:
            raise ValueError("The dry fixture changed after replay.")
        inputs.append(callback.normalize_fixture(payload, observation["sampleRateHz"]))
    if inputs[0] != inputs[1]:
        raise ValueError("The timeline captures do not use the same input frames.")
    if a["alignedPcm"] != b["alignedPcm"]:
        raise ValueError("The output frames differ between the two captures.")
    report = {
        "case": "timeline-hosts" if compare_hosts else "timeline-sample-rates",
        "status": "evidence-matched", "scope": "frame-domain-callback",
        "inputPcm": callback.playback.identify(inputs[0]), "alignedPcm": a["alignedPcm"],
        "sameRecordedHost": same_host, "captures": [left, right],
    }
    if retain is not None:
        retain.mkdir()
        for label, files in (("first", left_files), ("second", right_files)):
            target = retain / label
            target.mkdir()
            for file in files:
                copyfile(file, target / file.name)
        if compare_timelines(retain / "first", retain / "second", compare_hosts=compare_hosts,
                             first_sources=left_sources, second_sources=right_sources) != report:
            raise ValueError("The retained pair differs from the checked captures.")
    return report



def replay_host_bundle(directory, archive, expected_sha256):
    """Check a detached two-host capture bundle against its independently supplied digest."""
    if not re.fullmatch(r"[0-9a-f]{64}", expected_sha256):
        raise ValueError("Expected a lowercase SHA-256 for the original capture ZIP.")
    directory = directory.resolve(strict=True)
    identity = file_identity(archive)
    if identity["sha256"] != expected_sha256:
        raise ValueError("The capture ZIP differs from its independently reviewed SHA-256.")
    inventory_name = "SHA256SUMS"
    names = check_inventory(directory, inventory_name=inventory_name)
    bound = check_archive(archive, directory, names, bundle_root="OSTF-Basic-Graph-Independent-Hosts/",
                          inventory_name=inventory_name)
    if {"byteLength": bound["byteLength"], "sha256": bound["sha256"]} != identity:
        raise ValueError("The capture ZIP changed during verification.")
    results = {}
    cases = (
        ("comparison-44100.json", "reaper-44100", "transit-44100"),
        ("comparison-44100-1024.json", "reaper-44100-1024", "transit-44100"),
        ("comparison-48000.json", "reaper-48000", "transit-48000"),
    )
    for filename, first, second in cases:
        recorded = json.loads(callback.reader.read_bounded(evidence_file(directory, filename), 128_000))
        observed = compare_timelines(directory / first, directory / second, compare_hosts=True)
        if observed != recorded:
            raise ValueError(f"The replay differs from its recorded comparison: {filename}.")
        results[filename] = {"sampleRateHz": observed["captures"][0]["observation"]["sampleRateHz"],
                             "alignedPcm": observed["alignedPcm"]}
    return {"status": "evidence-matched", "scope": "detached-frame-domain-callback",
            "archive": bound, "inventoryEntries": len(names), "comparisons": results}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=(*ALIGNMENT, "bundle"))
    parser.add_argument("capture", type=Path)
    peers = parser.add_mutually_exclusive_group()
    peers.add_argument("--rate-peer", type=Path, help="Compare a timeline capture at a second host rate")
    peers.add_argument("--host-peer", type=Path, help="Compare a second timeline host at the same rate")
    parser.add_argument("--retain", type=Path, help="Copy the checked capture inputs to a new directory")
    parser.add_argument("--source", type=Path, nargs=3, metavar=("HOST", "MODULE", "PROJECT"),
                        help="Match local input bytes to the primary capture")
    parser.add_argument("--peer-source", type=Path, nargs=3, metavar=("HOST", "MODULE", "PROJECT"),
                        help="Match local input bytes to the peer capture")
    parser.add_argument("--archive", type=Path, help="Original ZIP for the detached bundle replay")
    parser.add_argument("--archive-sha256", help="Independently reviewed SHA-256 for the capture ZIP")
    args = parser.parse_args()
    peer = args.rate_peer or args.host_peer
    if args.case == "bundle":
        if args.archive is None or not args.archive_sha256:
            parser.error("Bundle replay requires --archive and --archive-sha256.")
        if any((peer, args.retain, args.source, args.peer_source)):
            parser.error("Bundle replay uses the pairs and observations in its inventory.")
        try:
            report = replay_host_bundle(args.capture, args.archive, args.archive_sha256)
        except (BadZipFile, KeyError, OSError, TypeError, ValueError) as error:
            parser.exit(1, f"Could not replay capture bundle: {error}\n")
        print(json.dumps(report, indent=2))
        return
    if args.archive is not None or args.archive_sha256 is not None:
        parser.error("Archive arguments are for bundle replay.")
    if peer is not None and args.case != "timeline":
        parser.error("Peer comparison needs the timeline case and retained captures.")
    if args.peer_source is not None and peer is None:
        parser.error("--peer-source requires a timeline peer.")
    try:
        if peer is not None:
            report = compare_timelines(args.capture, peer, compare_hosts=args.host_peer is not None, retain=args.retain,
                                       first_sources=args.source, second_sources=args.peer_source)
        else:
            report, files = replay(args.case, args.capture, sources=args.source)
            if args.retain is not None:
                args.retain.mkdir()
                for path in files:
                    copyfile(path, args.retain / path.name)
                report, _ = replay(args.case, args.retain, sources=args.source)
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay {args.case}: {error}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
