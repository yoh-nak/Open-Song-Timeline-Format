# SPDX-License-Identifier: MIT
"""Compare saved native linear gain playback against a reviewed PCM reference."""

import argparse
from importlib import import_module
import json
from pathlib import Path

from ostfp_handoff_preview import LIMITS, digest
from preset_map_inputs import read_bounded


PACKETS = import_module("check-wasapi-packet-clock")
WAV = import_module("check-retained-dawproject-capture")
FRAME_BYTES = 8


def linear_reference(offline):
    plan = offline["automationPlan"]
    segments = plan["segments"]
    scope = offline["scope"]
    if scope == "offline-native-linear-gain-recall":
        expected = {row["activeFloat32Sha256"] for row in offline["blockObservations"]}
    elif scope == "authored-native-linear-gain":
        expected = {offline["activeFloat32Sha256"]}
    else:
        raise ValueError("Expected an authored or verified offline reference for native linear gain.")
    rate = offline.get("sampleRateHz", 48000)
    if (len(expected) != 1
            or type(rate) is not int or rate not in (48000, 96000)
            or plan["clock"] != "project-audio-frame"
            or plan["parameter"]["delivery"] != "sample-hold-per-frame" or not segments):
        raise ValueError("Expected one reference waveform for frame-held linear gain.")
    start, end = segments[0]["startFrame"], segments[-1]["endFrame"]
    return start, end, expected.pop(), rate


def playing_callbacks(trace, callback_pcm, rate, *, allow_pcm_prefix=False):
    """Map contiguous playing callbacks to their project frame and capture offsets."""
    pcm = trace["callbackPcm"]
    playing = trace["playingTimeline"]
    timing = trace["callbackTiming"]
    if (trace["sampleRate"] != rate or trace["omitted"]
            or playing["omitted"] or timing["omitted"] or not playing["blocks"]
            or pcm["encoding"] != "float32-interleaved" or pcm["byteOrder"] != "little"
            or pcm["channels"] != 2 or not pcm["written"]
            or len(callback_pcm) != pcm["frames"] * FRAME_BYTES):
        raise ValueError(f"Expected complete stereo playback traces at the reference rate of {rate} Hz.")

    blocks = {}
    cursor = 0
    for size, nanoseconds, status in timing["blocks"]:
        if type(size) is not int or size <= 0 or type(nanoseconds) is not int or nanoseconds < 0:
            raise ValueError("Invalid callback size or duration.")
        blocks[cursor] = (size, nanoseconds, status)
        cursor += size
    if (cursor != pcm["activationFrames"] or pcm["frames"] > cursor
            or (not allow_pcm_prefix and cursor != pcm["frames"])):
        raise ValueError("Callback frame totals differ from the retained PCM.")
    first = playing["blocks"][0][0]
    frame = 0
    result = []
    for observed, seconds in playing["blocks"]:
        if (observed != first + frame or observed not in blocks or type(seconds) is not int
                or abs(seconds * rate - frame * (1 << 31)) > rate):
            raise ValueError("Playback callback positions are not contiguous from project frame zero.")
        size, nanoseconds, status = blocks[observed]
        if observed + size > pcm["frames"]:
            raise ValueError("The retained PCM ends inside the playing callback timeline.")
        result.append((frame, observed, size, nanoseconds, status))
        frame += size
    return result


