# SPDX-License-Identifier: MIT
"""Replay two retained DAW sidechain captures without their host binaries."""

from argparse import ArgumentParser
from importlib import import_module
from itertools import accumulate
import json
from pathlib import Path
import re
import struct
import sys
from tempfile import TemporaryDirectory

from ostf_sdk import SDK_VERSION, SdkError
from preset_map_inputs import unique_object

sys.path.insert(0, str(Path(__file__).with_name("tools-editing")))
import check_sidechain_callback_clock as clock
import check_combined_sidechain_daw as projection
from check_clap_sidechain_evidence import read_verified_native_detector_inputs

evidence = import_module("replay-basic-graph-callback")
IDENTITIES = ("hostExecutable", "processorModule", "hostProject")
SOURCE_FILES = ("project.ostfp", "observation.json", "output.f32le")
CAPTURE_IDS = ("primary", "peer")


def retained_path(root, relative):
    path = root / relative
    if path.resolve().parent != root.resolve() / path.parent.relative_to(root):
        raise ValueError("Expected an ordinary file inside the sidechain capture.")
    return evidence.evidence_file(path.parent, path.name)


def read_hosts(data):
    hosts = json.loads(data, object_pairs_hook=unique_object)
    if (not isinstance(hosts, dict) or set(hosts) != set(CAPTURE_IDS)
            or any(not isinstance(host, dict) or set(host) != {"name", "version", "os", "architecture"}
                   or any(not isinstance(value, str) or not 1 <= len(value) <= 100 or not value.isprintable()
                          or value.strip() != value for value in host.values()) for host in hosts.values())
            or hosts["primary"]["name"].casefold() == hosts["peer"]["name"].casefold()):
        raise ValueError("Expected two distinct recorded hosts and their versions and platforms.")
    return hosts


def copy_files(directory, files):
    directory.mkdir()
    for name, data in files.items():
        target = directory / name
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(data)


def replay_projection(directory, format_report):
    limit = projection.FRAMES * 8
    capture_names = ("trace.json", "detector.f32le", "processor.f32le", "downstream.f32le")
    limits = {"comparison.json": 1 << 20, "hosts.json": 16384,
              "project.ostfp": projection.LIMITS.max_archive_bytes, "fixture.json": 65536,
              "automation.json": 128 * 1024, "program.wav": limit + 128, "detector.wav": limit + 128,
              **{f"{label}/{name}": (1 << 20 if name == "trace.json" else limit)
                 for name in capture_names for label in CAPTURE_IDS}}
    files = {name: clock.bounded_file(retained_path(directory, name), size) for name, size in limits.items()}
    formats = json.loads(clock.bounded_file(format_report, 1 << 20), object_pairs_hook=unique_object)
    archive_id = clock.identity(files["project.ostfp"])
    if (formats.get("scope") != "combined-sidechain-reference-evidence" or formats.get("sdkVersion") != SDK_VERSION
            or set(formats["sharedProjectFormats"]) != {"clap", "vst3", "au"}
            or formats["cases"]["original"]["archive"] != archive_id):
        raise ValueError("The projected DAW evidence does not bind to the original combined OSTFP in the format report.")
    saved = json.loads(files["comparison.json"], object_pairs_hook=unique_object)
    if (saved.get("format") != projection.FORMAT or saved.get("matches") is not True
            or not isinstance(saved.get("runs"), list) or len(saved["runs"]) != len(CAPTURE_IDS)):
        raise ValueError("Expected a passing two-host projection comparison.")
    hosts = read_hosts(files["hosts.json"])

    with TemporaryDirectory() as temporary:
        snapshot = Path(temporary) / "capture"
        copy_files(snapshot, files)
        runs = []
        for label, previous in zip(CAPTURE_IDS, saved["runs"], strict=True):
            artifacts = {name: evidence.receipt_identity(previous[name]) for name in IDENTITIES}
            run = projection.replay(snapshot / "project.ostfp", snapshot,
                                    *(snapshot / label / name for name in capture_names), artifacts)
            if run != (previous, True):
                raise ValueError(f"The {label} projected sidechain clock or PCM differs from the saved comparison.")
            runs.append(run)
    comparison = projection.compare_hosts(*runs[0], *runs[1])
    if comparison != saved:
        raise ValueError("The replayed projection comparison differs from the saved record.")
    return {"scope": "combined-sidechain-daw-projection-evidence", "sdkVersion": SDK_VERSION,
            "sourceArchive": archive_id, "hostIdentityScope": "recorded-identities", "hosts": hosts,
            "comparison": comparison, "inputs": {name: clock.identity(data) for name, data in files.items()}}, files


