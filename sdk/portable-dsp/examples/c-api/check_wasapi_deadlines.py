# SPDX-License-Identifier: MIT
"""Recompute separate processing and render-submission budgets from WASAPI QPC windows."""

from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path

from check_wasapi_marker import verify_marker
from check_wasapi_observation import REPORT_LIMIT, assess_render_windows, verify


def ceiling_us(ticks, frequency):
    return (ticks * 1_000_000 + frequency - 1) // frequency


def budgets(observation):
    trace = observation["traceWindows"]
    blocks = observation["renderBlocks"]
    submission = assess_render_windows(trace, observation, blocks)
    frequency = trace["frequencyHz"]
    rate = observation["sampleRateHz"]
    capacity = observation["endpointBufferFrames"]
    dsp_over = []
    queue_over = []
    empty = []
    maximum_dsp_ticks = 0
    minimum_queue_margin = None
    for index, ((_, padding_start, released, queued), (begin, end)) in enumerate(
        zip(trace["render"], trace["dsp"], strict=True), 1
    ):
        dsp_ticks = end - begin
        maximum_dsp_ticks = max(maximum_dsp_ticks, dsp_ticks)
        if dsp_ticks * rate > (capacity - queued) * frequency:
            dsp_over.append(index)
        if queued == 0:
            empty.append(index)
            continue
        margin = queued * frequency - (released - padding_start) * rate
        minimum_queue_margin = margin if minimum_queue_margin is None else min(minimum_queue_margin, margin)
        if margin < 0:
            queue_over.append(index)
    if len(dsp_over) != observation["processingOverBlockDuration"]:
        raise ValueError("The reported DSP over-budget count differs from the QPC windows")
    return {
        "scope": "wasapi-shared-render-budget-estimate",
        "clock": trace["clock"], "clockFrequencyHz": frequency, "clientSampleRateHz": rate,
        "endpointMixRateHz": observation.get("endpointMixRateHz"),
        "renderBlocks": blocks, "silentSubmission": observation["silentSubmission"],
        "dsp": {"overBudgetBlocks": dsp_over, "maxDurationUsCeiling": ceiling_us(maximum_dsp_ticks, frequency)},
        "submission": {**submission, "emptyQueueBlocks": empty, "estimatedQueueBudgetExceededBlocks": queue_over,
                       "minimumPositivePaddingMarginUsFloor": None if minimum_queue_margin is None else
                           minimum_queue_margin * 1_000_000 // (rate * frequency)},
        "submissionWarningsWithoutDspOverrun": sorted((set(queue_over) | set(empty)) - set(dsp_over)),
        "deviceUnderrun": "unverified",
    }


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("probe", "library", "observation"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--reference-library", type=Path, help="C ABI reference for a CLAP sidechain observation")
    parser.add_argument("--marker-pcm", type=Path, help="Process-loopback Float32 capture for a marker report")
    args = parser.parse_args()
    if args.marker_pcm is not None and args.reference_library is not None:
        parser.error("--marker-pcm and --reference-library use different observation formats")
    try:
        with args.observation.open("rb") as stream:
            raw = stream.read(REPORT_LIMIT + 1)
        if len(raw) > REPORT_LIMIT:
            raise ValueError("The observation exceeds its byte limit")
        report = json.loads(raw)
        if args.marker_pcm is None:
            verify(args.probe, args.library, report, reference_library=args.reference_library)
            if report["requestedTraceWindows"] is not True or report["assessment"]["endpoint"] != "observed":
                raise ValueError("Expected an observed endpoint with QPC trace windows")
        else:
            verify_marker(report, args.probe, args.library, args.marker_pcm)
        result = budgets(report["observation"])
        result["observationSha256"] = sha256(raw).hexdigest()
        result["deviceClock"] = report["assessment"].get("deviceClock", {"status": "not-requested"})
        if args.marker_pcm is not None:
            assessment = report["assessment"]
            result["processLoopback"] = {
                "captureSha256": report["captureIdentity"]["sha256"],
                "marker": assessment["processMixMarker"],
                "physicalDeviceOutput": assessment["physicalDeviceOutput"],
            }
            if "clockCorrelation" in assessment:
                result["processLoopback"]["clockCorrelation"] = assessment["clockCorrelation"]
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not replay WASAPI budgets: {error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
