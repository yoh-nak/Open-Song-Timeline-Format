# SPDX-License-Identifier: MIT
"""Replay a recorded prepared-instrument switch against authorized OSTFP audio."""

import argparse
from importlib import import_module
import json
from pathlib import Path
from struct import iter_unpack

from ostf_sdk import SdkError

handoff = import_module("check-mpe-frozen-handoff")

PREFIX = 3120
WINDOW_END = 6144
SWITCH = 9168
END = 12192


def read_bounded(path, limit):
    with path.open("rb") as source:
        data = source.read(limit + 1)
    if len(data) > limit:
        raise ValueError("An input exceeds the acceptance fixture size limit.")
    return data


def refuse(code, location, cause):
    return {"status": "refused", "diagnostics": [{"code": code, "location": location, "cause": cause}]}


def check(window, capture, worker, routes, *, late, unfiltered=False):
    fields = ("requestFrame", "readinessObservedFrame", "adoptedFrame", "callbacks",
              "minCallbackFrames", "maxCallbackFrames", "peakCallbackNs", "workerNs",
              "overBlockPeriod", "timelineDiscontinuities", "prefixFrames")
    if not isinstance(worker, dict) or any(type(worker.get(key)) is not int or worker[key] < 0 for key in fields):
        return refuse("worker-observation-invalid", "/worker", "Worker counters must be nonnegative integers.")
    if worker.get("prefixPrepared") is not True or worker["prefixFrames"] != PREFIX:
        return refuse("worker-prefix-mismatch", "/worker/prefixFrames", "The reported prefix is not the authorized prefix.")
    shortest, longest = worker["minCallbackFrames"], worker["maxCallbackFrames"]
    if (not worker["callbacks"] or not 0 < shortest <= longest or not worker["workerNs"]
            or not 0 < worker["peakCallbackNs"] * handoff.RATE < shortest * 1_000_000_000
            or worker["overBlockPeriod"] or worker["timelineDiscontinuities"]):
        return refuse("worker-callback-observation", "/worker", "Callback timing or continuity failed the fixture limits.")
    request, ready = worker["requestFrame"], worker["readinessObservedFrame"]
    timing_ok = SWITCH < request < ready < END if late else WINDOW_END < request < ready < SWITCH
    if not timing_ok or worker["adoptedFrame"] != (0 if late else SWITCH):
        return refuse("worker-switch-frame", "/worker/adoptedFrame", "Worker readiness and adoption do not match the boundary.")

    expected_routes = ((PREFIX, "live"), (WINDOW_END, "retained"),
                       (9000, "retained"), (SWITCH, "silence" if late else "prepared"))
    expected = [{"frame": frame, "route": route} for frame, route in expected_routes]
    if (not isinstance(routes, list) or
            any(not isinstance(row, dict) or type(row.get("frame")) is not int for row in routes) or
            routes != expected):
        return refuse("worker-route-mismatch", "/routes", "Route observations differ from the expected selection.")

    # Fixed capture coverage makes a truncated silent control distinguishable from a complete late pass.
    if len(capture) != END * 8:
        return refuse("worker-capture-length", "/capture", "Expected 12192 complete stereo Float32 frames.")
    comparison = handoff.compare_window_render(window, capture, PREFIX, repeat_count=3,
                                               max_absolute_error=2**-22, exact_passes=(2,))
    diagnostics = comparison["diagnostics"]
    if late:
        if ([item.get("passNumber") for item in diagnostics] != [3]
                or any(left or right for left, right in iter_unpack("<ff", capture[SWITCH * 8:]))):
            return refuse("worker-late-control-pcm", "/capture", "Expected only the third pass to differ and be silent.")
    elif unfiltered:
        if ([item.get("passNumber") for item in diagnostics] != [3] or
                diagnostics[0]["code"] != "mpe-window-pcm-error"):
            return refuse("worker-unfiltered-control-pcm", "/capture", "Expected the unfiltered third pass to differ.")
    elif diagnostics:
        return {"status": "refused", "diagnostics": diagnostics}
    return {"status": "verified", "lateControl": late, "routes": routes, "worker": worker, "comparison": comparison}


