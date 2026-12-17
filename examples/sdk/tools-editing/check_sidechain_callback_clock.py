# SPDX-License-Identifier: MIT
"""Verify sidechain audio against processor spans recorded during host playback."""

import argparse
from bisect import bisect_right
from collections import defaultdict
from itertools import accumulate, groupby, islice
import json
from math import isfinite
from pathlib import Path
import struct
import sys

from check_sidechain_daw_wave import (
    TOLERANCE, automation_scales, compare_frames, fixture, float_wave, host_artifact_identity, identity, routed_wet,
)


FORMAT = "OSTF-Sidechain-Callback-Clock-1"
SCOPES = ("host-callback", "adapter-sub-block")
MAX_FIXTURE_REPEATS = 32


def repeated_inputs(manifest, files, repeats):
    if type(repeats) is not int or not 1 <= repeats <= MAX_FIXTURE_REPEATS:
        raise ValueError("The sidechain repetition count must be between 1 and 32.")
    frames, rate = manifest["frames"], manifest["sampleRateHz"]
    if (frames, rate) != (3000, 48000):
        raise ValueError("The sustained adapter requires the 3000-frame, 48 kHz stimulus.")
    return {name: float_wave(files[name][-frames * channels * 4:] * repeats, channels, rate)
            for name, channels in (("program.wav", 2), ("detector.wav", 1))}


def repeated_points(points, frames, repeats):
    return [{**point, "frame": repetition * frames + point["frame"]}
            for repetition in range(repeats) for point in points]


def block_partition(trace, origin, frames, rate, scope):
    if (not isinstance(trace, dict) or type(trace.get("sampleRateHz")) is not int or trace["sampleRateHz"] != rate
            or type(trace.get("omitted")) is not int or trace["omitted"] != 0
            or type(origin) is not int or origin < 0 or type(frames) is not int or frames < 1 or scope not in SCOPES):
        raise ValueError("Expected a complete callback trace on the requested project frame clock.")
    spans = trace.get("spans")
    if not isinstance(spans, list) or not 1 <= len(spans) <= 4096:
        raise ValueError("The callback trace must supply a bounded nonempty span list.")
    children, parents, peak, overruns = [], [], 0, 0
    cursor, end = origin, origin + frames
    for span in spans:
        if not isinstance(span, list) or len(span) != 5 or any(type(value) is not int or value < 0 for value in span):
            raise ValueError("Each callback span needs integer project frames, parent frames and elapsed nanoseconds.")
        start, length, parent_start, parent_frames, elapsed = span
        parent_end = parent_start + parent_frames
        if start != cursor:
            raise ValueError(f"The callback trace is discontinuous at project frame {cursor}.")
        if not (1 <= length <= parent_frames <= 65536 and parent_start <= start
                and start + length <= min(end, parent_end)):
            raise ValueError("The processor span falls outside its host callback or capture extent.")
        parent = [parent_start, parent_frames]
        if not parents or parents[-1] != parent:
            if parents and parent_start != sum(parents[-1]):
                raise ValueError("The host callback trace overlaps or skips a parent block.")
            parents.append(parent)
        if scope == "host-callback" and (start, start + length) != (max(origin, parent_start), min(end, parent_end)):
            raise ValueError("A processor sub-block was declared as a whole host callback.")
        children.append(length)
        peak = max(peak, elapsed)
        overruns += elapsed * rate > length * 10**9
        cursor += length
    if cursor != end:
        raise ValueError("The callback trace ends before the compared capture.")
    return {"scope": scope, "projectFrameRange": [origin, end], "hostCallbacks": parents,
            "processorFrames": children, "peakProcessorCallNs": peak,
            "processorCallsOverOwnFrameDuration": overruns}


def bounded_file(path, limit):
    with path.open("rb") as stream:
        payload = stream.read(limit + 1)
    if not 1 <= len(payload) <= limit:
        raise ValueError(f"{path.name} is missing data or exceeds the evidence limit.")
    return payload


