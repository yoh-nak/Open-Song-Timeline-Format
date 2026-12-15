# SPDX-License-Identifier: MIT
"""Verify selected-source and resource observations from the CLAP handoff fixture."""

from argparse import ArgumentParser
from bisect import bisect_right
from fractions import Fraction
from hashlib import sha256
import json
from math import isfinite
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().with_name("tools-editing")))
from check_sidechain_daw_wave import MAX_PLAYBACK_BYTES, TOLERANCE, read_wave


def attribute_waits(clock, observation):
    """Correlate independently decoded scheduler waits with this process's QPC spans."""
    if (observation["format"] != "OSTF-SchedulerWaits-1" or observation["clock"] != clock["clock"]
            or observation["frequencyHz"] != clock["frequencyHz"]
            or observation["processId"] != clock["processId"]
            or type(observation["lostEvents"]) is not int or observation["lostEvents"] != 0):
        raise ValueError("The scheduler observation has loss or belongs to a different process or clock.")
    spans = [clock["readControl"], clock["waitControl"], *clock["blocks"]]
    first, last = observation["capturedQpc"]
    if type(first) is not int or type(last) is not int or not 0 <= first < last < 2**63:
        raise ValueError("Invalid scheduler capture extent.")
    by_thread = {}
    for thread, start, end in spans:
        if (type(thread) is not int or type(start) is not int or type(end) is not int
                or thread <= 0 or not first <= start <= end <= last):
            raise ValueError("A QPC span is outside the scheduler capture.")
        by_thread.setdefault(thread, [])
    declared_threads = observation["coveredThreads"]
    if (any(type(thread) is not int or thread <= 0 for thread in declared_threads)
            or len(set(declared_threads)) != len(declared_threads)
            or not by_thread.keys() <= set(declared_threads)):
        raise ValueError("The scheduler observation does not cover the callback and control threads.")
    for thread, start, end in observation["waits"]:
        if (type(thread) is not int or type(start) is not int or type(end) is not int
                or thread not in declared_threads or not first <= start < end <= last):
            raise ValueError("A scheduler wait is outside the declared thread or capture scope.")
        waits = by_thread.setdefault(thread, [])
        if waits and waits[-1][1] > start:
            raise ValueError("Scheduler waits on a thread must be ordered and disjoint.")
        waits.append((start, end))
    ends = {thread: [end for _, end in waits] for thread, waits in by_thread.items()}

    def wait_ticks(span):
        thread, start, end = span
        ticks = 0
        waits = by_thread[thread]
        for i in range(bisect_right(ends[thread], start), len(waits)):
            begin, finish = waits[i]
            if begin >= end:
                break
            ticks += min(finish, end) - max(begin, start)
        return ticks

    positive = wait_ticks(clock["waitControl"])
    if positive <= 0:
        raise ValueError("The scheduler observation missed the known blocking wait.")
    callbacks = [wait_ticks(span) for span in clock["blocks"]]
    return {"status": "wait-observed" if any(callbacks) else "none-observed",
            "scope": "scheduler-wait-state-on-callback-threads", "frequencyHz": clock["frequencyHz"],
            "waitControlQpcTicks": positive, "readControlQpcTicks": wait_ticks(clock["readControl"]),
            "callbacksWithWait": sum(ticks > 0 for ticks in callbacks),
            "totalWaitQpcTicks": sum(callbacks), "maximumCallbackWaitQpcTicks": max(callbacks, default=0)}


