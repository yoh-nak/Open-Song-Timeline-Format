# SPDX-License-Identifier: MIT
"""Correlate normalized external Windows events with recorded CLAP callback windows."""

from argparse import ArgumentParser
from bisect import bisect_right
from collections import defaultdict
from importlib import import_module
from pathlib import Path
import json
import sys

from check_sidechain_callback_clock import (
    bounded_file, callback_clock, callback_period_budget, callback_wait_samples, identity,
)


TRACE_FORMAT = "OSTF-Windows-QPC-Spans-1"
CONTROL_FORMAT = "OSTF-Windows-QPC-Controls-1"
KINDS = ("wait", "file-io")


def bounds(record):
    start, end = record.get("startQpc"), record.get("endQpc")
    if type(start) is not int or type(end) is not int or not 0 <= start < end < 2**63:
        raise ValueError("Expected a valid half-open QPC interval.")
    return start, end


def thread_key(record):
    key = record.get("processId"), record.get("threadId")
    if any(type(value) is not int or not 0 < value < 2**32 for value in key):
        raise ValueError("Invalid process or thread identity.")
    return key


def match(plugin, trace, controls):
    callback_period_budget(plugin)
    clock = callback_clock(plugin)
    return match_windows(clock, plugin["callbackClock"]["windows"], trace, controls,
                         "OSTF-Sidechain-External-Callback-Trace-1")


def match_gain(replay, size, trace):
    callbacks = replay["restoredGain"]["callbacks"]
    run = callbacks["runs"][str(size)]
    qpc = run["qpc"]
    windows = qpc["windows"]
    if (callbacks["scope"] != "native-gain-insertion-output-on-dummy-device"
            or type(size) is not int or size not in (256, 1024)
            or run["blockFrames"] != size or run["playingCallbacks"] != len(windows)
            or run["projectCoverage"] != [0, len(windows) * size]):
        raise ValueError("Expected a restored gain playback replay at the selected block size.")
    clock = callback_clock({"callbackClock": qpc,
                            "callbackWindows": [[i * size, size] for i in range(len(windows))]})
    return match_playback_windows(clock, qpc, trace, "OSTF-Gain-External-Callback-Trace-1")


def match_playback_windows(clock, qpc, trace, result_format):
    controls = {"format": CONTROL_FORMAT, "clock": clock["clock"], "frequencyHz": clock["frequencyHz"],
                "captureId": trace.get("captureId"), "markers": {}}
    for kind, field in (("wait", "waitControl"), ("file-io", "readControl")):
        thread, start, end = qpc[field]
        controls["markers"][kind] = {"processId": clock["processId"], "threadId": thread,
                                    "startQpc": start, "endQpc": end}
    return match_windows(clock, qpc["windows"], trace, controls, result_format)


def playback(trace, pcm, external, *, sampled=False):
    # These helpers also qualify the clock for the saved-gain playback example.
    sdk_examples = str(Path(__file__).resolve().parents[1])
    if sdk_examples not in sys.path:
        sys.path.insert(0, sdk_examples)
    gain = import_module("check-native-linear-gain-playback")
    rate = trace["sampleRate"]
    if type(rate) is not int or not 1 <= rate <= 768000:
        raise ValueError("Invalid playback sample rate.")
    blocks = gain.playing_callbacks(trace, pcm, rate)
    if any(type(status) is not int or status != 1 for _, _, _, _, status in blocks):
        raise ValueError("External observations require completed playback callbacks.")
    qpc = gain.callback_qpc_spans(trace, blocks)
    if qpc is None:
        raise ValueError("External observations require complete QPC playback windows.")
    return match_playback_observation(qpc, blocks, external, sampled=sampled)