def callback_activity(trace):
    if "activity" not in trace:
        return {"status": "not-supplied"}
    return observed_activity(trace["activity"], trace["spans"],
                             "dsp-process-thread", "process-during-dsp-windows")


def observed_activity(report, windows, heap_scope, io_scope):
    scopes = {"heapScope": heap_scope, "heapMethod": "msvc-debug-crt-hook",
              "ioScope": io_scope, "ioMethod": "windows-process-io-counters"}
    controls = ("controlAllocations", "controlFrees", "controlReadOperations")
    if (not isinstance(report, dict) or any(report.get(key) != value for key, value in scopes.items())
            or any(type(report.get(key)) is not int or report[key] < 1 for key in controls)):
        raise ValueError("The memory and I/O observation must identify its scopes and calibrated controls.")
    rows = report.get("spans")
    if not isinstance(rows, list) or len(rows) != len(windows):
        raise ValueError("The memory and I/O observations must cover every measured window.")
    names = ("allocations", "frees", "readOperations", "writeOperations", "otherOperations")
    counts = {name: 0 for name in names}
    activity = []
    for span, row in zip(windows, rows, strict=True):
        if (not isinstance(row, list) or len(row) != 7 or any(type(value) is not int or value < 0 for value in row)
                or row[:2] != span[:2]):
            raise ValueError("A memory or I/O observation refers to a different processor span.")
        current = dict(zip(names, row[2:], strict=True))
        for name, value in current.items():
            counts[name] += value
        if any(current.values()):
            activity.append({"projectFrame": row[0], "frames": row[1], "counts": current})
    return {"status": "activity-observed" if activity else "none-observed", **scopes,
            "controls": {key: report[key] for key in controls}, "counts": counts, "activeSpans": activity}


def processor_period_budget(trace):
    """Sum observed processor time within each already validated host callback."""
    rate = trace["sampleRateHz"]
    complete = 0
    partial = 0
    overruns = []
    for (start, frames), rows in groupby(trace["spans"], key=lambda row: tuple(row[2:4])):
        covered = 0
        elapsed = 0
        for _, length, _, _, duration in rows:
            covered += length
            elapsed += duration
        complete += covered == frames
        partial += covered < frames
        if elapsed * rate > frames * 10**9:
            overruns.append({"projectFrame": start, "hostFrames": frames, "observedFrames": covered,
                             "observedProcessorNs": elapsed})
    status = "met" if complete else "no-complete-callback"
    if overruns:
        status = "processor-period-exceeded"
    return {"status": status, "completeCallbacks": complete, "partialCallbacks": partial, "overruns": overruns}


def callback_period_budget(trace):
    """Check timed CLAP entry-to-return windows against the processor spans they enclose."""
    rows = trace.get("callbackWindows")
    if not isinstance(rows, list):
        raise ValueError("The trace has no full plug-in callback timing windows.")
    groups = [((start, frames), list(spans))
              for (start, frames), spans in groupby(trace["spans"], key=lambda row: tuple(row[2:4]))]
    if len(rows) != len(groups):
        raise ValueError("Full callback timing must cover each observed parent block.")
    maximum, overruns = {}, []
    for row, ((start, frames), spans) in zip(rows, groups, strict=True):
        if (not isinstance(row, list) or len(row) != 3
                or any(type(value) is not int or value < 0 for value in row) or row[:2] != [start, frames]
                or row[2] < sum(span[4] for span in spans)):
            raise ValueError("A full callback timing window does not enclose the recorded processor spans.")
        elapsed = row[2]
        maximum[frames] = max(maximum.get(frames, 0), elapsed)
        if elapsed * trace["sampleRateHz"] > frames * 10**9:
            overruns.append({"projectFrame": start, "hostFrames": frames, "elapsedNs": elapsed})
    status = "callback-period-exceeded" if overruns else "met" if rows else "no-callbacks"
    return {"status": status, "scope": "plugin-callback-overlapping-fixture", "callbacks": len(rows),
            "maximumElapsedNsByBlockFrames": {str(k): v for k, v in sorted(maximum.items())}, "overruns": overruns}


