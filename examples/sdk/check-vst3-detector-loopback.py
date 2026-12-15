# SPDX-License-Identifier: MIT
"""Compare same-run stereo VST3 output and WASAPI process-loopback evidence."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack

PLAYBACK = import_module("replay-vst3-detector-playback")
PACKETS = import_module("check-wasapi-packet-clock")
CAPTURE_LIMIT = 8 * 1024 * 1024


def inspect_loopback(directory, processor):
    path = directory / "loopback.f32le"
    receipt_path = directory / "loopback.json"
    ready_path = directory / "capture-ready.json"
    pcm = PACKETS.read_bounded(path, CAPTURE_LIMIT)
    receipt = json.loads(PACKETS.read_bounded(receipt_path, 3 * 1024 * 1024))
    ready = json.loads(PACKETS.read_bounded(ready_path, 4096))
    trace = json.loads(PACKETS.read_bounded(directory / "callback.json", 2 * 1024 * 1024))
    if (receipt["processId"] != processor["processId"] or receipt["sampleRateHz"] != processor["sampleRateHz"]
            or processor["projectStartFrame"] != 0):
        raise ValueError("Expected a same-process, same-rate capture from the start of the reference.")
    packet_report = PACKETS.inspect(receipt, pcm)
    clock = receipt["packetClock"]
    if (clock["version"] != 2 or clock["waitMode"] != "event" or not clock["audioWakeups"]
            or ready["qpcFrequencyHz"] != trace["qpcFrequency"]
            or any(ready[key] != clock[key] for key in ("captureReadyQpc", "qpcFrequencyHz"))
            or ready["captureReadyQpc"] >= trace["blocks"][0]["qpcStart"]):
        raise ValueError("The event capture must be ready before the first processor callback in the window.")

    onset = last = None
    for index, pair in enumerate(iter_unpack("<ff", pcm)):
        if not all(map(isfinite, pair)):
            raise ValueError("Non-finite loopback PCM.")
        if any(pair):
            if onset is None:
                onset = index
            last = index
    frames = processor["matchedFrames"]
    if onset is None or onset == 0 or onset + frames >= receipt["frames"] or last >= receipt["frames"] - 1:
        raise ValueError("Expected a signal with captured silence before and after the comparison window.")
    rows = clock["rows"]
    final = next(row for row in rows if row[0] <= onset + frames - 1 < row[0] + row[1])
    measured = trace["blocks"][processor["callbackCount"] - 1]
    if final[5] < measured["qpcEnd"]:
        raise ValueError("The capture window ended before the final measured processor callback.")

    flagged = [start for start, count, flags, *_ in rows if start < onset + frames and start + count > onset
               and flags & (PACKETS.DISCONTINUITY | PACKETS.TIMESTAMP_ERROR)]
    outputs = compare_channels(directory, pcm[onset * 8:(onset + frames) * 8], frames)
    extent = last - onset + 1
    conforms = extent == frames and not flagged and all(output["unequalSampleFrames"] == 0 for output in outputs)
    result = {"processId": receipt["processId"], "onsetFrame": onset, "nonSilentExtentFrames": extent,
            "comparedFrames": frames, "channels": outputs, "flaggedPacketsInWindow": flagged,
            "packets": packet_report["packets"], "pcmSha256": packet_report["pcmSha256"],
            "receipt": PLAYBACK.PROBE["identity"](receipt_path), "processConforms": conforms}
    master = directory / "master.f32le"
    sample_count = directory / "samples"
    if master.exists() or sample_count.exists():
        master_pcm = PACKETS.read_bounded(master, CAPTURE_LIMIT)
        if len(master_pcm) != frames * 8 or float(PACKETS.read_bounded(sample_count, 32)) != frames:
            raise ValueError("The host master tap did not cover the same frame extent.")
        result["hostMaster"] = {"frames": frames, "pcm": PLAYBACK.PROBE["identity"](master),
                                "channels": compare_channels(directory, master_pcm, frames)}
        block_frames = trace["blocks"][0]["frames"]
        ramp = initial_linear_gain(pcm, master_pcm, onset - 1, frames, block_frames)
        if not conforms and ramp is not None:
            result["matchingInitialGainModel"] = ramp
    return result


def initial_linear_gain(pcm, master, start, frames, block_frames):
    """Identify this specific gain shape without deeming it a conforming capture."""
    if not 0 < block_frames < frames or any(pcm[:start * 8]):
        return None
    capture = iter_unpack("<ff", pcm[start * 8:(start + frames) * 8])
    error = 0.0
    for index, (actual, expected) in enumerate(zip(capture, iter_unpack("<ff", master), strict=True)):
        gain = min(index / block_frames, 1.0)
        if index >= block_frames and actual != expected:
            return None
        error = max(error, *(abs(value - reference * gain) for value, reference in zip(actual, expected)))
    if error > 2 ** -24:
        return None
    return {"captureStartFrame": start, "rampFrames": block_frames, "maxAbsoluteError": error}


def compare_channels(directory, pcm, frames):
    outputs = []
    for channel, name in enumerate(("callback.f32le", "callback.right.f32le")):
        with (directory / name).open("rb") as source:
            expected = source.read(frames * 4)
        actual = b"".join(pcm[i * 8 + channel * 4:i * 8 + channel * 4 + 4] for i in range(frames))
        first_difference = None
        different_frames = 0
        max_error = 0.0
        for index, ((observed,), (reference,)) in enumerate(
                zip(iter_unpack("<f", actual), iter_unpack("<f", expected), strict=True)):
            if not isfinite(observed):
                raise ValueError("Non-finite sample in the stereo comparison window.")
            if observed != reference:
                different_frames += 1
                if first_difference is None:
                    first_difference = index
                max_error = max(max_error, abs(observed - reference))
        outputs.append({"channel": channel, "byteEqual": actual == expected, "unequalSampleFrames": different_frames,
                        "firstDifferentFrame": first_difference, "maxAbsoluteError": max_error})
    return outputs


def verify(evidence, module, silent, duplicate, rate):
    processors = PLAYBACK.compare(evidence, module, silent, duplicate, rate, require_stereo=True, device=True)
    captures = [inspect_loopback(directory, report) for directory, report in
                zip((silent, duplicate), processors["captures"], strict=True)]
    return {"format": "OSTF-Vst3DetectorProcessLoopback-1", "processorPair": processors,
            "captures": captures, "bothProcessesConform": all(capture["processConforms"] for capture in captures)}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("evidence", "module", "silent", "duplicate"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--require-full-match", action="store_true")
    args = vars(parser.parse_args())
    strict = args.pop("require_full_match")
    try:
        result = verify(**args)
        print(json.dumps(result, indent=2))
        return int(strict and not result["bothProcessesConform"])
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"VST3 process loopback verification failed: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
