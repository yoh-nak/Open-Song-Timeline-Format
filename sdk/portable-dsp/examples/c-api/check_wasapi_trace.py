# SPDX-License-Identifier: MIT
"""Match normalized Windows QPC trace spans to a bound WASAPI observation."""

import argparse
from bisect import bisect_right
import json
from pathlib import Path

from check_wasapi_observation import REPORT_LIMIT, load_json, verify


FORMAT = "OSTF-Windows-QPC-Spans-1"
KINDS = ("wait", "file-io")


def bounds(record):
    start, end = record.get("startQpc"), record.get("endQpc")
    if type(start) is not int or type(end) is not int or not 0 <= start < end < 2**63:
        raise ValueError("Invalid QPC span.")
    return start, end


def match(windows, trace):
    if (not isinstance(trace, dict) or trace.get("format") != FORMAT
            or trace.get("clock") != windows["clock"]
            or type(trace.get("frequencyHz")) is not int
            or trace["frequencyHz"] != windows["frequencyHz"]
            or type(trace.get("lostEvents")) is not int or trace["lostEvents"] != 0):
        raise ValueError("The trace must use the observation's QPC clock and report zero lost events.")
    if "ioControl" not in windows:
        raise ValueError("Collect the WASAPI observation with both --observe-io and --trace-windows.")
    controls = {"wait": windows["waitControl"], "file-io": windows["ioControl"]}
    capture_start, capture_end = bounds(trace)
    dsp = windows["dsp"]
    if capture_start > controls["file-io"][0] or capture_end < dsp[-1][1]:
        raise ValueError("The trace does not cover the controls and all DSP windows.")
    events = trace.get("events")
    if not isinstance(events, list) or len(events) > 10000:
        raise ValueError("Expected at most 10000 normalized events.")

    target = (windows["processId"], windows["threadId"])
    measurable = [(start, end) for start, end in dsp if start < end]
    if not measurable:
        raise ValueError("No DSP windows were measurable at the recorded QPC resolution.")
    dsp_ends = [end for _, end in measurable]
    control_seen = dict.fromkeys(KINDS, False)
    matches = dict.fromkeys(KINDS, 0)
    for event in events:
        if not isinstance(event, dict) or event.get("kind") not in KINDS:
            raise ValueError("Unsupported normalized event.")
        kind = event["kind"]
        identity = (event.get("processId"), event.get("threadId"))
        start, end = bounds(event)
        if (any(type(value) is not int or value <= 0 for value in identity)
                or not capture_start <= start < end <= capture_end):
            raise ValueError("The event identity or capture range is invalid.")
        if identity != target:
            continue
        control_start, control_end = controls[kind]
        if max(control_start, start) < min(control_end, end):
            control_seen[kind] = True
        index = bisect_right(dsp_ends, start)
        if index < len(measurable) and measurable[index][0] < end:
            matches[kind] += 1

    if not all(control_seen.values()):
        missing = ", ".join(kind for kind in KINDS if not control_seen[kind])
        raise ValueError(f"Missing positive controls: {missing}.")
    return {"matchedDspEvents": matches, "dspWindows": len(dsp),
            "unresolvedDspWindows": len(dsp) - len(measurable), "realTime": "requires-check"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("library", type=Path)
    parser.add_argument("observation", type=Path)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--reference-library", type=Path, help="C ABI library used for the CLAP sidechain reference")
    args = parser.parse_args()
    try:
        observation = load_json(args.observation, REPORT_LIMIT)
        verify(args.probe, args.library, observation, reference_library=args.reference_library)
        if observation.get("requestedTraceWindows") is not True or observation["assessment"]["endpoint"] != "observed":
            raise ValueError("The WASAPI observation does not contain verified QPC windows.")
        print(json.dumps(match(observation["observation"]["traceWindows"], load_json(args.trace, 4 * 1024 * 1024))))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