def callback_clock(trace):
    clock = trace["callbackClock"]
    if (not isinstance(clock, dict) or clock.get("clock") != "windows-qpc"
            or type(clock.get("frequencyHz")) is not int or clock["frequencyHz"] < 1
            or type(clock.get("processId")) is not int or not 0 < clock["processId"] < 2**32):
        raise ValueError("Invalid Windows QPC clock or process identity.")
    windows = clock.get("windows")
    callbacks = trace["callbackWindows"]
    if not isinstance(windows, list) or len(windows) != len(callbacks) or not windows:
        raise ValueError("QPC windows must cover every timed callback.")
    prior_end = 0
    for window, callback in zip(windows, callbacks, strict=True):
        if (not isinstance(window, list) or len(window) != 5 or any(type(value) is not int for value in window)
                or window[:2] != callback[:2]):
            raise ValueError("A QPC window identifies a different timed callback.")
        _, _, thread_id, start, end = window
        if not 0 < thread_id < 2**32 or not prior_end <= start < end < 2**63:
            raise ValueError("A QPC window has an invalid thread or overlaps another callback.")
        prior_end = end
    return {"clock": clock["clock"], "frequencyHz": clock["frequencyHz"], "processId": clock["processId"],
            "threadIds": sorted({row[2] for row in windows}), "callbacks": len(windows),
            "captureRangeQpc": [windows[0][3], windows[-1][4]]}


def callback_wait_samples(trace, *, target_id="sidechain"):
    """Attribute sampled WCT states only to complete QPC windows on the same thread."""
    if "callbackClock" not in trace:
        raise ValueError("Wait-chain samples require callback QPC and thread identities.")
    binding = callback_clock(trace)
    receipt = trace["callbackWaitSamples"]
    if (not isinstance(receipt, dict) or receipt.get("method") != "windows-wct-sampled"
            or type(receipt.get("mutexControlObserved")) is not bool
            or ("highResolutionTimer" in receipt and type(receipt["highResolutionTimer"]) is not bool)
            or type(receipt.get("omitted")) is not int or receipt["omitted"] < 0
            or not isinstance(receipt.get("samples"), list) or len(receipt["samples"]) > 8192):
        raise ValueError("Invalid or unbounded Windows wait-chain observation.")
    windows = trace["callbackClock"]["windows"]
    windows_by_thread = defaultdict(list)
    for window in windows:
        windows_by_thread[window[2]].append(window)
    target_thread = receipt.get("targetThreadId")
    if "targetThreadId" in receipt and (type(target_thread) is not int or target_thread not in windows_by_thread):
        raise ValueError("The targeted wait observation must identify a selected callback thread.")
    first_start, last_end = binding["captureRangeQpc"]
    prior_end = 0
    counts = {"running": 0, "blocked": 0, "unknown": 0, "unattributed": 0}
    unattributed = dict.fromkeys(("other-thread", "outside-playback", "crosses-callback-boundary",
                                 "between-callbacks"), 0)
    covered = set()
    first_wait = None
    for index, row in enumerate(receipt["samples"]):
        if (not isinstance(row, list) or len(row) != 4 or any(type(value) is not int for value in row[:3])
                or row[3] not in ("running", "blocked", "unknown")):
            raise ValueError("Invalid wait-chain sample.")
        thread, start, end, state = row
        if not 0 < thread < 2**32 or not prior_end <= start < end < 2**63:
            raise ValueError("Invalid wait-chain sample thread or QPC interval.")
        if target_thread is not None and thread != target_thread:
            raise ValueError("A targeted wait sample names a different thread.")
        prior_end = end
        thread_windows = windows_by_thread.get(thread, ())
        next_index = bisect_right(thread_windows, start, key=lambda window: window[4])
        window = thread_windows[next_index] if next_index < len(thread_windows) else None
        if not thread_windows:
            reason = "other-thread"
        elif end <= first_start or start >= last_end:
            reason = "outside-playback"
        elif window and window[3] <= start < end <= window[4]:
            reason = None
        elif window and window[3] < end:
            reason = "crosses-callback-boundary"
        else:
            reason = "between-callbacks"
        if reason:
            counts["unattributed"] += 1
            unattributed[reason] += 1
            continue
        covered.add(window[3])
        counts[state] += 1
        if state == "blocked" and first_wait is None:
            first_wait = {"code": f"{target_id}-callback-wait-sampled", "targetId": target_id,
                          "pointer": f"/callbackWaitSamples/samples/{index}", "threadId": thread,
                          "qpc": [start, end], "projectFrame": window[0],
                          "cause": "Windows reported a blocked thread inside the measured callback."}
    if first_wait is not None and receipt["mutexControlObserved"]:
        status = "wait-observed"
    elif not receipt["mutexControlObserved"] or receipt["omitted"] or counts["unknown"]:
        status = "inconclusive"
    else:
        status = "no-wait-in-sampled-windows" if covered else "no-attributed-samples"
    return {"method": receipt["method"], "status": status, "clock": binding["clock"],
            "processId": binding["processId"], "frequencyHz": binding["frequencyHz"],
            "mutexControlObserved": receipt["mutexControlObserved"], "omitted": receipt["omitted"],
            **({"highResolutionTimer": receipt["highResolutionTimer"]} if "highResolutionTimer" in receipt else {}),
            "totalCallbacks": len(windows), "callbacksSampled": len(covered), "states": counts,
            "unattributedByReason": unattributed,
            **({"targetThreadId": target_thread} if target_thread is not None else {}),
            "findings": [] if first_wait is None else [first_wait]}