def track_callback_pcm(directory, start, frames, rate):
    candidates = [(path, json.loads(path.read_bytes())) for path in (directory / "trace").glob("mix-*.json")]
    playing = [(path, row) for path, row in candidates if row.get("playingTimeline", {}).get("blocks")]
    if len(playing) != 1:
        raise ValueError("Expected exactly one playing post-selector recording.")
    path, trace = playing[0]
    timing = trace["callbackTiming"]
    timeline = trace["playingTimeline"]
    pcm = trace["callbackPcm"]
    if (trace["sampleRate"] != rate or timing["omitted"] or timeline["omitted"]
            or not pcm["written"] or pcm["channels"] != 2 or pcm["encoding"] != "float32-interleaved"
            or pcm["byteOrder"] != "little" or pcm["activationFrames"] != pcm["frames"]
            or pcm["file"] != path.with_suffix(".f32").name):
        raise ValueError("The post-selector PCM recording is incomplete.")
    with path.with_suffix(".f32").open("rb") as stream:
        raw = stream.read(MAX_PLAYBACK_BYTES + 1)
    if len(raw) != pcm["frames"] * 8 or len(raw) > MAX_PLAYBACK_BYTES:
        raise ValueError("The post-selector PCM differs from its declared extent.")
    blocks = {}
    end_offset = 0
    for count, _, completed in timing["blocks"]:
        if count <= 0 or completed != 1:
            raise ValueError("The post-selector callback did not complete.")
        blocks[end_offset] = count
        end_offset += count
    if end_offset != pcm["frames"]:
        raise ValueError("The post-selector callback sizes do not cover the recording.")
    pieces = []
    end = start + frames
    coverage = start
    for offset, seconds in timeline["blocks"]:
        frame = round(Fraction(seconds * rate, 1 << 31))
        first = max(frame, start)
        last = min(frame + blocks[offset], end)
        if first >= last:
            continue
        if first != coverage:
            raise ValueError("The post-selector clock does not cover the window exactly once.")
        pieces.append(raw[(offset + first - frame) * 8:(offset + last - frame) * 8])
        coverage = last
    if coverage != end:
        raise ValueError("The post-selector recording did not cover the requested window.")
    return b"".join(pieces)


def check_cancellation(directory, phase, boundary, decisions):
    receipt = json.loads((directory / "cancellation.json").read_bytes())
    arm_frame = receipt["armAt"]["position"]
    queued = [item for item in decisions if item[2] == 1]
    switched = [item for item in decisions if item[2] == 8]
    cancelled = [item for item in decisions if item[2] == 9]
    if len(queued) != 1 or receipt["armAt"]["playing"] is not True or receipt["arm"]["value"] != boundary:
        raise ValueError(f"{phase}: the host did not queue exactly one matching request.")
    queued_at, generation, _ = queued[0]
    if not 0 <= arm_frame <= queued_at < boundary:
        raise ValueError(f"{phase}: the queue decision is outside the arm window.")
    if phase == "armed":
        if (receipt["clearAt"] is not None or receipt["clear"] is not None or cancelled
                or len(switched) != 1 or switched[0][1] != generation):
            raise ValueError("The armed control did not retain the request through the switch.")
        return {"queuedAt": queued_at, "generation": generation}
    if (len(cancelled) != 1 or switched or receipt["clearAt"]["playing"] is not True
            or receipt["clear"]["value"] != 0):
        raise ValueError("The withdrawn request did not produce exactly one cancellation.")
    cancelled_at, cancelled_generation, _ = cancelled[0]
    if cancelled_generation != generation or not queued_at < receipt["clearAt"]["position"] <= cancelled_at < boundary:
        raise ValueError("The withdrawal did not cancel the queued request before its boundary in the same generation.")
    return {"queuedAt": queued_at, "cancelledAt": cancelled_at, "generation": generation}


