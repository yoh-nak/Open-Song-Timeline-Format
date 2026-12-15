# SPDX-License-Identifier: MIT
"""Compare a bounded Score audition against CLAP note events on the host transport."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import isclose, isfinite
from pathlib import Path

from ostf_sdk import SdkError

reference = import_module("replay-vst3-score-tuning")
from check_stacked_note_daw import clap_timeline_frame, read_bounded

EVENT_TYPES = {"note-on": 0, "note-off": 1, "tuning": 4}


class DeliveryMismatch(ValueError):
    def __init__(self, code, message, event=None):
        super().__init__(message)
        self.diagnostic = {"code": code, "cause": message}
        if event is not None:
            self.diagnostic.update(sourceNoteId=event["sourceNoteId"], frame=event["frame"])
            if "visitId" in event:
                self.diagnostic.update(visitId=event["visitId"], performanceTick=event["performanceTick"])


def verify_capture(plan, trace_bytes, pcm, activation_origin):
    trace = json.loads(trace_bytes)
    rate = plan["sampleRateHz"]
    if (trace["sampleRate"] != rate or type(trace["omitted"]) is not int or trace["omitted"] != 0
            or not isinstance(trace["events"], list)):
        raise DeliveryMismatch("clap-trace-incomplete", "Expected a complete trace at the Score audition sample rate.")
    frames = reference.planner.capture_frames(plan["events"]) if "planId" in plan else reference.FRAMES
    window = range(activation_origin, activation_origin + frames)
    rows = [row for row in trace["events"] if row["frame"] in window]
    if any(type(row["frame"]) is not int for row in rows):
        raise DeliveryMismatch("clap-frame-invalid", "Expected integral activation frame positions.")
    if len(rows) != len(plan["events"]):
        raise DeliveryMismatch("clap-event-count", "The transport window did not deliver the planned number of events.")
    addresses = {}
    assigned_ids = set()
    for expected, actual in zip(plan["events"], rows, strict=True):
        frame = clap_timeline_frame(actual, rate)
        kind = expected["kind"]
        if frame != expected["frame"] or actual["frame"] - activation_origin != frame:
            raise DeliveryMismatch("clap-event-position", "Host transport and callback positions must agree with the Score.",
                                   expected)
        if actual["type"] != EVENT_TYPES[kind]:
            raise DeliveryMismatch("clap-event-kind", "A different event arrived at the Score position.", expected)
        address = tuple(actual[key] for key in ("port", "channel", "key", "noteId"))
        port, channel, key, note_id = address
        if any(type(part) is not int for part in address) or not 0 <= note_id <= 2**31 - 1:
            raise DeliveryMismatch("clap-note-address", "Expected an explicit native note ID.",
                                   expected)
        source_id = expected["noteId"]
        if kind == "note-on":
            if port != 0 or not 0 <= channel < 16 or key != expected["pitch"]:
                raise DeliveryMismatch("clap-note-address", "Expected a fully addressed Note On on input port zero.",
                                       expected)
            if note_id in assigned_ids or source_id in addresses:
                raise DeliveryMismatch("clap-note-identity-reused", "Each fixture note needs a distinct native ID.",
                                       expected)
            addresses[source_id] = address
            assigned_ids.add(note_id)
        else:
            target = addresses.get(source_id)
            if (target is None or note_id != target[3]
                    or any(part not in (-1, bound) for part, bound in zip(address[:3], target[:3], strict=True))):
                raise DeliveryMismatch("clap-note-target", "The event did not target the note bound at Note On.", expected)
        value = actual["value"]
        if type(value) not in (int, float) or not isfinite(value):
            raise DeliveryMismatch("clap-event-value", "Expected a finite numeric event value.", expected)
        if kind == "tuning":
            semitones = 240 * (expected["value"] - .5)
            if actual["expression"] != 2 or not isclose(value, semitones, rel_tol=0, abs_tol=1e-7):
                raise DeliveryMismatch("clap-tuning-value", "CLAP Tuning must match the Score in semitones.", expected)
        elif not 0 <= value <= 1 or (kind == "note-on" and not isclose(value, expected["value"], abs_tol=1e-7)):
            raise DeliveryMismatch("clap-velocity", "Expected normalized note velocity.", expected)
    note_ons = [event for event in plan["events"] if event["kind"] == "note-on"]
    result = {"traceSha256": sha256(trace_bytes).hexdigest(), "pcmSha256": sha256(pcm).hexdigest(),
              "activationOriginFrame": activation_origin,
              "maxAbsoluteError": reference.score_pcm_error(plan["events"], pcm, frames)}
    if "planId" in plan:
        result["occurrences"] = [{"visitId": e["visitId"], "sourceNoteId": e["sourceNoteId"],
                                  "address": addresses[e["noteId"]]} for e in note_ons]
    else:
        result["nativeAddresses"] = {e["sourceNoteId"]: addresses[e["noteId"]] for e in note_ons}
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path)
    parser.add_argument("trace", type=Path)
    parser.add_argument("pcm", type=Path)
    parser.add_argument("--track", default="lead")
    parser.add_argument("--clip", default="stacked")
    parser.add_argument("--bend-range", required=True, type=float)
    parser.add_argument("--performance-plan")
    parser.add_argument("--trace-origin", type=int, default=0, help="Activation frame at transport frame zero")
    parser.add_argument("--reopen", nargs=2, type=Path, metavar=("TRACE", "PCM"))
    parser.add_argument("--reopen-origin", type=int, default=0)
    args = parser.parse_args()
    if min(args.trace_origin, args.reopen_origin) < 0:
        parser.error("Activation frame origins must be nonnegative.")
    try:
        score = read_bounded(args.score, reference.planner.INPUT_LIMIT)
        if args.performance_plan:
            _, plan = reference.planner.prepare_visits(score, args.track, args.clip, args.bend_range,
                                                      args.performance_plan)
            pcm_limit = reference.planner.capture_frames(plan["events"]) * 8
        else:
            _, plan = reference.planner.prepare(score, args.track, args.clip, args.bend_range)
            pcm_limit = reference.FRAMES * 8
        pcm = read_bounded(args.pcm, pcm_limit)
        capture = verify_capture(plan, read_bounded(args.trace, 1_000_000), pcm, args.trace_origin)
        result = {"status": "verified", "scope": "clap-input-and-reference-instrument-pcm",
                  "scoreSha256": plan["scoreSha256"], "capture": capture}
        if args.reopen:
            reopen_trace, reopen_pcm = args.reopen
            repeated_pcm = read_bounded(reopen_pcm, pcm_limit)
            result["reopen"] = verify_capture(plan, read_bounded(reopen_trace, 1_000_000),
                                              repeated_pcm, args.reopen_origin)
            if repeated_pcm != pcm:
                raise DeliveryMismatch("clap-reopen-pcm-changed", "PCM changed between the two captures.")
    except DeliveryMismatch as error:
        print(json.dumps({"status": "refused", "diagnostic": error.diagnostic}))
        return 1
    except (KeyError, OSError, TypeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not verify CLAP transport Tuning: {error}\n")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