def callback_resources(trace, playing):
    """Report only the measured Windows counters for the verified playing callbacks."""
    if "callbackResourceActivity" not in trace:
        return {"status": "not-measured"}
    observation = trace["callbackResourceActivity"]
    names = ("allocations", "frees", "reads", "writes", "otherIo")
    control = observation["control"]
    rows = observation["blocks"]
    timing = trace["callbackTiming"]["blocks"]
    if (observation["complete"] is not True
            or observation["heapScope"] != "callback-thread-debug-crt"
            or observation["ioScope"] != "host-process-during-callback"
            or len(rows) != len(timing)
            or any(type(row) is not list or len(row) != len(names)
                   or any(type(value) is not int or value < 0 for value in row)
                   for row in [control, *rows])
            or not all(control[i] > 0 for i in (0, 1, 2))):
        raise ValueError("Incomplete or uncalibrated callback resource observation.")
    playing_offsets = {offset for _, offset, _, _, _ in playing}
    totals = dict.fromkeys(names, 0)
    cursor = 0
    for (frames, _, _), row in zip(timing, rows, strict=True):
        if cursor in playing_offsets:
            for name, value in zip(names, row, strict=True):
                totals[name] += value
        cursor += frames
    return {"status": "activity-observed" if any(totals.values()) else "none-observed",
            "heapScope": observation["heapScope"], "ioScope": observation["ioScope"],
            "control": dict(zip(names, control, strict=True)), "totals": totals,
            "blockingIo": "not-measured"}


def callback_qpc_spans(trace, playing):
    """Validate raw QPC coordinates and select the verified playback windows."""
    if "callbackQpcSpans" not in trace:
        return None
    clock = trace["callbackQpcSpans"]
    timing = trace["callbackTiming"]["blocks"]
    rows = clock["blocks"]
    controls = [clock["readControl"], clock["waitControl"]]
    if (clock["complete"] is not True or clock["clock"] != "windows-qpc"
            or type(clock["frequencyHz"]) is not int or not 0 < clock["frequencyHz"] < 2**63
            or type(clock["processId"]) is not int or not 0 < clock["processId"] < 2**32
            or len(rows) != len(timing)
            or any(type(row) is not list or len(row) != 3 or any(type(x) is not int for x in row)
                   or not 0 < row[0] < 2**32 or not 0 <= row[1] <= row[2] < 2**63
                   for row in [*controls, *rows])
            or controls[0][1] >= controls[0][2] or controls[1][1] >= controls[1][2]
            or controls[0][2] > controls[1][1]
            or any(left[2] > right[1] for left, right in zip([controls[-1], *rows], rows))):
        raise ValueError("Incomplete or inconsistent QPC callback windows.")
    project_frames = {offset: frame for frame, offset, _, _, _ in playing}
    cursor = 0
    windows = []
    for (frames, duration, _), (thread, start, end) in zip(timing, rows, strict=True):
        # The raw timestamps bracket the steady-clock measurement, with one tick for rounding.
        if duration * clock["frequencyHz"] > (end - start + 1) * 1_000_000_000:
            raise ValueError("A QPC callback window is shorter than its measured duration.")
        if cursor in project_frames:
            windows.append([project_frames[cursor], frames, thread, start, end])
        cursor += frames
    return {"clock": clock["clock"], "frequencyHz": clock["frequencyHz"], "processId": clock["processId"],
            "readControl": controls[0], "waitControl": controls[1], "windows": windows}


def verify_callbacks(offline, trace, callback_pcm):
    start, end, expected, rate = linear_reference(offline)
    if not 0 <= start < end:
        raise ValueError("Invalid reviewed callback window.")
    blocks = playing_callbacks(trace, callback_pcm, rate)
    active = []
    for frame, _, size, nanoseconds, status in blocks:
        if frame < end and frame + size > start:
            if status != 1:
                raise ValueError(f"Playback callback failed at project frame {frame}.")
            active.append((size, nanoseconds))
    if blocks[-1][0] + blocks[-1][2] < end:
        raise ValueError("Playback ended before the reference window.")

    first = blocks[0][1]
    left, right = first + start, first + end
    window = callback_pcm[left * FRAME_BYTES:right * FRAME_BYTES]
    fingerprint = digest(window)
    if fingerprint != expected:
        raise ValueError("Playback callback PCM differs from the reference.")
    return {"activeFrames": end - start, "activeFloat32Sha256": fingerprint, "sampleRateHz": rate,
            "activeCallbacks": len(active), "observedBlockSizes": sorted({size for size, _ in active}),
            "maxActiveCallbackNanoseconds": max(ns for _, ns in active)}, (left, right)


