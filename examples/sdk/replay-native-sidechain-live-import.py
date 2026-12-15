# SPDX-License-Identifier: MIT
"""Replay a host's timeline-aligned master PCM and any independent process captures."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from os.path import lexists
from pathlib import Path
from struct import iter_unpack
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError
from preset_map_inputs import unique_object

native = import_module("replay-native-sidechain-host")
from check_sidechain_daw_wave import compare_frames

FORMAT = "OSTF-NativeSidechainLiveRouting-1"


def verify_blocks(files, observation):
    report = json.loads(files["blocks.json"], object_pairs_hook=unique_object)
    if (report.get("format") != "OSTF-NativeSidechainHostBlocks-1"
            or report.get("routing") != native.identity(files["routing.json"])
            or set(report["phases"]) != set(native.PHASES)):
        raise ValueError("The block trace does not identify all four saved routing phases.")
    first = observation["hostStartFrame"]
    last = first + observation["clock"]["frames"]
    results = {}
    for phase in native.PHASES:
        entry = report["phases"][phase]
        recorded = observation["phases"][phase]
        nominal = entry["nominalBlockFrames"]
        rows = entry["rows"]
        if (entry["project"] != recorded["project"] or entry["master"] != recorded["pcm"]
                or type(nominal) is not int or not 1 <= nominal <= 65536
                or not isinstance(rows, list) or not 1 <= len(rows) <= last - first):
            raise ValueError(f"{phase}: invalid master block trace or artifact identity.")
        cursor = first
        partitions = []
        for row in rows:
            if (not isinstance(row, list) or len(row) != 2
                    or any(type(value) is not int for value in row)):
                raise ValueError(f"{phase}: expected an integral block start and frame count.")
            start, count = row
            if start < 0 or not 1 <= count <= 65536 or start + count > (1 << 53):
                raise ValueError(f"{phase}: invalid master block range.")
            clipped_start, clipped_end = max(start, first), min(start + count, last)
            if clipped_start != cursor or clipped_end <= clipped_start:
                raise ValueError(f"{phase}: blocks do not cover the master window in order.")
            partitions.append(clipped_end - clipped_start)
            cursor = clipped_end
        if cursor != last:
            raise ValueError(f"{phase}: block trace ends before the master window.")
        results[phase] = {"nominalBlockFrames": nominal, "windowPartitions": partitions,
                          "observedBlockSizes": sorted({count for _, count in rows})}
    return results


def verify_master_clock(observation, clock):
    timing = observation["masterClock"]
    backend = timing["audioBackend"]
    if not isinstance(backend, str) or not 1 <= len(backend) <= 100 or not backend.isprintable() or backend != backend.strip():
        raise ValueError("Expected the audio backend reported by the host.")
    phases = timing["phases"]
    if set(phases) != set(native.PHASES):
        raise ValueError("Expected host clock observations from all four routing phases.")
    for phase in native.PHASES:
        entry = phases[phase]
        if (set(entry) != {"sampleRateHz", "frames", "processId"}
                or any(type(entry[key]) is not int or entry[key] <= 0 for key in entry)
                or entry["sampleRateHz"] != clock["sampleRateHz"] or entry["frames"] != clock["frames"]):
            raise ValueError(f"{phase}: host clock or captured frame count differs from the preparation.")
    if phases["active"]["processId"] == phases["reopened"]["processId"]:
        raise ValueError("Reopened master playback must be captured from a fresh host process.")
    return {"audioBackend": backend, "phases": phases}


def replay(directory):
    evidence_file = native.routing_check.evidence.evidence_file
    routing = native.bounded_file(evidence_file(directory, "routing.json"), 65536)
    observation = json.loads(routing, object_pairs_hook=unique_object)
    scope = observation.get("captureScope", "master-and-process")
    if scope not in ("master-and-process", "master-only"):
        raise ValueError("Unknown live capture scope.")
    limits = {
        "source.ostfp": native.LIMITS.max_archive_bytes,
        "receipt.json": 65536,
        "device-state.bin": native.LIMITS.max_archive_bytes,
        "program.wav": 1024 * 1024,
        "detector.wav": 1024 * 1024,
        **{f"{phase}-master.f32le": 1024 * 1024 for phase in native.PHASES},
        **{f"{phase}.project": 8 * 1024 * 1024 for phase in native.PHASES},
    }
    if scope == "master-and-process":
        limits.update(native.PLAYBACK_LIMITS)
    elif any(lexists(directory / name) for name in native.PLAYBACK_LIMITS):
        raise ValueError("Master-only evidence must be saved separately from process captures.")
    if lexists(directory / native.REFERENCE_VST3_PRESET):
        limits[native.REFERENCE_VST3_PRESET] = 128
    if lexists(directory / "blocks.json"):
        limits["blocks.json"] = 1024 * 1024
    files = {"routing.json": routing, **{name: native.bounded_file(evidence_file(directory, name), limit)
                                       for name, limit in limits.items()}}
    receipt = native.verified_preparation(files)
    clock = receipt["clock"]
    if (observation.get("format") != FORMAT or observation.get("archive") != receipt["archive"]
            or observation.get("clock") != clock or observation.get("preparation") != native.identity(files["receipt.json"])):
        raise ValueError("The live routing observation identifies a different OSTFP, preparation or clock.")
    host_start = observation["hostStartFrame"]
    if type(host_start) is not int or not 0 <= host_start <= (1 << 53) - clock["frames"]:
        raise ValueError("The receiving host must report a valid integral placement frame.")
    blocks = verify_blocks(files, observation) if "blocks.json" in files else None
    reference = native.routing_check.checker.reference_pcm(files["source.ostfp"], receipt, output_layout=observation.get("hostOutputLayout", "stereo"))
    detached, active = reference
    if not any(abs(a - b) > 2 * native.routing_check.checker.TOLERANCE
               for (a,), (b,) in zip(iter_unpack("<f", detached), iter_unpack("<f", active), strict=True)):
        raise ValueError("The selected reference does not distinguish the active and detached routes.")
    master = {}
    for phase in native.PHASES:
        raw = files[f"{phase}-master.f32le"]
        if len(raw) != 8 * clock["frames"]:
            raise ValueError(f"{phase}: the timeline-aligned master capture has the wrong frame count.")
        samples = tuple(sample for sample, in iter_unpack("<f", raw))
        if not all(isfinite(sample) for sample in samples):
            raise ValueError(f"{phase}: master PCM contains a non-finite sample.")
        result = compare_frames(clock, clock["sampleRateHz"], samples, native.identity(raw),
                                "float32", detached if phase == "detached" else active)
        if not result["matches"]:
            raise ValueError(f"{phase}: master PCM differs from the OSTFP reference.")
        master[phase] = result

    measured = {"captures": master, "savedProjects": {
        phase: native.identity(files[f"{phase}.project"]) for phase in native.PHASES
    }}
    host = native.routing_check.verify_phases(observation, receipt, measured, native.PHASES)
    if scope == "master-and-process":
        with TemporaryDirectory() as temporary:
            capture = {"playback": native.verify_playback(files, Path(temporary), observation, clock, reference)}
    else:
        capture = {"captureScope": scope, "masterClock": verify_master_clock(observation, clock)}
    return {
        "scope": "native-sidechain-live-import-evidence",
        "sdkVersion": SDK_VERSION,
        "host": host,
        "clock": clock,
        "hostStartFrame": host_start,
        "routingEvidence": "receiver-reported-with-artifact-identities",
        **({"hostOutputLayout": observation["hostOutputLayout"]} if "hostOutputLayout" in observation else {}),
        "master": master,
        **capture,
        **({"blocks": blocks} if blocks is not None else {}),
        "inputs": {name: native.identity(payload) for name, payload in files.items()},
    }, files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--retain", type=Path)
    args = parser.parse_args()
    try:
        result, files = replay(args.directory)
        if args.retain is not None:
            args.retain.mkdir()
            for name, data in files.items():
                (args.retain / name).write_bytes(data)
    except (AttributeError, KeyError, OSError, TypeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not replay live sidechain host evidence: {error}\n")
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