def history_gains(automation, frames, blocks, offset):
    history = {**automation, "blockFrames": {"offline": frames, "playback": blocks}}
    return tuple(islice(automation_scales(history, frames, "playback"), offset))


def check_detector_tap(path, native_detector, automation, partition, boundary):
    origin, end = partition["projectFrameRange"]
    frames = end - origin
    starts = set(accumulate([0, *partition["processorFrames"][:-1]]))
    if (type(boundary) is not int or not 0 < boundary < frames - 1 or boundary not in starts
            or not any(point["frame"] == boundary for point in automation["points"])):
        raise ValueError("The detector tap needs an authored automation point at an observed processor start.")
    tap = bounded_file(path, frames * 8)
    if len(tap) != frames * 8 or len(native_detector) != frames * 4:
        raise ValueError("The detector tap must include one raw and effective Float32 sample per project frame.")
    gains = automation_scales(automation, frames, "playback")
    actual = struct.iter_unpack("<ff", tap)
    expected_raw = struct.iter_unpack("<f", native_detector)
    peak, first = 0.0, None
    raw_matches = True
    around_boundary = []
    for frame, ((raw, effective), (source,), gain) in enumerate(zip(actual, expected_raw, gains, strict=True)):
        if not isfinite(raw) or not isfinite(effective):
            raise ValueError("The detector tap contains a non-finite sample.")
        expected = struct.unpack("<f", struct.pack("<f", source * gain))[0]
        error = abs(effective - expected)
        peak = max(peak, error)
        raw_matches &= raw == source
        if first is None and (raw != source or error > TOLERANCE):
            first = origin + frame
        if abs(frame - boundary) <= 1:
            around_boundary.append({"projectFrame": origin + frame, "raw": raw, "effective": effective,
                                    "expectedRaw": source, "expectedEffective": expected})
    return {"identity": identity(tap), "encoding": "float32le-raw-effective", "frames": frames,
            "rawMatches": raw_matches, "matches": first is None, "maxEffectiveAbsoluteError": peak,
            "effectiveAbsoluteTolerance": TOLERANCE, "firstDifferenceProjectFrame": first,
            "boundary": {"sourceFrame": boundary, "projectFrame": origin + boundary,
                         "hostBlockStart": any(start == origin + boundary for start, _ in partition["hostCallbacks"]),
                         "samples": around_boundary}}


def check(source, automation, trace, capture, host, module, project, origin, scope, **options):
    artifacts = {name: host_artifact_identity(path)
                 for name, path in (("hostExecutable", host), ("processorModule", module), ("hostProject", project))}
    return replay(source, automation, trace, capture, artifacts, origin, scope, **options)


