# SPDX-License-Identifier: MIT
"""Replay a device-backed Transit source switch on callback and WASAPI clocks."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path
from struct import pack
from wave import Error as WaveError

from ostf_sdk import SDK_VERSION, SdkError

active = import_module("check-frozen-transit-active-switch")
gain = import_module("check-saved-gain-device")
packets = import_module("check-wasapi-packet-clock")

WINDOW_FRAMES = active.END - active.START
ANCHOR_HALF_WIDTH = 960
MAX_ENDPOINT_ERROR = 2e-8
RECEIPT_LIMIT = 1_048_576
PCM_LIMIT = 48000 * 10 * packets.STRIDE


def active_reference(blocks):
    stripe = bytearray()
    cursor = active.START
    for frame, samples in blocks:
        count = len(samples) // 2
        left, right = max(frame, active.START), min(frame + count, active.END)
        if left >= right:
            continue
        if left != cursor:
            raise ValueError("The active callback window is not contiguous.")
        stripe.extend(pack(f"<{2 * (right - left)}f", *samples[(left - frame) * 2:(right - frame) * 2]))
        cursor = right
    if cursor != active.END:
        raise ValueError("The active callback window is incomplete.")
    return bytes(stripe)


def process_comparison(trace, pcm, master, entry):
    edge = entry - active.START
    left, right = edge - ANCHOR_HALF_WIDTH, edge + ANCHOR_HALF_WIDTH
    if not 0 <= left < right <= WINDOW_FRAMES:
        raise ValueError("The active window does not bracket the switch anchor.")
    signature = master[left * packets.STRIDE:right * packets.STRIDE]
    found = pcm.find(signature)
    if found < 0 or found % packets.STRIDE or pcm.find(signature, found + 1) >= 0:
        raise ValueError("Expected a unique stereo PCM anchor across the source switch.")
    anchor = found // packets.STRIDE + ANCHOR_HALF_WIDTH
    clock = packets.inspect(trace, pcm, [anchor])
    section = packets.compare_master(trace, pcm, clock["anchors"][0], master, edge,
                                     (0, WINDOW_FRAMES), require_continuity=True)
    if not section["continuity"]["matches"]:
        raise ValueError(f"Process loopback differs from the master: {section['continuity']['issueCodes']}.")
    return {"pcmSha256": clock["pcmSha256"], "captureFrameAtSwitch": anchor, "packetAtSwitch": clock["anchors"][0],
            "qpcStepErrorFrames": clock["qpcStepErrorFrames"], "matchedFrames": section["equalFrames"]}


def endpoint_comparison(trace, pcm, master):
    reference_region, observed_region = gain.audible_range(master), gain.audible_range(pcm)
    if reference_region is None or observed_region is None:
        raise ValueError("The endpoint and master must both contain the active signal.")
    onset = observed_region[0] - reference_region[0]
    end = onset + WINDOW_FRAMES
    if onset < 0 or end > trace["frames"]:
        raise ValueError("The endpoint does not cover the complete active window.")
    clock = packets.inspect(trace, pcm, [onset, end - 1])
    if not clock["deviceClockAdvances"]:
        raise ValueError("The endpoint did not report an advancing device clock.")
    if any(onset < row["copiedFrame"] < end for row in clock["devicePositionDifferences"]):
        raise ValueError("The endpoint has a device-clock break inside the active window.")
    if any((start < end and start + count > onset and flags & packets.TIMESTAMP_ERROR)
           or (onset < start < end and flags & packets.DISCONTINUITY)
           for start, count, flags, *_ in trace["packetClock"]["rows"]):
        raise ValueError("An audio packet in the active endpoint window is invalid or discontinuous.")
    level = gain.compare_playback_levels(trace, (onset, end), master, pcm[onset * packets.STRIDE:end * packets.STRIDE])
    if level["status"] != "compared" or level["maximumAbsoluteError"] > MAX_ENDPOINT_ERROR:
        raise ValueError("The recorded endpoint level does not explain its active PCM.")
    return {"pcmSha256": clock["pcmSha256"], "capturedWindow": [onset, end],
            "devicePositionDifferences": clock["devicePositionDifferences"],
            "endpointLevelComparison": level}


def verify(evidence, pin, capture, selector_format="clap"):
    _, plan, waves, _ = active.seek.approved_inputs(evidence, pin)
    state = active.native.approved_fixture_state(evidence)
    active.inspect_project(capture / "switch-readback.transit", state, False, plan, waves[0], selector_format)
    active.inspect_project(capture / "switch-saved.transit", state, True, plan, waves[0], selector_format)
    folder = capture / "switch"
    retained = active.audio.samples(active.audio.read_capture(waves[0]))
    callback = active.compare(folder, retained[active.OFFSET * 2:(active.OFFSET + active.SLICE) * 2], selector_format)
    entry, = callback["nativeEntryFrames"]
    selection = active.seek.json_file(folder / "selection.json")
    if (selection["stateHex"] != state.hex() or selection["device"] == "No hardware (silent)"
            or not selection["request"]["playing"] or not selection["end"]["playing"]
            or selection["response"] != {"value": 0}
            or not selection["request"]["position"] <= entry <= selection["end"]["position"]):
        raise ValueError("The hardware playback does not match the observed switch request.")
    master = active_reference(active.seek.playing_capture(folder)[0])
    trace = active.seek.json_file(folder / "process.json", RECEIPT_LIMIT)
    ready = active.seek.json_file(folder / "ready.json")
    clock = trace["packetClock"]
    if (trace["sampleRateHz"] != active.audio.RATE or clock["waitMode"] != "event"
            or not 100 <= trace["requestedCaptureDurationMs"] <= 7500
            or any(clock[key] != ready[key] for key in ("captureReadyQpc", "qpcFrequencyHz"))):
        raise ValueError("The capture receipt does not match the device clock witness.")
    raw = active.routes.read(folder / "process.f32le", PCM_LIMIT)
    _, master_trace = active.seek.playing_trace(folder, "mix")
    result = {"sdkVersion": SDK_VERSION, "suiteSha256": pin, "device": selection["device"], "callback": callback,
              "observedCallbackFrames": sorted({count for count, _, _ in master_trace["callbackTiming"]["blocks"]}),
              "switchRequestFrame": selection["request"]["position"],
              "postCommandStatusFrame": selection["after"]["position"],
              "process": process_comparison(trace, raw, master, entry)}
    if selector_format == "vst3":
        result["selectorFormat"] = selector_format
    if "endpoint" in trace:
        endpoint = trace["endpoint"]
        if endpoint["processId"] != trace["processId"] or endpoint["sampleRateHz"] != trace["sampleRateHz"]:
            raise ValueError("The endpoint and process receipts describe different captures.")
        result["endpoint"] = endpoint_comparison(endpoint, active.routes.read(folder / "endpoint.f32le", PCM_LIMIT), master)
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--selector-format", choices=("clap", "vst3"), default="clap")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.capture, args.selector_format), indent=2))
    except (EOFError, KeyError, OSError, TypeError, ValueError, SdkError, WaveError) as error:
        parser.exit(1, f"Could not replay the Transit WASAPI switch: {error}\n")


if __name__ == "__main__":
    main()
