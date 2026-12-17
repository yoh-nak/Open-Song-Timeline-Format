# SPDX-License-Identifier: MIT
"""Check kernel waits and reads against a pinned, verified OSTFP native gain replay."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path, PurePosixPath
import struct
import sys

from check_sidechain_callback_clock import bounded_file, callback_clock, identity
from check_sidechain_wait_trace import KINDS, match_playback_windows
from normalize_windows_kernel_qpc import normalize, select_raw_kernel

MAX_REPORT = 4 * 1024 * 1024
MAX_ARCHIVE = 64 * 1024 * 1024
MAX_RAW_KERNEL = 16 * 1024 * 1024
MAX_PCM = 16 * 1024 * 1024
MAX_TRACE = 1024 * 1024


def reviewed_run(report, pick, archive):
    if report.get("status") != "verified" or report.get("archiveIdentity") != archive:
        raise ValueError("The reviewed playback report does not match the original OSTFP.")
    restored = report["restoredGain"]
    if (restored.get("scope") != "offline-native-CLAP-gain"
            or restored["host"].get("archiveSha256") != archive["sha256"]):
        raise ValueError("Expected a reviewed native gain restoration on this OSTFP.")
    if pick in ("saved", "reopened"):
        host = restored["peer"]
        scope = "independent-native-gain-insertion-playback-and-offline-master"
        fingerprint_field = "insertionFloat32Sha256"
    else:
        host = restored["callbacks"]
        scope = "native-gain-insertion-output-on-dummy-device"
        fingerprint_field = "sourceClipFloat32Sha256"
    if host["scope"] != scope:
        raise ValueError("The selected native playback evidence has the wrong scope.")
    run = host["runs"][pick]
    qpc = run["qpc"]
    windows = qpc["windows"]
    if (not windows or run["playingCallbacks"] != len(windows)
            or run["projectCoverage"] != [0, windows[-1][0] + windows[-1][1]]
            or host["sampleRateHz"] != 48000):
        raise ValueError("The selected report does not describe one complete 48 kHz playback.")
    cursor = 0
    owner_ids = set()
    for frame, size, tid, _, _ in windows:
        if frame != cursor or type(size) is not int or size <= 0:
            raise ValueError("The selected playback is not a continuous project timeline.")
        cursor += size
        owner_ids.add(tid)
    clock = callback_clock({"callbackClock": qpc, "callbackWindows": [row[:2] for row in windows]})
    for name in ("waitControl", "readControl"):
        tid, _, _ = qpc[name]
        owner_ids.add(tid)
    return host, run, clock, owner_ids, run[fingerprint_field]


def review_live_playback(report, pick, reviewed, project_path, plugin_path, trace_path, pcm_path):
    """Compare one new playback with the bytes pinned by the reviewed OSTFP report."""
    host, baseline, _, _, expected_pcm = reviewed
    peer = pick in ("saved", "reopened")
    restored = report["restoredGain"]
    project_ref = baseline if peer else restored["runs"]["reopened"]
    expected_plugin = host["tracedPluginSha256"] if peer else baseline["tracedPluginSha256"]
    project = identity(bounded_file(project_path, 1024 * 1024))
    plugin = identity(bounded_file(plugin_path, MAX_ARCHIVE))
    if project["sha256"] != project_ref["projectSha256"] or plugin["sha256"] != expected_plugin:
        raise ValueError("The playback project or traced CLAP binary differs from the reviewed identity.")

    directory = project_path.resolve(strict=True).parent
    media_identities = []
    for item in project_ref["media"]:
        relative = PurePosixPath(item["path"])
        if relative.is_absolute() or ".." in relative.parts or any(":" in part or "\\" in part for part in relative.parts):
            raise ValueError("Expected relative media paths in the reviewed project.")
        media_path = directory.joinpath(*relative.parts).resolve(strict=True)
        if not media_path.is_relative_to(directory):
            raise ValueError("Playback media must stay within the reviewed project directory.")
        media = identity(bounded_file(media_path, MAX_ARCHIVE))
        if media["sha256"] != item["waveSha256"]:
            raise ValueError("Playback media differs from the reviewed identity.")
        media_identities.append(media)

    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    playback = import_module("check-native-linear-gain-playback")
    rate = host["sampleRateHz"]
    trace_bytes = bounded_file(trace_path, MAX_TRACE)
    pcm = bounded_file(pcm_path, MAX_PCM)
    trace = json.loads(trace_bytes)
    if not isinstance(trace, dict):
        raise ValueError("Expected a native playback trace object.")
    blocks = playback.playing_callbacks(trace, pcm, rate)
    played = blocks[-1][0] + blocks[-1][2]
    start, end = project_ref["media"][0]["targetFrameRange"]
    required_end = max(item["targetFrameRange"][1] for item in project_ref["media"])
    if (not 0 <= start < end <= required_end <= played
            or peer and played <= baseline["offlineMasterComparedFrames"]
            or any(type(status) is not int or status != 1 or ns * rate > size * 10**9
                   or (not peer and size != int(pick)) for _, _, size, ns, status in blocks)):
        raise ValueError("The fresh playback did not reproduce the selected run and its full frame range.")
    base = blocks[0][1]
    left, right = (base + start) * 8, (base + end) * 8
    active = identity(pcm[left:right])
    outside = pcm[base * 8:left] + pcm[right:(base + played) * 8]
    if active["sha256"] != expected_pcm or any(a or b for a, b in struct.iter_unpack("<ff", outside)):
        raise ValueError("The fresh insertion PCM differs from the verified insertion or its surrounding silence.")
    qpc = playback.callback_qpc_spans(trace, blocks)
    if qpc is None:
        raise ValueError("The fresh playback does not have complete QPC callback windows.")
    clock = callback_clock({"callbackClock": qpc, "callbackWindows": [row[:2] for row in qpc["windows"]]})
    owner_ids = {row[2] for row in qpc["windows"]}
    owner_ids.update(qpc[name][0] for name in ("waitControl", "readControl"))
    result = {"projectCoverage": [0, played], "qpc": qpc}
    evidence = {"projectIdentity": project, "mediaIdentities": media_identities, "pluginIdentity": plugin,
                "traceIdentity": identity(trace_bytes), "callbackPcmIdentity": identity(pcm),
                "playingCallbacks": len(blocks), "blockSizes": sorted({row[2] for row in blocks}),
                "maxCallbackNanoseconds": max(row[3] for row in blocks)}
    return (host, result, clock, owner_ids, expected_pcm), evidence


def verify(report, pick, archive, kernel, capture_id, first, last, background_threads=()):
    return match_reviewed_run(reviewed_run(report, pick, archive), pick, archive, kernel,
                              capture_id, first, last, background_threads)


def match_reviewed_run(reviewed, pick, archive, kernel, capture_id, first, last, background_threads):
    host, run, clock, owner_ids, pcm = reviewed
    qpc = run["qpc"]
    if kernel.get("frequencyHz") != clock["frequencyHz"]:
        raise ValueError("The raw kernel recording and the playback use different QPC frequencies.")
    recording = kernel.get("recording")
    if recording is not None and (
        recording["captureId"] != capture_id or recording["processId"] != clock["processId"]
        or recording["hostBinarySha256"] != host["hostBinarySha256"]
        or not recording["fromQpc"] <= first < last <= recording["toQpc"]
    ):
        raise ValueError("The recorder identity must match the reviewed host process and cover the selected interval.")
    owner_ids.update(background_threads)
    selection = {"format": "OSTF-Windows-Kernel-Selection-1", "captureId": capture_id,
                 "startQpc": first, "endQpc": last,
                 "threads": [{"processId": clock["processId"], "threadId": tid} for tid in sorted(owner_ids)]}
    trace = normalize(select_raw_kernel(kernel, selection))
    result = match_playback_windows(clock, qpc, trace, "OSTF-Verified-Gain-Kernel-Playback-1")
    return {"scope": host["scope"], "run": pick, "archiveIdentity": archive,
            "hostBinarySha256": host["hostBinarySha256"], "verifiedInsertionFloat32Sha256": pcm,
            "projectCoverage": run["projectCoverage"], "selectedThreadIds": sorted(owner_ids),
            "observation": result}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("reviewed_report", type=Path)
    parser.add_argument("raw_kernel", type=Path, nargs="?")
    parser.add_argument("--report-sha256", required=True, help="Expected digest of the independently reviewed report.")
    parser.add_argument("--run", required=True, choices=("256", "1024", "saved", "reopened"))
    parser.add_argument("--capture-id")
    parser.add_argument("--from-qpc", type=int)
    parser.add_argument("--to-qpc", type=int)
    parser.add_argument("--observe-thread", type=int, action="append", default=[],
                        help="Include a proven background thread from the same playback process. Repeat to add threads.")
    parser.add_argument("--live-project", type=Path, help="Reviewed native project or peer project snapshot.")
    parser.add_argument("--live-plugin", type=Path, help="Trace-enabled CLAP used for the playback.")
    parser.add_argument("--live-trace", type=Path, help="New plug-in callback JSON from the foreground host.")
    parser.add_argument("--live-pcm", type=Path, help="New raw stereo float32 callback PCM from the same run.")
    args = parser.parse_args()
    fresh = (args.live_project, args.live_plugin, args.live_trace, args.live_pcm)
    live = all(item is not None for item in fresh)
    if not live and any(item is not None for item in fresh):
        parser.error("Provide all four live playback inputs together.")
    bounds = (args.capture_id, args.from_qpc, args.to_qpc)
    explicit_bounds = all(value is not None for value in bounds)
    if (args.raw_kernel is None and (any(value is not None for value in bounds) or args.observe_thread)
            or args.raw_kernel is not None and not explicit_bounds
            and (not live or any(value is not None for value in bounds))):
        parser.error("Supply raw ETL facts with the capture ID and bounds, or use live inputs for automatic bounds.")
    try:
        report_bytes = bounded_file(args.reviewed_report, MAX_REPORT)
        report_id = identity(report_bytes)
        if report_id["sha256"] != args.report_sha256:
            raise ValueError("The playback report differs from its approved SHA-256.")
        archive = identity(bounded_file(args.archive, MAX_ARCHIVE))
        report = json.loads(report_bytes)
        if not isinstance(report, dict):
            raise ValueError("Expected a reviewed playback report object.")
        reviewed = reviewed_run(report, args.run, archive)
        if live:
            reviewed, live_evidence = review_live_playback(report, args.run, reviewed, *fresh)
        if args.raw_kernel is None:
            host, run, clock, tids, pcm = reviewed
            result = {"status": "recording-required", "scope": host["scope"], "archiveIdentity": archive,
                      "run": args.run, "callbackClock": clock, "projectCoverage": run["projectCoverage"],
                      "verifiedInsertionFloat32Sha256": pcm, "requiredThreads": sorted(tids),
                      "requiredControls": dict(zip(KINDS, (run["qpc"]["waitControl"],
                                                          run["qpc"]["readControl"]), strict=True))}
        else:
            kernel_bytes = bounded_file(args.raw_kernel, MAX_RAW_KERNEL)
            raw = json.loads(kernel_bytes)
            if not isinstance(raw, dict):
                raise ValueError("Expected a raw kernel recording object.")
            if live:
                recording = raw.get("recording")
                if not isinstance(recording, dict):
                    raise ValueError("Fresh playback requires raw events from the foreground recorder.")
                if not explicit_bounds:
                    bounds = (recording["captureId"], max(raw["firstQpc"], recording["fromQpc"]),
                              min(raw["lastQpc"], recording["toQpc"]))
            result = match_reviewed_run(reviewed, args.run, archive, raw, *bounds, args.observe_thread)
            result["rawKernelIdentity"] = identity(kernel_bytes)
        if live:
            result["freshPlayback"] = live_evidence
        result["reviewedReportIdentity"] = report_id
        print(json.dumps(result, indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not check the reviewed gain playback: {error}\n")


if __name__ == "__main__":
    main()