def detector_boundaries(points, detector, run):
    partition = run["partition"]
    origin, end = partition["projectFrameRange"]
    frames = end - origin
    blocks = partition["processorFrames"]
    repeats = run.get("fixtureRepeatCount", 1)
    points = clock.repeated_points(points, len(detector), repeats)
    detector = detector * repeats
    automation = {"interpolation": "linear-amplitude-per-block", "points": points,
                  "blockFrames": {"offline": min(frames, 65536), "playback": blocks}}
    gains = tuple(clock.automation_scales(automation, frames, "playback"))
    starts = (0, *accumulate(blocks[:-1]))
    parents = {frame for frame, _ in partition["hostCallbacks"]}
    return [{"projectFrame": origin + i, "sourceFrame": i, "hostBlockStart": origin + i in parents,
             "detectorSample": detector[i], "automationGain": gains[i]} for i in starts]


def replay(directory, native_report, *, sustained=False):
    source = directory / "source"
    limits = {"comparison.json": 1024 * 1024, "hosts.json": 16384, "automation.json": 128 * 1024,
              **{f"source/{name}": 8 * 1024 * 1024 for name in SOURCE_FILES}}
    for label in CAPTURE_IDS:
        limits.update({f"{label}/trace.json": 1024 * 1024, f"{label}/live.f32le": 8 * 1024 * 1024})
    if sustained:
        limits["strict-activity.json"] = 1024 * 1024
    files = {name: clock.bounded_file(retained_path(directory, name), limit) for name, limit in limits.items()}
    saved = json.loads(files["comparison.json"])
    if (saved.get("format") != "OSTF-Sidechain-Callback-Comparison-1" or saved.get("matches") is not True
            or not isinstance(saved.get("runs"), list) or len(saved["runs"]) != len(CAPTURE_IDS)):
        raise ValueError("Expected a passing comparison of two sidechain callback captures.")
    measured_taps = ["detectorTap" in run for run in saved["runs"]]
    if measured_taps[0] != measured_taps[1]:
        raise ValueError("A detector observation must cover both hosts.")
    measured_callbacks = ["callbackPeriodBudget" in run for run in saved["runs"]]
    if measured_callbacks[0] != measured_callbacks[1]:
        raise ValueError("A full callback observation must cover both hosts.")
    boundary = None
    if measured_taps[0]:
        boundaries = [run["detectorTap"]["boundary"]["sourceFrame"] for run in saved["runs"]]
        if boundaries[0] != boundaries[1]:
            raise ValueError("The detector taps must use the same automation boundary.")
        boundary = boundaries[0]
    native = json.loads(clock.bounded_file(native_report, 1024 * 1024))
    if (type(native.get("abiVersion")) is not int or native["abiVersion"] < 1
            or not isinstance(native.get("librarySha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", native["librarySha256"])
            or "compressor-sidechain" not in native.get("capabilities", []) or not native.get("sidechainCases")):
        raise ValueError("A verified native sidechain capability report is required.")
    hosts = read_hosts(files["hosts.json"])

    runs = []
    for label, capture in zip(CAPTURE_IDS, saved["runs"], strict=True):
        artifacts = {name: evidence.receipt_identity(capture[name]) for name in IDENTITIES}
        partition = capture["partition"]
        tap = None
        if measured_taps[0]:
            relative = f"{label}/detector.f32le"
            tap = retained_path(directory, relative)
            files[relative] = clock.bounded_file(tap, 8 * 1024 * 1024)
        result = clock.replay(
            source, directory / "automation.json", directory / label / "trace.json", directory / label / "live.f32le",
            artifacts, partition["projectFrameRange"][0], partition["scope"],
            require_processor_budget="processorPeriodBudget" in capture,
            detector_tap=tap, automation_boundary=boundary, require_callback_budget=measured_callbacks[0],
        )
        if "activityRequirement" in capture:
            result["activityRequirement"] = "met" if result.get("callbackActivity", {}).get(
                "status") == "none-observed" else "unmet"
        if "wholeCallbackActivityRequirement" in capture:
            result["wholeCallbackActivityRequirement"] = "met" if result.get("wholeCallbackActivity", {}).get(
                "status") == "none-observed" else "unmet"
        if (result != capture or not result["playback"]["matches"] or result.get("activityRequirement") == "unmet"
                or result.get("wholeCallbackActivityRequirement") == "unmet"
                or not result.get("detectorTap", {"matches": True})["matches"]
                or result.get("callbackPeriodBudget", {"status": "met"})["status"] != "met"
                or result.get("processorPeriodBudget", {"status": "met"})["status"] != "met"):
            raise ValueError(f"The {label} sidechain clock, PCM or scoped observation differs from the saved comparison.")
        runs.append(result)
    comparison = clock.compare_hosts(*runs, require_distinct_modules=not saved["sameProcessorModule"])
    if {**comparison, "matches": True} != saved:
        raise ValueError("The replayed two-host sidechain comparison differs from the saved record.")

    strict_activity = {}
    if sustained:
        if not all(run.get("fixtureRepeatCount") == 32 and "callbackPeriodBudget" in run
                   and "detectorTap" in run and "callbackClock" in run
                   and run.get("wholeCallbackActivity", {}).get("status") in ("activity-observed", "none-observed")
                   for run in runs) or not comparison["sameProcessorModule"]:
            raise ValueError("Sustained replay requires 32 repeats, one module and full observations from both hosts.")
        outcomes = {label: "met" if run["wholeCallbackActivity"]["status"] == "none-observed" else "unmet"
                    for label, run in zip(CAPTURE_IDS, runs, strict=True)}
        passed = all(status == "met" for status in outcomes.values())
        strict_runs = [{**run, "wholeCallbackActivityRequirement": outcomes[label]}
                       for label, run in zip(CAPTURE_IDS, runs, strict=True)]
        expected = {**comparison, "runs": strict_runs, "matches": passed}
        recorded = json.loads(files["strict-activity.json"], object_pairs_hook=unique_object)
        if json.dumps(recorded, sort_keys=True) != json.dumps(expected, sort_keys=True):
            raise ValueError("The strict callback activity record differs from the recomputed resource outcome.")
        strict_activity = {"strictCallbackActivity": {"status": "passed" if passed else "refused", "hosts": outcomes}}

    _, _, _, detector_pcm = read_verified_native_detector_inputs(source)
    detector = tuple(sample for sample, in struct.iter_unpack("<f", detector_pcm))
    points = json.loads(files["automation.json"])
    report = {
        "scope": "sidechain-daw-callback-evidence",
        "sdkVersion": SDK_VERSION, "abiVersion": native["abiVersion"], "oracleLibrarySha256": native["librarySha256"],
        "hostIdentityScope": "recorded-identities",
        "hosts": hosts, "comparison": comparison,
        **strict_activity,
        "expectedDetectorAtProcessorStarts": {label: detector_boundaries(points, detector, result)
                                              for label, result in zip(CAPTURE_IDS, runs, strict=True)},
        "inputs": {name: clock.identity(data) for name, data in files.items()},
    }
    return report, files


def native_sidechain_pcm(library, processor, rate, program, detector, block_frames):
    from array import array

    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sdk/portable-dsp/examples/c-api"))
    from portable_dsp_compressor import Compressor

    if sum(block_frames) != len(detector) or len(program) != len(detector) * 2:
        raise ValueError("The measured processor partition must cover both native inputs.")
    with Compressor(library, sample_rate_hz=rate, max_block_frames=max(block_frames), channels=2,
                    threshold_db=processor["thresholdDbFs"], ratio=processor["ratio"],
                    attack_frames=processor["attackFrames"], release_frames=processor["releaseFrames"]) as compressor:
        rendered = array("f")
        start = 0
        for length in block_frames:
            end = start + length
            block = array("f", program[2 * start:2 * end])
            compressor.process_sidechain(block, array("f", detector[start:end]))
            rendered.extend(block)
            start = end
    if not all(clock.isfinite(sample) for sample in rendered):
        raise ValueError("The replayed C ABI processor produced non-finite samples.")
    return struct.pack(f"<{len(rendered)}f", *rendered)


def compare_saved_graph(report, files, source, archive, graph_id, *, library=None):
    """Compare a stored compressor graph against the independently measured detector and stereo PCM."""
    export = import_module("export-sidechain-dawproject")
    observation, _, program, detector = read_verified_native_detector_inputs(source)
    device = observation["device"]
    detector_info = observation["detector"]
    rate = observation["capture"]["sampleRate"]
    base_frames = observation["capture"]["frames"]
    port = export.OstfpNativeSidechainPort(device["deviceId"], device["format"], device["pluginId"],
                                           detector_info["livePortId"], 1)
    _, state, dry, key = export.prepare(archive, detector_info["routeId"], port, 2, rate, base_frames)
    if (clock.identity(state.data) != device["state"] or
            struct.pack(f"<{len(dry)}f", *dry) != program or struct.pack(f"<{len(key)}f", *key) != detector):
        raise ValueError("The saved graph project differs from the measured program, detector or device state.")
    measured = {}
    if library is not None:
        processor = import_module("replay-direct-sidechain-auditions").clap_processor(state.data, rate)
    for label, run in zip(CAPTURE_IDS, report["comparison"]["runs"], strict=True):
        repeats = run["fixtureRepeatCount"]
        frames = base_frames * repeats
        raw_tap = files[f"{label}/detector.f32le"]
        effective = tuple(key_sample for _, key_sample in struct.iter_unpack("<ff", raw_tap))
        if len(effective) != frames:
            raise ValueError(f"The {label} detector does not cover the sustained frame range.")
        clock_range = {"sampleRateHz": rate, "frames": frames}
        projected, (_, expected) = export.verify_portable_graph(
            archive, graph_id, state, port, clock_range, dry * repeats, effective,
        )
        pcm = files[f"{label}/live.f32le"]
        maximum = max(abs(value - target) for (value,), (target,) in zip(
            struct.iter_unpack("<f", pcm), struct.iter_unpack("<f", expected), strict=True))
        if maximum > export.TOLERANCE:
            raise ValueError(f"The {label} live PCM differs from the saved graph by {maximum}.")
        measured[label] = {"detectorTap": clock.identity(raw_tap), "frames": frames,
                           "processorCalls": len(run["partition"]["processorFrames"]), "maxAbsoluteError": maximum,
                           "byteEqual": pcm == expected, "graph": projected}
        if library is not None:
            native = native_sidechain_pcm(library, processor, rate, dry * repeats, effective,
                                          run["partition"]["processorFrames"])
            native_error = max(abs(value - target) for (value,), (target,) in zip(
                struct.iter_unpack("<f", native), struct.iter_unpack("<f", pcm), strict=True))
            if not clock.isfinite(native_error) or native_error > export.TOLERANCE:
                raise ValueError(f"The {label} replayed C ABI output differs from its live PCM by {native_error}.")
            measured[label]["native"] = {"pcm": clock.identity(native), "byteEqual": native == pcm,
                                          "maxAbsoluteError": native_error}
    return {"scope": "saved-compressor-with-measured-effective-detector",
            "graphProject": clock.identity(archive), "measuredProject": observation["openedArchive"],
            "sampleRateHz": rate, "hosts": measured,
            **({"nativeLibrary": clock.identity(clock.bounded_file(library, 32 * 1024 * 1024))} if library is not None else {})}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("native_report", type=Path, nargs="?", help="Passing native processor report with sidechain cases")
    parser.add_argument("--format-report", type=Path, help="Replay a combined OSTFP projection against its passing format report")
    parser.add_argument("--sustained", action="store_true",
                        help="Replay 32 continuous repetitions and verify the separate strict activity result")
    parser.add_argument("--saved-graph", nargs=2, metavar=("OSTFP", "GRAPH_ID"),
                        help="Compare a saved compressor graph with both sustained detector taps and live PCM.")
    parser.add_argument("--native-library", type=Path, help="Also replay the measured partitions through this C ABI library.")
    parser.add_argument("--retain", type=Path, help="Copy the checked bundle to a new directory")
    parser.add_argument("--json-errors", action="store_true", help="Emit replay diagnostics as JSON on stderr.")
    args = parser.parse_args()
    if (args.native_report is None) == (args.format_report is None):
        parser.error("Supply the native report or --format-report for the combined projection.")
    if args.sustained and args.native_report is None:
        parser.error("--sustained requires the native processor report.")
    if args.saved_graph and not args.sustained:
        parser.error("--saved-graph requires --sustained.")
    if args.native_library and not args.saved_graph:
        parser.error("--native-library requires --saved-graph.")
    try:
        if args.format_report is not None:
            report, files = replay_projection(args.directory, args.format_report)
        else:
            report, files = replay(args.directory, args.native_report, sustained=args.sustained)
        if args.saved_graph:
            graph_path, graph_id = args.saved_graph
            archive = clock.bounded_file(Path(graph_path), 8 * 1024 * 1024)
            report["savedGraph"] = compare_saved_graph(report, files, args.directory / "source", archive, graph_id,
                                                            library=args.native_library)
            files["saved-graph.ostfp"] = archive
        if args.retain is not None:
            copy_files(args.retain, files)
            if args.native_report is not None:
                retained_report, retained_files = replay(args.retain, args.native_report, sustained=args.sustained)
                if args.saved_graph:
                    retained_archive = clock.bounded_file(args.retain / "saved-graph.ostfp", 8 * 1024 * 1024)
                    retained_report["savedGraph"] = compare_saved_graph(
                        retained_report, retained_files, args.retain / "source", retained_archive, graph_id,
                        library=args.native_library)
                if report != retained_report:
                    raise ValueError("The retained sidechain evidence produced a different report.")
    except (AssertionError, KeyError, OSError, TypeError, ValueError, SdkError) as error:
        if args.json_errors:
            diagnostic = {"cause": str(error)}
            if isinstance(error, SdkError):
                diagnostic.update(detailCode=error.diagnostic.code, detailPointer=error.pointer)
            parser.exit(1, json.dumps(diagnostic) + "\n")
        parser.exit(1, f"Could not replay saved sidechain evidence: {error}\n")
    print(json.dumps(report, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