def replay(staged, capture, start, boundary, *, post_selector_trace=False, require_backward_seek=False,
           require_cancellation=False):
    receipt = json.loads((staged / "receipt.json").read_bytes())
    rate, reference, identity, _ = read_wave(staged / "retained.wav", 2)
    frames = len(reference) // 2
    if (receipt["playback"]["media"] != "retained.wav" or identity != receipt["files"]["retained.wav"]
            or frames != receipt["playback"]["clock"]["frames"] or rate != receipt["playback"]["clock"]["sampleRateHz"]
            or not start <= boundary < start + frames):
        raise ValueError("Unexpected retained reference or project frame window.")
    results = {}
    for phase in ("armed", "unarmed"):
        directory = capture / phase
        traces = [json.loads(path.read_bytes()) for path in (directory / "trace").glob("sidechain-handoff-*.json")]
        trace, = [trace for trace in traces if any(row[6] == 1 for row in trace["handoff"]["blocks"])]
        handoff = trace["handoff"]
        timing = trace["callbackTiming"]
        activity = trace["callbackResourceActivity"]
        spans = trace["callbackQpcSpans"]
        if (trace["sampleRate"] != rate or handoff["omitted"] or timing["omitted"]
                or not activity["complete"] or not spans["complete"] or spans["frequencyHz"] <= 0
                or not all(count > 0 for count in activity["control"][:3])
                or spans["processId"] != int((directory / "pid").read_text(encoding="ascii"))):
            raise ValueError(f"{phase}: incomplete real-host observation or positive control.")
        period = 1_000_000_000 / spans["frequencyHz"]
        coverage = start
        partitions = set()
        previous_end = previous_generation = None
        backward_seeks = []
        decisions = []
        maximum = deadline_exceeded = 0
        counters = [0] * 5
        blocks = zip(handoff["blocks"], timing["blocks"], activity["blocks"], spans["blocks"], strict=True)
        for (frame, generation, count, retained, admission, flags, clock), (measured, _, completed), resource, span in blocks:
            if measured != count or count <= 0 or completed != 1 or len(resource) != 5 or not 0 <= retained <= count:
                raise ValueError(f"{phase}: invalid or misaligned callback observation.")
            if span[0] <= 0 or span[1] > span[2] or any(type(value) is not int or value < 0 for value in resource):
                raise ValueError(f"{phase}: invalid timing or resource observation.")
            elapsed = (span[2] - span[1]) * period
            maximum = max(maximum, elapsed)
            deadline_exceeded += elapsed > 1_000_000_000 * count / rate
            counters = [a + b for a, b in zip(counters, resource, strict=True)]
            if not clock:
                if retained != count:
                    raise ValueError(f"{phase}: a callback without project seconds selected the live input.")
                continue
            if clock != 1 or not flags or not generation:
                raise ValueError(f"{phase}: invalid project clock.")
            if require_cancellation and admission:
                decisions.append((frame, generation, admission))
            if previous_end is not None and frame < previous_end:
                backward_seeks.append((previous_end, frame, previous_generation, generation))
            previous_end = frame + count
            previous_generation = generation
            first, last = max(frame, start), min(frame + count, start + frames)
            if first >= last:
                continue
            if first != coverage:
                raise ValueError(f"{phase}: the callbacks do not cover the window exactly once.")
            split = min(last, max(first, frame + retained))
            expected = last if phase == "unarmed" else min(last, max(first, boundary))
            if split != expected:
                raise ValueError(f"{phase}: the selected input differs at the reviewed boundary.")
            coverage = last
            partitions.add(count)
        if coverage != start + frames:
            raise ValueError(f"{phase}: missing project-frame coverage.")
        if post_selector_trace:
            raw = track_callback_pcm(directory, start, frames, rate)
        else:
            if float((directory / "samples").read_text(encoding="ascii")) != frames:
                raise ValueError(f"{phase}: the host master did not report the complete window.")
            raw = (directory / "master.f32le").read_bytes()
        observed = tuple(value for value, in struct.iter_unpack("<f", raw))
        if len(observed) != len(reference) or not all(map(isfinite, observed)):
            raise ValueError(f"{phase}: incomplete or non-finite captured PCM.")
        error = max(abs(a - b) for a, b in zip(observed, reference, strict=True))
        if error > TOLERANCE:
            raise ValueError(f"{phase}: captured PCM differs from the retained reference.")
        results[phase] = {"callbacks": len(timing["blocks"]), "windowBlockFrames": sorted(partitions),
                          "audioSha256": sha256(raw).hexdigest(), "maxAbsoluteError": error,
                          "maximumQpcNanoseconds": round(maximum),
                          "callbacksLongerThanNominalBlock": deadline_exceeded,
                          "debugCrtAllocations": counters[0], "debugCrtFrees": counters[1],
                          "hostProcessIoOperations": dict(zip(("read", "write", "other"), counters[2:], strict=True)),
                          "nativeFrames": start + frames - boundary if phase == "armed" else 0}
        scheduler = directory / "scheduler-waits.json"
        results[phase]["schedulerWait"] = (
            attribute_waits(spans, json.loads(scheduler.read_bytes())) if scheduler.exists()
            else {"status": "not-measured"}
        )
        if require_backward_seek:
            seek = json.loads((directory / "seek.json").read_bytes())
            if len(backward_seeks) != 1:
                raise ValueError(f"{phase}: expected one playing backward seek in the callback clock.")
            previous, destination, old, new = backward_seeks[0]
            if (old >= new or destination != seek["command"]["at"]
                    or not destination <= seek["after"]["position"] < seek["before"]["position"] <= previous
                    or not seek["before"]["playing"] or not seek["after"]["playing"]
                    or seek["initialRequest"]["value"] != boundary):
                raise ValueError(f"{phase}: the observed seek or transport generation differs.")
            if phase == "armed":
                if seek["renewed"]["value"] != boundary or not seek["renewedAt"]["playing"] or not (
                    destination <= seek["renewedAt"]["position"] < boundary
                ):
                    raise ValueError("The new readiness was not issued in the post-seek transport window.")
            elif seek["renewed"] is not None or seek["renewedAt"] is not None:
                raise ValueError("The old-request control must have no new readiness request.")
            results[phase]["seek"] = {"fromCallbackEnd": previous, "destinationFrame": destination,
                                      "oldGeneration": old, "newGeneration": new}
        if require_cancellation:
            if backward_seeks:
                raise ValueError(f"{phase}: a seek interfered with the cancellation test.")
            results[phase]["cancellation"] = check_cancellation(directory, phase, boundary, decisions)
    return {"scope": "native-clap-sidechain-handoff-callback",
            "audioObservation": "post-selector-track" if post_selector_trace else "master-capture",
            "sampleRateHz": rate, "frames": frames,
            "startFrame": start, "boundaryFrame": boundary, "cases": results}