def check_host_admission(worker, decision, forwarded):
    if (not isinstance(decision, dict) or
            any(type(decision.get(key)) is not int or decision[key] < 0 for key in
                ("admissionFrame", "queuedGeneration", "activeGeneration", "blockStartFrame", "sampleOffset")) or
            decision.get("forwarded") is not forwarded or decision["admissionFrame"] != SWITCH or
            (decision["queuedGeneration"], decision["activeGeneration"]) != (1, 3) or
            decision["blockStartFrame"] + decision["sampleOffset"] != SWITCH or
            decision["sampleOffset"] >= worker["maxCallbackFrames"]):
        return refuse("worker-host-decision", "/host", "Expected the host decision and offset at the switch frame.")
    if (worker.get("externalRelease") is not True or worker.get("admissionCode") != "delegated" or
            any(type(worker.get(key)) is not int or worker[key] != value for key, value in
                (("receivedReleaseCount", int(forwarded)), ("receivedReleaseFrame", SWITCH if forwarded else 0)))):
        return refuse("worker-host-midi-delivery", "/worker", "The received MIDI does not match the host decision.")
    return None


def check_admission_pair(window, filtered, unfiltered, *, host_decisions=None):
    filtered_result = check(window, *filtered, late=False)
    if filtered_result["status"] != "verified":
        return filtered_result
    control = check(window, *unfiltered, late=False, unfiltered=True)
    if control["status"] != "verified":
        return control
    if host_decisions is not None:
        for result, decision, forwarded in zip((filtered_result, control), host_decisions, (False, True), strict=True):
            finding = check_host_admission(result["worker"], decision, forwarded)
            if finding:
                return finding
    else:
        for result, code in ((filtered_result, "stale-transport-event"), (control, "accepted")):
            worker = result["worker"]
            if (worker.get("admissionCode") != code or
                    any(type(worker.get(key)) is not int or worker[key] != value for key, value in
                        (("admissionFrame", SWITCH), ("queuedGeneration", 1), ("activeGeneration", 3)))):
                return refuse("worker-admission-observation", "/worker",
                              "Expected the captured prior-generation Note Off at the switch.")
    first = [None, None]
    for frame, (actual, control_pcm) in enumerate(zip(iter_unpack("<ff", filtered[0]),
                                                       iter_unpack("<ff", unfiltered[0]), strict=True)):
        for channel in range(2):
            if first[channel] is None and actual[channel] != control_pcm[channel]:
                first[channel] = frame
    if first != [SWITCH, SWITCH]:
        return refuse("worker-admission-wave-boundary", "/capture",
                      "Both channels must first differ at the captured Note Off admission frame.")
    result = {"status": "verified", "firstDifferenceFrameByChannel": first,
              "filtered": filtered_result, "unfiltered": control}
    if host_decisions is not None:
        result["hostDecisions"] = host_decisions
    return result


def read_run(worker, routes, capture):
    observed_worker = read_bounded(worker, 4096)
    observed_routes = read_bounded(routes, 4096)
    pcm = read_bounded(capture, END * 8)
    return (pcm, json.loads(observed_worker), json.loads(observed_routes)), {
        "workerSha256": handoff.digest(observed_worker), "routesSha256": handoff.digest(observed_routes),
        "captureSha256": handoff.digest(pcm),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("linear", "frozen", "worker", "routes", "capture"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--frozen-sha256", required=True)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--late-control", action="store_true")
    mode.add_argument("--unfiltered-control", nargs=3, type=Path, metavar=("WORKER", "ROUTES", "CAPTURE"))
    parser.add_argument("--host-decisions", nargs=2, type=Path, metavar=("FILTERED", "UNFILTERED"))
    args = parser.parse_args()
    if args.host_decisions and not args.unfiltered_control:
        parser.error("--host-decisions requires --unfiltered-control")
    try:
        window, authorization = handoff.receive_window(
            read_bounded(args.linear, handoff.LIMIT), read_bounded(args.frozen, handoff.LIMIT),
            args.frozen_sha256, PREFIX, WINDOW_END,
        )
        run, hashes = read_run(args.worker, args.routes, args.capture)
        if args.unfiltered_control:
            control, control_hashes = read_run(*args.unfiltered_control)
            decision_bytes = [read_bounded(path, 4096) for path in args.host_decisions or ()]
            decisions = [json.loads(data) for data in decision_bytes] if decision_bytes else None
            result = check_admission_pair(window, run, control, host_decisions=decisions)
            result["unfilteredInputHashes"] = control_hashes
            if decision_bytes:
                result["hostDecisionSha256"] = [handoff.digest(data) for data in decision_bytes]
        else:
            result = check(window, *run, late=args.late_control)
        result.update(authorization=authorization, **hashes)
    except (OSError, ValueError, SdkError) as error:
        result = {"status": "refused", "diagnostics": [{"code": "worker-replay-input",
                  "cause": str(error), "location": "/"}]}
    print(json.dumps(result, indent=2))
    return 0 if result["status"] == "verified" else 2


if __name__ == "__main__":
    raise SystemExit(main())
