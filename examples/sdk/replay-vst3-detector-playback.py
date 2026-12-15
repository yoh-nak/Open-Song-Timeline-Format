# SPDX-License-Identifier: MIT
"""Replay two real-host callback recordings of the same stereo VST3 sidechain fixture."""

from argparse import ArgumentParser
import json
from pathlib import Path
from runpy import run_path
from struct import iter_unpack

HERE = Path(__file__).resolve().parent
CALLBACK = run_path(str(HERE / "check-vst3-sidechain-callback-trace.py"))
PROBE = CALLBACK["PROBE"]


def replay_capture(directory, module, expected, rate, program, detector, duplicate, *, right, software_only):
    observation_path = directory / "host-observation.json"
    observation = json.loads(observation_path.read_bytes())
    device = observation.get("audioBackend") or observation.get("audioDevice")
    if not software_only and not device:
        raise ValueError("Device-backed playback requires the host's audio backend or device observation.")
    start = observation["projectStartFrame"]
    frames = observation["frames"]
    end = start + frames
    if observation["sampleRateHz"] != rate or not 0 <= start < end <= len(expected) // 4:
        raise ValueError("The observed playback range is outside the reference fixture.")
    trace = directory / "callback.json"
    verified = CALLBACK["verify_window"](observation_path, module, trace, directory / "callback.f32le",
                                         expected[start * 4:end * 4], software_only=software_only)
    callback = json.loads(trace.read_bytes())
    if right is not None:
        right_pcm = directory / "callback.right.f32le"
        if callback.get("outputChannels") != 2 or right_pcm.stat().st_size != callback["frames"] * 4:
            raise ValueError("Expected a right output recorded over the same callback frames.")
        with right_pcm.open("rb") as stream:
            if stream.read(frames * 4) != right[start * 4:end * 4]:
                raise ValueError("Right output PCM differs from the reference window.")
        verified["rightPcm"] = PROBE["identity"](right_pcm)
    if not software_only:
        verified["audioDeviceObservation"] = device
    input_receipt = directory / "input.json"
    report = json.loads(input_receipt.read_bytes())
    pcm = directory / "input.f32le"
    if (report["format"] != "OSTF-Vst3SidechainInputs-1" or report["processId"] != verified["processId"]
            or report["sampleRateHz"] != rate or report["omitted"] != 0 or report["frames"] != callback["frames"]
            or pcm.stat().st_size != report["frames"] * 16 or len(report["blocks"]) != len(callback["blocks"])):
        raise ValueError("Input receipt and callback capture disagree.")
    for inputs, output in zip(report["blocks"], callback["blocks"], strict=True):
        if any(inputs[key] != output[key] for key in ("offset", "frames", "processMode")):
            raise ValueError("Input and output callback partitions differ.")
        if output["offset"] < frames and (inputs["detectorChannels"] != 2 or inputs["accepted"] is not True):
            raise ValueError("The processor did not accept the expected stereo auxiliary input.")
    nonzero_extra = 0
    with pcm.open("rb") as stream:
        for index, actual in enumerate(iter_unpack("<ffff", stream.read(frames * 16)), start):
            left = program[index % len(program)]
            key = detector[index % len(detector)]
            extra = key if duplicate else 0
            if actual != (left, -0.5 * left, key, extra):
                raise ValueError(f"Input or detector transport differs from the fixture at project frame {index}.")
            nonzero_extra += actual[3] != 0
    return {**verified, "host": observation["host"], "projectStartFrame": start, "projectEndFrame": end,
            "detectorTransport": "duplicate" if duplicate else "silent", "nonzeroExtraFrames": nonzero_extra,
            "inputPcm": PROBE["identity"](pcm), "inputReceipt": PROBE["identity"](input_receipt)}


def compare(evidence, module, silent, duplicate, rate, *, require_stereo=False, device=False):
    expected, right = CALLBACK["reference_channels"](evidence, rate)
    frames = len(expected) // 4
    contexts = (PROBE["PARTITION_PROGRAM"], PROBE["PARTITION_DETECTOR"])
    results = [replay_capture(path, module, expected, rate, *contexts, uses_duplicate,
                              right=right if require_stereo else None, software_only=not device)
               for path, uses_duplicate in ((silent, False), (duplicate, True))]
    first, second = results
    if first["host"]["sha256"] == second["host"]["sha256"] or first["processId"] == second["processId"]:
        raise ValueError("The two measurements must come from distinct hosts and processes.")
    start = max(result["projectStartFrame"] for result in results)
    end = min(result["projectEndFrame"] for result in results)
    if end <= start:
        raise ValueError("The measurements do not share a playback window.")
    result = {"format": "OSTF-Vst3DetectorPlaybackPair-1", "fixtureFrames": frames,
            "referenceReceipt": PROBE["identity"](evidence / "receipt.json"),
            "sameModule": first["traceModule"], "sharedStartFrame": start, "sharedEndFrame": end,
            "sharedPcmByteEqual": True, "captures": results}
    if require_stereo:
        result["verifiedOutputChannels"] = ["left", "right"]
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("evidence", "module", "silent", "duplicate"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--rate", type=int, default=44100)
    parser.add_argument("--require-stereo", action="store_true")
    parser.add_argument("--device", action="store_true", help="Require device-backed host observations.")
    args = parser.parse_args()
    try:
        print(json.dumps(compare(**vars(args)), indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"VST3 detector playback comparison failed: {error}\n")


if __name__ == "__main__":
    main()