def compare_hosts(staged, master, track, start, boundary):
    name = "portable_dsp_sidechain_handoff_clap.clap"
    # The pair uses the same reference binary, not just two modules with a matching display name.
    modules = [(capture / "clap" / name).read_bytes() for capture in (master, track)]
    if not modules[0] or modules[0] != modules[1]:
        raise ValueError("The two receivers must use the same CLAP module bytes.")
    recording = replay(staged, master, start, boundary)
    post_selector = replay(staged, track, start, boundary, post_selector_trace=True)
    return {"scope": "same-native-clap-handoff-in-two-daws", "moduleSha256": sha256(modules[0]).hexdigest(),
            "captures": [recording, post_selector], "audioByteIdentical": {
                phase: recording["cases"][phase]["audioSha256"] == post_selector["cases"][phase]["audioSha256"]
                for phase in ("armed", "unarmed")}}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("staged", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--start-frame", required=True, type=int)
    parser.add_argument("--boundary-frame", required=True, type=int)
    parser.add_argument("--post-selector-trace", action="store_true",
                        help="Read the time-aligned track tap instead of a separate master capture")
    parser.add_argument("--peer-track-capture", type=Path,
                        help="Compare a second receiver's track tap with the primary receiver's master capture")
    control = parser.add_mutually_exclusive_group()
    control.add_argument("--require-backward-seek", action="store_true",
                         help="Check one native transport discontinuity and the post-seek readiness decision")
    control.add_argument("--require-cancellation", action="store_true",
                         help="Check withdrawal of a pending request during the same playback generation")
    args = parser.parse_args()
    if args.peer_track_capture and (args.post_selector_trace or args.require_backward_seek or args.require_cancellation):
        parser.error("The peer comparison uses a forward-playing master capture as its primary receiver.")
    try:
        if args.peer_track_capture:
            result = compare_hosts(args.staged, args.capture, args.peer_track_capture, args.start_frame,
                                   args.boundary_frame)
        else:
            result = replay(args.staged, args.capture, args.start_frame, args.boundary_frame,
                            post_selector_trace=args.post_selector_trace,
                            require_backward_seek=args.require_backward_seek,
                            require_cancellation=args.require_cancellation)
        print(json.dumps(result, indent=2))
    except (ValueError, TypeError, OSError, KeyError, struct.error) as error:
        parser.exit(1, f"Could not replay CLAP sidechain handoff: {error}\n")


if __name__ == "__main__":
    main()
