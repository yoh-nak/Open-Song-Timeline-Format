# SPDX-License-Identifier: MIT
"""Check kernel waits and reads against a pinned, verified OSTFP native gain replay."""

from argparse import ArgumentParser
import json
from pathlib import Path

from check_sidechain_callback_clock import bounded_file, callback_clock, identity
from check_sidechain_wait_trace import KINDS, match_playback_windows
from normalize_windows_kernel_qpc import normalize, select_raw_kernel

MAX_REPORT = 4 * 1024 * 1024
MAX_ARCHIVE = 64 * 1024 * 1024
MAX_RAW_KERNEL = 16 * 1024 * 1024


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


def verify(report, pick, archive, kernel, capture_id, first, last, background_threads=()):
    host, run, clock, owner_ids, pcm = reviewed_run(report, pick, archive)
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
    args = parser.parse_args()
    bounds = (args.capture_id, args.from_qpc, args.to_qpc)
    if (args.raw_kernel is not None and any(value is None for value in bounds)
            or args.raw_kernel is None and (any(value is not None for value in bounds) or args.observe_thread)):
        parser.error("Supply raw ETL facts with the capture ID and the bounded QPC interval.")
    try:
        report_bytes = bounded_file(args.reviewed_report, MAX_REPORT)
        report_id = identity(report_bytes)
        if report_id["sha256"] != args.report_sha256:
            raise ValueError("The playback report differs from its approved SHA-256.")
        archive = identity(bounded_file(args.archive, MAX_ARCHIVE))
        report = json.loads(report_bytes)
        if not isinstance(report, dict):
            raise ValueError("Expected a reviewed playback report object.")
        if args.raw_kernel is None:
            host, run, clock, tids, pcm = reviewed_run(report, args.run, archive)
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
            result = verify(report, args.run, archive, raw,
                            args.capture_id, args.from_qpc, args.to_qpc, args.observe_thread)
            result["rawKernelIdentity"] = identity(kernel_bytes)
        result["reviewedReportIdentity"] = report_id
        print(json.dumps(result, indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not check the reviewed gain playback: {error}\n")


if __name__ == "__main__":
    main()