def replay(source, automation, trace, capture, artifacts, origin, scope, *,
           compare_reset_model=False, seek_frame=None, history_trace=None, require_processor_budget=False,
           detector_tap=None, automation_boundary=None, require_callback_budget=False):
    if not __debug__:
        raise ValueError("Run without Python optimization to verify the native detector fixture.")
    manifest, files, wet = fixture(source)
    rate, frames = manifest["sampleRateHz"], manifest["frames"]
    trace_bytes = bounded_file(trace, 1024 * 1024)
    trace_data = json.loads(trace_bytes)
    if not isinstance(trace_data, dict):
        raise ValueError("Expected a complete callback trace on the requested project frame clock.")
    repeats = trace_data.get("fixtureRepeatCount", 1)
    if type(repeats) is not int or not 1 <= repeats <= MAX_FIXTURE_REPEATS:
        raise ValueError("The callback trace declares an invalid fixture repetition count.")
    base_frames = frames
    if repeats != 1:
        if seek_frame is not None:
            raise ValueError("The sustained fixture is a continuous run from its beginning.")
        files = repeated_inputs(manifest, files, repeats)
        frames *= repeats
        manifest = {**manifest, "frames": frames, "files": {name: identity(data) for name, data in files.items()}}
    if (seek_frame is None) != (history_trace is None):
        raise ValueError("The seek frame and history trace are required together.")
    if (detector_tap is None) != (automation_boundary is None) or (detector_tap is not None and seek_frame is not None):
        raise ValueError("A detector tap needs an automation boundary and a full playback capture.")
    capture_origin = origin if seek_frame is None else seek_frame
    offset = capture_origin - origin
    if seek_frame is not None and not 0 < offset < frames:
        raise ValueError("The seek frame must lie inside the fixture.")
    capture_frames = frames - offset
    partition = block_partition(trace_data, capture_origin, capture_frames, rate, scope)
    activity = callback_activity(trace_data)
    automation_bytes = bounded_file(automation, 128 * 1024)
    points = json.loads(automation_bytes)
    if repeats != 1:
        points = repeated_points(points, base_frames, repeats)
    processor_frames = partition["processorFrames"]
    fader = {"interpolation": "linear-amplitude-per-block", "points": points}
    prefix = ()
    if history_trace is not None:
        history_bytes = bounded_file(history_trace, 1024 * 1024)
        history = block_partition(json.loads(history_bytes), origin, frames, rate, scope)
        prefix = history_gains(fader, frames, history["processorFrames"], offset)
        # A placeholder prefix keeps the post-seek automation on the original fixture clock.
        processor_frames = [offset, *processor_frames]
    route = {"tapPoint": "postFader", "detectorGainDb": 0, "faderAutomation": {
        **fader, "blockFrames": {"offline": min(frames, 65536), "playback": processor_frames},
    }}
    expected = routed_wet(manifest, files, wet, route, mode="playback", gain_prefix=prefix)[offset * 8:]
    raw = bounded_file(capture, capture_frames * 8)
    if len(raw) != capture_frames * 8:
        raise ValueError("The capture must have one interleaved stereo Float32 frame per compared project frame.")
    samples = tuple(sample for (sample,) in struct.iter_unpack("<f", raw))
    if not all(isfinite(sample) for sample in samples):
        raise ValueError("The capture contains a non-finite sample.")
    capture_manifest = {**manifest, "frames": capture_frames}
    playback = compare_frames(capture_manifest, rate, samples, identity(raw), "float32", expected)
    report = {"format": FORMAT, "sourceArchive": manifest["sourceArchive"],
            "program": manifest["files"]["program.wav"], "detector": manifest["files"]["detector.wav"],
            **artifacts, "callbackTrace": identity(trace_bytes),
            "automation": identity(automation_bytes), "partition": partition,
            **({"callbackActivity": activity} if "activity" in trace_data else {}),
            "playback": playback}
    if detector_tap is not None:
        report["detectorTap"] = check_detector_tap(detector_tap, files["detector.wav"][-frames * 4:],
                                                  route["faderAutomation"], partition, automation_boundary)
    if require_processor_budget:
        report["processorPeriodBudget"] = processor_period_budget(trace_data)
    if repeats != 1:
        report["fixtureRepeatCount"] = repeats
    if require_callback_budget:
        report["callbackPeriodBudget"] = callback_period_budget(trace_data)
    if "wholeCallbackActivity" in trace_data:
        budget = callback_period_budget(trace_data) if not require_callback_budget else report["callbackPeriodBudget"]
        if budget["status"] == "no-callbacks":
            raise ValueError("Full callback activity needs measured timing windows.")
        report["wholeCallbackActivity"] = observed_activity(
            trace_data["wholeCallbackActivity"], trace_data["callbackWindows"],
            "plugin-callback-thread", "process-during-plugin-callback",
        )
    if "callbackClock" in trace_data:
        if "callbackPeriodBudget" not in report:
            callback_period_budget(trace_data)
        report["callbackClock"] = callback_clock(trace_data)
    if "callbackWaitSamples" in trace_data:
        report["callbackWaitSamples"] = callback_wait_samples(trace_data)
    if history_trace is not None:
        cold_pcm = routed_wet(manifest, files, wet, route, mode="playback", gain_prefix=prefix, reset_before=[offset])
        report["seek"] = {"projectFrame": seek_frame, "historyTrace": identity(history_bytes),
                          "historyFrames": offset,
                          "coldStart": compare_frames(capture_manifest, rate, samples, playback["output"],
                                                      "float32", cold_pcm[offset * 8:])}
    if compare_reset_model:
        boundaries = list(accumulate(partition["processorFrames"]))[:-1]
        reset_pcm = routed_wet(manifest, files, wet, route, mode="playback",
                               gain_prefix=prefix, reset_before=[offset + frame for frame in boundaries])
        report["resetModel"] = {"resetProjectFrames": [capture_origin + frame for frame in boundaries],
                                "comparison": compare_frames(capture_manifest, rate, samples, playback["output"],
                                                             "float32", reset_pcm[offset * 8:])}
    return report