def verify(offline, trace, callback_pcm, capture, loopback, capture_start):
    report, (left, right) = verify_callbacks(offline, trace, callback_pcm)
    if capture["sampleRateHz"] != report["sampleRateHz"]:
        raise ValueError("Capture and playback callback rates differ.")
    packets = PACKETS.inspect(capture, loopback, [capture_start])
    comparison = PACKETS.compare_master(capture, loopback, packets["anchors"][0], callback_pcm,
                                       left, (left, right), require_continuity=True)
    if not comparison["continuity"]["matches"]:
        raise ValueError(f"Digital playback is discontinuous or differs from callback PCM: {comparison['continuity']}")
    return {**report, "captureStartFrame": capture_start, "capture": comparison}


def verify_exports(offline, before, reopened):
    """Compare fixed-window stereo WAV exports before and after fresh reopen."""
    start, end, expected, rate = linear_reference(offline)
    if not 0 <= start < end:
        raise ValueError("Invalid reviewed export window.")
    before_frames, before_pcm = WAV.float32_wave(before, 2, rate)
    reopened_frames, reopened_pcm = WAV.float32_wave(reopened, 2, rate)
    if before_frames <= end or before_frames != reopened_frames:
        raise ValueError("Expected equal export lengths with surrounding silence.")
    for phase, pcm in (("before", before_pcm), ("reopened", reopened_pcm)):
        if any(pcm[:start * FRAME_BYTES]) or any(pcm[end * FRAME_BYTES:]):
            raise ValueError(f"{phase}: export has samples outside the reviewed window.")
        if digest(pcm[start * FRAME_BYTES:end * FRAME_BYTES]) != expected:
            raise ValueError(f"{phase}: export PCM differs from the reference.")
    return {"frames": before_frames, "pcmSha256": digest(before_pcm)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("offline_report", type=Path)
    parser.add_argument("trace", type=Path)
    parser.add_argument("callback_pcm", type=Path)
    parser.add_argument("packet_clock", type=Path, nargs="?")
    parser.add_argument("loopback", type=Path, nargs="?")
    parser.add_argument("capture_start_frame", type=int, nargs="?",
                        help="Independently aligned start of the active window in capture PCM")
    parser.add_argument("--callback-only", action="store_true",
                        help="Check the DAW callback against the offline reference without a digital capture")
    parser.add_argument("--exports", nargs=2, type=Path, metavar=("BEFORE_WAV", "REOPENED_WAV"),
                        help="Check Float32 exports before and after a fresh process reopened the saved project")
    args = parser.parse_args()
    capture_args = args.packet_clock, args.loopback, args.capture_start_frame
    if args.callback_only and any(item is not None for item in capture_args):
        parser.error("Omit capture arguments with --callback-only.")
    if not args.callback_only and any(item is None for item in capture_args):
        parser.error("Supply all capture arguments or use --callback-only.")

    def read(path):
        return read_bounded(path, LIMITS.max_expanded_bytes)

    def read_pcm(path):
        return read_bounded(path, 96000 * 10 * FRAME_BYTES)

    try:
        reference = json.loads(read(args.offline_report))
        trace, callback = json.loads(read(args.trace)), read_pcm(args.callback_pcm)
        if args.callback_only:
            report, window = verify_callbacks(reference, trace, callback)
            report.update(callbackFrameRange=window, captureStatus="not-checked")
        else:
            report = verify(reference, trace, callback, json.loads(read(args.packet_clock)), read_pcm(args.loopback),
                            args.capture_start_frame)
        if args.exports is not None:
            report["exports"] = verify_exports(reference, *(read(path) for path in args.exports))
    except (KeyError, IndexError, TypeError, ValueError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
