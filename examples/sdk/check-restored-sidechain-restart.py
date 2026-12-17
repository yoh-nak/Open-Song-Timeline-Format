# SPDX-License-Identifier: MIT
"""Verify restored sidechain playback after a stop or live seek to frame zero."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack
import sys


CAPTURE = import_module("check-clap-sidechain-device-callback")


def phases(trace, pcm, rate):
    timeline = trace["playingTimeline"]
    blocks = timeline["blocks"]
    zeros = [index for index, (_, seconds) in enumerate(blocks) if seconds == 0]
    if len(zeros) != 2 or zeros[0] != 0:
        raise ValueError("Expected exactly two playing phases starting at project frame zero.")
    first, restart = (
        CAPTURE.CALLBACK.playing_callbacks(
            {**trace, "playingTimeline": {**timeline, "blocks": phase}},
            pcm,
            rate,
        )
        for phase in (blocks[:zeros[1]], blocks[zeros[1]:])
    )
    if first[-1][1] + first[-1][2] > restart[0][1]:
        raise ValueError("The two playback phases overlap in the retained callback capture.")
    return first, restart


def read_live_seek(path, rate):
    data = CAPTURE.PACKETS.read_bounded(path, 4096)
    lines = data.decode("utf-8").splitlines()
    pairs = [line.split("=", 1) for line in lines]
    if any(len(pair) != 2 for pair in pairs):
        raise ValueError("Expected key=value entries in the host transport log.")
    fields = dict(pairs)
    required = {"host", "backend", "deviceClock", "seekBefore",
                "stateBefore", "stateAfter", "endPosition"}
    if (len(fields) != len(pairs) or fields.keys() - {"seekTarget", "seekAfter"} != required or not fields["host"] or not fields["backend"]
            or float(fields["deviceClock"]) != rate
            or fields["stateBefore"] != "1" or fields["stateAfter"] != "1"
            or float(fields.get("seekTarget", fields.get("seekAfter", "nan"))) != 0):
        raise ValueError("Expected a host seek to frame zero while playback remained active.")
    before, end = float(fields["seekBefore"]), float(fields["endPosition"])
    observed = float(fields["seekAfter"]) if "seekAfter" in fields else None
    if not (isfinite(end) and 0 < before < end and (observed is None or 0 <= observed < before)):
        raise ValueError("Invalid host transport positions.")
    return {"host": fields["host"], "backend": fields["backend"],
            "fromSeconds": before, "toSeconds": 0, "observedSecondsAfter": observed, "endSeconds": end,
            "logSha256": sha256(data).hexdigest()}


def sampled_waits(trace, groups, observation_path):
    tool_dir = str(Path(__file__).resolve().parent / "tools-editing")
    if tool_dir not in sys.path:
        sys.path.insert(0, tool_dir)
    match_waits = import_module("check_sidechain_wait_trace").match_playback_observation
    observation = json.loads(CAPTURE.PACKETS.read_bounded(observation_path, 2_000_000))
    if not isinstance(observation, dict):
        raise ValueError("Expected an independent Windows wait observation.")
    target = observation.get("targetThreadId")
    attributed = {}
    # Validate the target against the full playback before handling smaller windows,
    # where the selected thread may be absent after a host switches threads.
    if "targetThreadId" in observation:
        playback = [*groups["beforeSeek"], *groups["afterSeek"]]
        qpc = CAPTURE.CALLBACK.callback_qpc_spans(trace, playback)
        if qpc is None:
            raise ValueError("Live seek wait evidence requires a complete callback QPC trace.")
        match_waits(qpc, playback, observation, sampled=True)
    for label, blocks in groups.items():
        qpc = CAPTURE.CALLBACK.callback_qpc_spans(trace, blocks)
        if qpc is None:
            raise ValueError("Live seek wait evidence requires a complete callback QPC trace.")
        longest_by_thread = {}
        for _, _, thread, start, end in qpc["windows"]:
            longest_by_thread[thread] = max(longest_by_thread.get(thread, 0), end - start)
        receipt = observation
        if target is not None and target not in longest_by_thread:
            receipt = {key: value for key, value in observation.items() if key != "targetThreadId"}
        result = match_waits(qpc, blocks, receipt, sampled=True)
        sample_lengths = [end - start for thread, start, end, _ in receipt["samples"]
                          if thread in longest_by_thread]
        result["timing"] = {
            "longestCallbackQpcTicks": max(longest_by_thread.values()),
            "shortestSameThreadQueryQpcTicks": min(sample_lengths, default=None),
            "sameThreadQueriesShortEnough": sum(
                end - start <= longest_by_thread[thread] for thread, start, end, _ in receipt["samples"]
                if thread in longest_by_thread
            ),
        }
        if target is not None:
            result["targetThreadId"] = target
        attributed[label] = result
    return attributed

def verify(trace_path, reference_path, rate, start, live_seek_log=None, *,
           require_activity=False, wait_observation=None):
    if wait_observation is not None and live_seek_log is None:
        raise ValueError("Live seek wait evidence requires a live-seek host log.")
    packet_io = CAPTURE.PACKETS
    trace = json.loads(packet_io.read_bounded(trace_path, 2_000_000))
    name = trace["callbackPcm"]["file"]
    if Path(name).name != name or "/" in name or "\\" in name or not name.endswith(".f32"):
        raise ValueError("Expected a sibling Float32 callback recording.")
    pcm = packet_io.read_bounded(trace_path.with_name(name), CAPTURE.MAX_CAPTURE_BYTES)
    reference = packet_io.read_bounded(reference_path, CAPTURE.MAX_CAPTURE_BYTES)
    if rate <= 0 or start < 0 or not reference or len(reference) % 8:
        raise ValueError("Expected a complete stereo Float32 reference and a nonnegative start frame.")
    end = start + len(reference) // 8
    first, restart = phases(trace, pcm, rate)
    first_end = first[-1][0] + first[-1][2]
    restart_end = restart[-1][0] + restart[-1][2]
    if not start < first_end < end <= restart_end:
        raise ValueError("Expected a stop inside the reference window followed by a complete replay.")
    gap = restart[0][1] - (first[-1][1] + first[-1][2])
    transport = None
    if live_seek_log is None:
        if gap == 0:
            raise ValueError("Adjacent playing callbacks need a live-seek host log.")
    else:
        transport = read_live_seek(live_seek_log, rate)
        if (gap != 0 or not start < transport["fromSeconds"] * rate < end
                or transport["endSeconds"] * rate < end):
            raise ValueError("The host seek log does not describe the contiguous playback capture.")
        transport["captureFrame"] = restart[0][1]
    if require_activity and "callbackResourceActivity" not in trace:
        raise ValueError("The trace lacks calibrated callback memory and I/O observations.")
    reset = trace["resetTrace"]
    reset_frames = reset["frames"]
    if reset["omitted"] or any(type(frame) is not int or not 0 <= frame <= len(pcm) // 8 for frame in reset_frames):
        raise ValueError("Expected a complete processor reset observation.")
    result = {}
    labels = ("interrupted", "restarted") if transport is None else ("beforeSeek", "afterSeek")
    for label, rows, comparison_end in zip(labels, (first, restart), (first_end, end), strict=True):
        if any(status != 1 or duration * rate > size * 1_000_000_000
               for _, _, size, duration, status in rows):
            raise ValueError(f"The processor returned an error or missed a block deadline: {label}.")
        origin = rows[0][1]
        silence = pcm[origin * 8:(origin + start) * 8]
        if any(sample != 0.0 for sample, in iter_unpack("<f", silence)):
            raise ValueError(f"Unexpected signal before the reference window: {label}.")
        captured = pcm[(origin + start) * 8:(origin + comparison_end) * 8]
        if captured != reference[:(comparison_end - start) * 8]:
            raise ValueError(f"Callback PCM differs from the reference: {label}.")
        result[label] = {
            "projectFrameWindow": [start, comparison_end],
            "callbackCount": len(rows),
            "pcmSha256": sha256(captured).hexdigest(),
            "resources": CAPTURE.CALLBACK.callback_resources(trace, rows),
        }
    scope = "restored-sidechain-transport-restart" if transport is None else "restored-sidechain-live-seek"
    report = {"scope": scope, "sampleRateHz": rate, "processorResetFrames": reset_frames, "phases": result}
    if transport is not None:
        report["liveSeek"] = transport
        boundary = [first[-1], restart[0]]
        report["seekBoundary"] = {
            "callbacks": [
                {"projectFrame": frame, "captureFrame": offset,
                 "frames": size, "processorNs": duration}
                for frame, offset, size, duration, _ in boundary
            ],
            "resources": CAPTURE.CALLBACK.callback_resources(trace, boundary),
        }
        qpc = CAPTURE.CALLBACK.callback_qpc_spans(trace, boundary)
        if qpc is not None:
            (_, _, first_thread, _, first_end_qpc), (_, _, second_thread, second_start_qpc, _) = qpc["windows"]
            report["seekBoundary"]["clock"] = {
                "clock": qpc["clock"], "frequencyHz": qpc["frequencyHz"],
                "processId": qpc["processId"], "threadIds": [first_thread, second_thread],
                "betweenCallbacksQpcTicks": second_start_qpc - first_end_qpc,
            }
        if wait_observation is not None:
            report["waitSamples"] = sampled_waits(
                trace, {"beforeSeek": first, "seekBoundary": boundary, "afterSeek": restart}, wait_observation
            )
    return report


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("reference", type=Path)
    parser.add_argument("--rate", type=int, required=True)
    parser.add_argument("--start", type=int, required=True, help="Project frame of the reference audio")
    parser.add_argument("--live-seek-log", type=Path, help="Host transport log for a live seek")
    parser.add_argument("--require-activity", action="store_true", help="Require calibrated memory and I/O observations")
    parser.add_argument("--wait-samples", type=Path, help="Independent Windows wait-chain samples")
    args = parser.parse_args()
    try:
        result = verify(args.trace, args.reference, args.rate, args.start, args.live_seek_log,
                        require_activity=args.require_activity, wait_observation=args.wait_samples)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify sidechain transport: {error}\n")


if __name__ == "__main__":
    main()