def compare_hosts(primary, peer, *, require_distinct_modules=False):
    if primary["hostExecutable"]["sha256"] == peer["hostExecutable"]["sha256"]:
        raise ValueError("The two runs must use different host executable bytes.")
    same_module = primary["processorModule"] == peer["processorModule"]
    if require_distinct_modules and same_module:
        raise ValueError("The two runs must use different processor module bytes.")
    common = ("sourceArchive", "program", "detector", "automation")
    if any(primary[key] != peer[key] for key in common):
        raise ValueError("The two runs must use the same source fixture and automation.")
    if (primary["partition"]["projectFrameRange"] != peer["partition"]["projectFrameRange"]
            or primary["playback"]["sampleRateHz"] != peer["playback"]["sampleRateHz"]):
        raise ValueError("The two runs must cover the same project range and sample rate.")
    return {"format": "OSTF-Sidechain-Callback-Comparison-1",
            "audioMatches": primary["playback"]["matches"] and peer["playback"]["matches"],
            "sameProcessorModule": same_module,
            "identicalCapture": primary["playback"]["output"] == peer["playback"]["output"],
            "runs": [primary, peer]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("automation", type=Path, help="JSON list of source-relative frame and gainDb points")
    parser.add_argument("trace", type=Path)
    parser.add_argument("capture", type=Path, help="Interleaved stereo Float32 restricted to the compared range")
    parser.add_argument("--host-executable", required=True, type=Path)
    parser.add_argument("--processor-module", required=True, type=Path)
    parser.add_argument("--host-project", required=True, type=Path)
    parser.add_argument("--project-origin", required=True, type=int)
    parser.add_argument("--scope", choices=SCOPES, required=True)
    parser.add_argument("--peer", nargs=5, type=Path, metavar=("TRACE", "CAPTURE", "HOST", "MODULE", "PROJECT"),
                        help="Replay a second host from the same inputs, project origin and scope")
    parser.add_argument("--require-distinct-modules", action="store_true",
                        help="Require different module bytes in the two host runs")
    parser.add_argument("--verify-report", type=Path, help="Require the recomputed report to equal a saved JSON report")
    parser.add_argument("--compare-reset-model", action="store_true",
                        help="Also compare against resetting the envelope at every processor boundary")
    parser.add_argument("--seek-frame", type=int, help="First captured project frame after seeking")
    parser.add_argument("--history-trace", type=Path, help="Full-playback trace used to reconstruct the prefix")
    parser.add_argument("--require-no-activity", action="store_true",
                        help="Require calibrated heap and process I/O counters with no observed activity in the compared spans")
    parser.add_argument("--require-no-callback-activity", action="store_true",
                        help="Require calibrated heap and process I/O counters for full plug-in callbacks")
    parser.add_argument("--require-processor-budget", action="store_true",
                        help="Require at least one complete callback and no observed DSP period overrun")
    parser.add_argument("--require-callback-budget", action="store_true",
                        help="Require every full plug-in callback overlapping the fixture to meet its period")
    parser.add_argument("--detector-tap", type=Path, help="Interleaved raw/effective mono detector Float32 pairs")
    parser.add_argument("--peer-detector-tap", type=Path, help="Detector pairs from the second host")
    parser.add_argument("--automation-boundary", type=int, help="Source-relative automation point at a processor start")
    args = parser.parse_args()
    if args.require_distinct_modules and args.peer is None:
        parser.error("--require-distinct-modules requires --peer")
    if args.peer_detector_tap and not (args.peer and args.detector_tap):
        parser.error("--peer-detector-tap requires a peer and the primary tap.")
    if args.peer and args.detector_tap and not args.peer_detector_tap:
        parser.error("Supply detector pairs for both hosts.")
    try:
        options = {"compare_reset_model": args.compare_reset_model, "seek_frame": args.seek_frame,
                   "history_trace": args.history_trace, "require_processor_budget": args.require_processor_budget,
                   "require_callback_budget": args.require_callback_budget}
        primary = check(args.source, args.automation, args.trace, args.capture, args.host_executable,
                        args.processor_module, args.host_project, args.project_origin, args.scope,
                        detector_tap=args.detector_tap, automation_boundary=args.automation_boundary, **options)
        runs = [primary]
        if args.peer:
            runs.append(check(args.source, args.automation, *args.peer, args.project_origin, args.scope,
                              detector_tap=args.peer_detector_tap, automation_boundary=args.automation_boundary, **options))
        if args.require_no_activity:
            for run in runs:
                outcome = run.setdefault("callbackActivity", {"status": "not-supplied"})["status"]
                run["activityRequirement"] = "met" if outcome == "none-observed" else "unmet"
        if args.require_no_callback_activity:
            for run in runs:
                outcome = run.get("wholeCallbackActivity", {}).get("status")
                run["wholeCallbackActivityRequirement"] = "met" if outcome == "none-observed" else "unmet"
        report = compare_hosts(*runs, require_distinct_modules=args.require_distinct_modules) if args.peer else primary
        passed = all(run["playback"]["matches"] and run.get("activityRequirement") != "unmet"
                     and run.get("wholeCallbackActivityRequirement") != "unmet"
                     and run.get("detectorTap", {"matches": True})["matches"]
                     and run.get("callbackPeriodBudget", {"status": "met"})["status"] == "met"
                     and run.get("processorPeriodBudget", {"status": "met"})["status"] == "met" for run in runs)
        if args.peer:
            report["matches"] = passed
        if args.verify_report and json.loads(bounded_file(args.verify_report, 4 * 1024 * 1024)) != report:
            raise ValueError("The recomputed callback result differs from the saved report.")
        print(json.dumps(report, indent=2, allow_nan=False))
        return int(not passed)
    except (AssertionError, KeyError, OSError, TypeError, ValueError) as error:
        print(json.dumps({"format": FORMAT, "status": "refused", "reason": str(error)}))
        return 1


if __name__ == "__main__":
    sys.exit(main())
