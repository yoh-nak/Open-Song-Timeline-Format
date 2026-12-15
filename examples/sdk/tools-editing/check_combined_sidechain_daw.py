# SPDX-License-Identifier: MIT
"""Project the saved CLAP inputs onto the detector adapter's DAW playback clock."""

from argparse import ArgumentParser
import json
from math import isfinite
from pathlib import Path
import struct

from check_clap_sidechain_evidence import PROCESSOR, identity, pack_stereo, reference_sidechain_frames
from check_sidechain_callback_clock import block_partition, bounded_file, callback_activity, check_detector_tap
from check_sidechain_daw_wave import automation_scales, compare_frames, float_wave, host_artifact_identity
from check_three_format_sidechain import BINDINGS, LIMITS, inspect
from native_plugin_state_package import read_bound_states
from ostf_sdk import SDK_VERSION


RATE = 48_000
ORIGIN = 4096
FRAMES = 3000
BOUNDARY = 1024
GAP = (811, 948)
FORMAT = "OSTF-Combined-Sidechain-DAW-1"
POINTS = Path(__file__).parent / "sidechain-detector-clap" / "automation.json"


def fixture(source):
    archive = bounded_file(source, LIMITS.max_archive_bytes)
    bindings = {binding.device_id: binding for binding in BINDINGS.values()}
    states = read_bound_states(archive, bindings)
    row, _, program, detector = inspect(archive, states)["clap"]
    stereo = tuple(zip(program[::2], program[1::2], strict=True))
    # The non-periodic silent interval makes a repeated four-frame motif alignable.
    dry = [stereo[index % len(stereo)] for index in range(FRAMES)]
    key = [0 if GAP[0] <= index < GAP[1] else detector[index % len(detector)] for index in range(FRAMES)]
    points = POINTS.read_bytes()
    files = {"program.wav": float_wave(pack_stereo(dry), 2, RATE),
             "detector.wav": float_wave(struct.pack(f"<{FRAMES}f", *key), 1, RATE), "automation.json": points}
    manifest = {"format": FORMAT, "sdkVersion": SDK_VERSION, "sourceArchive": identity(archive), "binding": row,
                "sampleRateHz": RATE, "projectOrigin": ORIGIN, "frames": FRAMES, "detectorGap": list(GAP),
                "adapterProcessor": PROCESSOR,
                "files": {name: identity(data) for name, data in files.items()}}
    return manifest, files, dry, key


def prepare(source, output):
    manifest, files, _, _ = fixture(source)
    output.mkdir()
    for name, data in files.items():
        (output / name).write_bytes(data)
    (output / "fixture.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def measure(source, bundle, trace, detector_tap, processor_pcm, downstream_pcm, host, module, project):
    artifacts = {name: host_artifact_identity(path) for name, path in
                 (("hostExecutable", host), ("processorModule", module), ("hostProject", project))}
    return replay(source, bundle, trace, detector_tap, processor_pcm, downstream_pcm, artifacts)


def replay(source, bundle, trace, detector_tap, processor_pcm, downstream_pcm, artifacts):
    manifest, files, dry, key = fixture(source)
    if json.loads(bounded_file(bundle / "fixture.json", 65536)) != manifest:
        raise ValueError("The playback fixture differs from the selected OSTFP.")
    for name, data in files.items():
        if bounded_file(bundle / name, len(data)) != data:
            raise ValueError(f"The playback fixture changed: {name}.")
    trace_bytes = bounded_file(trace, 1 << 20)
    trace_data = json.loads(trace_bytes)
    partition = block_partition(trace_data, ORIGIN, FRAMES, RATE, "adapter-sub-block")
    automation = {"points": json.loads(files["automation.json"]), "interpolation": "linear-amplitude-per-block",
                  "blockFrames": {"offline": FRAMES, "playback": partition["processorFrames"]}}
    tap = check_detector_tap(detector_tap, struct.pack(f"<{FRAMES}f", *key), automation, partition, BOUNDARY)
    scaled = [sample * gain for sample, gain in zip(key, automation_scales(automation, FRAMES, "playback"), strict=True)]
    expected = pack_stereo(reference_sidechain_frames(dry, scaled, PROCESSOR))
    captures = {}
    for label, path in (("processor", processor_pcm), ("downstream", downstream_pcm)):
        data = bounded_file(path, FRAMES * 8)
        if len(data) != FRAMES * 8:
            raise ValueError(f"The {label} capture must cover exactly {FRAMES} frames.")
        captures[label] = data
    comparisons = {}
    for label, data in captures.items():
        samples = struct.unpack(f"<{FRAMES * 2}f", data)
        if not all(isfinite(value) for value in samples):
            raise ValueError(f"The {label} capture contains a non-finite sample.")
        comparisons[label] = compare_frames(manifest, RATE, samples, identity(data), "float32", expected)
    result = {"fixture": manifest, "callbackTrace": identity(trace_bytes), "partition": partition, "detectorTap": tap,
              **artifacts, "captures": comparisons,
              "downstreamMatchesProcessorBytes": captures["downstream"] == captures["processor"]}
    if "activity" in trace_data:
        result["processorSpanActivity"] = callback_activity(trace_data)
    return result, tap["matches"] and all(row["matches"] for row in comparisons.values())


def compare_hosts(primary, primary_matches, peer, peer_matches):
    if primary["hostExecutable"] == peer["hostExecutable"]:
        raise ValueError("A two-host comparison requires different host executables.")
    if primary["fixture"] != peer["fixture"]:
        raise ValueError("A two-host comparison requires the same archive-bound fixture.")
    return {"format": FORMAT, "matches": primary_matches and peer_matches,
            "sameProcessorModule": primary["processorModule"] == peer["processorModule"], "runs": [primary, peer]}


def main():
    parser = ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    author = commands.add_parser("prepare")
    check = commands.add_parser("check")
    for command in (author, check):
        command.add_argument("source", type=Path)
        command.add_argument("bundle", type=Path)
    for name in ("trace", "detector_tap", "processor_pcm", "downstream_pcm", "host", "module", "project"):
        check.add_argument(name, type=Path)
    check.add_argument("--peer", nargs=7, type=Path,
                       metavar=("TRACE", "DETECTOR_TAP", "PROCESSOR_PCM", "DOWNSTREAM_PCM", "HOST", "MODULE", "PROJECT"))
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.source, args.bundle)
        return 0
    report, matches = measure(args.source, args.bundle, args.trace, args.detector_tap, args.processor_pcm,
                              args.downstream_pcm, args.host, args.module, args.project)
    if args.peer:
        peer, peer_matches = measure(args.source, args.bundle, *args.peer)
        report = compare_hosts(report, matches, peer, peer_matches)
        matches = report["matches"]
    print(json.dumps(report, indent=2, allow_nan=False))
    return 0 if matches else 1


if __name__ == "__main__":
    raise SystemExit(main())