def match_playback_observation(qpc, blocks, external, *, sampled=False):
    """Attribute an observation to exactly the selected, completed callbacks."""
    bundle = {"callbackClock": qpc, "callbackWindows": [[frame, size] for frame, _, size, _, _ in blocks]}
    clock = callback_clock(bundle)
    if not sampled:
        return match_playback_windows(clock, qpc, external, "OSTF-Playback-External-Callback-Trace-1")
    observer = external.get("observerProcessId")
    if (external.get("processId") != clock["processId"] or external.get("frequencyHz") != clock["frequencyHz"]
            or type(observer) is not int or not 0 < observer < 2**32 or observer == clock["processId"]):
        raise ValueError("The independent samples must identify the playback process and QPC clock.")
    result = callback_wait_samples({**bundle, "callbackWaitSamples": external}, target_id="playback")
    return {**result, "observerProcessId": observer, "scope": "independent-sampled-playback-windows",
            "realTime": "requires-check"}


def match_windows(clock, callback_windows, trace, controls, result_format):
    capture_id = trace.get("captureId")
    if (trace.get("format") != TRACE_FORMAT or controls.get("format") != CONTROL_FORMAT
            or any(record.get("clock") != clock["clock"] or type(record.get("frequencyHz")) is not int
                   or record["frequencyHz"] != clock["frequencyHz"] for record in (trace, controls))
            or not isinstance(capture_id, str) or not capture_id.strip() or len(capture_id) > 128
            or controls.get("captureId") != capture_id):
        raise ValueError("The trace and controls must identify one capture and the observed QPC clock.")
    if type(trace.get("lostEvents")) is not int or trace["lostEvents"] != 0:
        raise ValueError("An external trace with lost or unaccounted events cannot be checked.")
    if trace.get("collectedKinds") not in (list(KINDS), list(reversed(KINDS))):
        raise ValueError("The external trace must cover wait and file I/O events.")
    collected = trace.get("collectedProcesses")
    if (not isinstance(collected, list) or len(collected) > 1024
            or any(type(pid) is not int or not 0 < pid < 2**32 for pid in collected)):
        raise ValueError("Expected the process IDs covered by the external capture.")
    collected = set(collected)
    start, end = bounds(trace)
    first, last = clock["captureRangeQpc"]
    if clock["processId"] not in collected or not start <= first < last <= end:
        raise ValueError("The external trace does not cover the callback process and time range.")

    event_scope = trace.get("eventScope")
    coverage = {}
    if "eventScope" in trace or "threadCoverage" in trace:
        coverage_rows = trace.get("threadCoverage")
        if (event_scope != "kernel-scheduler-wait-and-file-read" or not isinstance(coverage_rows, list)
                or not 0 < len(coverage_rows) <= 1024):
            raise ValueError("Expected kernel event scope and covered thread lifetimes.")
        for row in coverage_rows:
            if not isinstance(row, dict):
                raise ValueError("Invalid kernel thread coverage.")
            key = thread_key(row)
            left, right = bounds(row)
            if key in coverage or key[0] not in collected or not start <= left < right <= end:
                raise ValueError("Kernel thread coverage is duplicated or outside the capture.")
            coverage[key] = left, right

    def require_coverage(key, left, right):
        if coverage and (key not in coverage or not coverage[key][0] <= left < right <= coverage[key][1]):
            raise ValueError("Kernel events do not cover the complete callback, control or event thread interval.")

    windows = defaultdict(list)
    for frame, _, tid, left, right in callback_windows:
        require_coverage((clock["processId"], tid), left, right)
        row = (left, right, frame, tid)
        windows[(clock["processId"], tid)].append(row)
        windows[(clock["processId"], None)].append(row)
    ends = {key: [row[1] for row in rows] for key, rows in windows.items()}

    def overlaps(key, left, right):
        rows = windows.get(key, ())
        for index in range(bisect_right(ends.get(key, ()), left), len(rows)):
            window = rows[index]
            if window[0] >= right:
                break
            yield window

    markers = controls.get("markers")
    if not isinstance(markers, dict) or set(markers) != set(KINDS):
        raise ValueError("Expected independently marked wait and file I/O positive controls.")
    control_windows = {}
    for kind, marker in markers.items():
        if not isinstance(marker, dict):
            raise ValueError("Invalid positive control.")
        key = thread_key(marker)
        left, right = bounds(marker)
        if key[0] not in collected or not start <= left < right <= end or any(overlaps(key, left, right)):
            raise ValueError("Positive controls must be covered and must stay outside the measured callbacks.")
        require_coverage(key, left, right)
        control_windows[kind] = key, left, right

    events = trace.get("events")
    if not isinstance(events, list) or len(events) > 10000:
        raise ValueError("Expected at most 10000 normalized events.")
    seen_controls, seen_events = set(), set()
    hits = dict.fromkeys(KINDS, 0)
    affected = {kind: set() for kind in KINDS}
    other_thread_hits = dict.fromkeys(KINDS, 0)
    other_thread_frames = {kind: set() for kind in KINDS}
    for event in events:
        if not isinstance(event, dict) or event.get("kind") not in KINDS:
            raise ValueError("Unsupported normalized event kind.")
        kind = event["kind"]
        key = thread_key(event)
        left, right = bounds(event)
        event_key = kind, key, left, right
        if key[0] not in collected or not start <= left < right <= end or event_key in seen_events:
            raise ValueError("An event is duplicated or lies outside the declared capture.")
        require_coverage(key, left, right)
        seen_events.add(event_key)
        control_key, control_start, control_end = control_windows[kind]
        if key == control_key and max(left, control_start) < min(right, control_end):
            seen_controls.add(kind)
        touched = list(overlaps(key, left, right))
        if touched:
            hits[kind] += 1
            affected[kind].update(row[2] for row in touched)

        pid, tid = key
        concurrent_frames = [row[2] for row in overlaps((pid, None), left, right) if row[3] != tid]
        if concurrent_frames:
            other_thread_hits[kind] += 1
            other_thread_frames[kind].update(concurrent_frames)

    if seen_controls != set(KINDS):
        raise ValueError("The trace does not contain both marked positive controls.")
    return {
        "format": result_format, "captureId": capture_id, "callbackClock": clock,
        "matchedEvents": hits, "affectedProjectFrames": {kind: sorted(affected[kind]) for kind in KINDS},
        "otherThreadsInHost": {"events": other_thread_hits,
                               "concurrentProjectFrames": {kind: sorted(other_thread_frames[kind]) for kind in KINDS}},
        "scope": "normalized-windows-events-on-recorded-callback-threads",
        **({"eventScope": event_scope} if coverage else {}),
        "realTime": "requires-check",
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("callback_trace", type=Path)
    parser.add_argument("external_trace", type=Path)
    parser.add_argument("controls", type=Path, nargs="?")
    parser.add_argument("--gain-block-frames", type=int, choices=(256, 1024),
                        help="Read playback windows and control markers from a restored gain replay.")
    parser.add_argument("--playback-pcm", type=Path, help="Match raw CLAP playback QPC windows and stereo PCM.")
    parser.add_argument("--wait-samples", action="store_true",
                        help="With --playback-pcm, read independent sampled WCT states instead of event intervals.")
    args = parser.parse_args()
    if sum(value is not None for value in (args.controls, args.gain_block_frames, args.playback_pcm)) != 1:
        parser.error("Provide separate controls, --gain-block-frames or --playback-pcm.")
    if args.wait_samples and args.playback_pcm is None:
        parser.error("--wait-samples requires --playback-pcm.")
    try:
        sources = [
            ("callbackTrace", args.callback_trace, 1024 * 1024),
            ("externalTrace", args.external_trace, 4 * 1024 * 1024),
        ]
        if args.controls is not None:
            sources.append(("controls", args.controls, 16384))
        inputs = {key: bounded_file(path, limit) for key, path, limit in sources}
        documents = [json.loads(raw) for raw in inputs.values()]
        if any(not isinstance(document, dict) for document in documents):
            raise ValueError("All inputs must be JSON objects.")
        if args.playback_pcm is not None:
            inputs["callbackPcm"] = bounded_file(args.playback_pcm, 16 * 1024 * 1024)
            result = playback(documents[0], inputs["callbackPcm"], documents[1], sampled=args.wait_samples)
        elif args.gain_block_frames is not None:
            result = match_gain(documents[0], args.gain_block_frames, documents[1])
        else:
            result = match(*documents)
        result["inputs"] = {key: identity(raw) for key, raw in inputs.items()}
        print(json.dumps(result, indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not correlate the external trace: {error}\n")


if __name__ == "__main__":
    main()
