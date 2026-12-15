# SPDX-License-Identifier: MIT
"""Compare qualified REAPER playback with an isolated WASAPI endpoint receipt."""

from argparse import ArgumentParser
from importlib import import_module
import json
from pathlib import Path

from ostf_sdk import SdkError

qualified = import_module("check-frozen-reaper-qualified-live")
gain = import_module("check-saved-gain-device")
loopback = import_module("check-frozen-transit-qualified-loopback")
packets = loopback.packets

RATE = 48000
WINDOW_COUNT = 3
MAX_ERROR = 2e-8


def compare(folder, master, process_id):
    info = json.loads(qualified.read(folder, "endpoint.json", 1_048_576))
    ready = json.loads(qualified.read(folder, "ready.json", 4096))
    clock = info["packetClock"]
    if (info["processId"] != process_id or info["sampleRateHz"] != RATE or clock["waitMode"] != "event"
            or info["sessionChecks"] < 2
            or any(clock[key] != ready[key] for key in ("captureReadyQpc", "qpcFrequencyHz"))):
        raise ValueError("The isolated endpoint receipt does not match the capture setup.")
    raw = packets.read_bounded(folder / "endpoint.f32le", RATE * 8 * packets.STRIDE)
    evidence = packets.inspect(info, raw)
    reference = loopback.stereo(master)
    observed = loopback.stereo(raw)
    # Windows volume scaling can change the threshold crossing by a few frames.
    # Compare guarded windows and derive the gain from the timed session receipt.
    reference_regions = loopback.activity(reference, count=WINDOW_COUNT)
    capture_regions = loopback.activity(observed, count=WINDOW_COUNT)
    windows = []
    for (first, last), (onset, _) in zip(reference_regions, capture_regions, strict=True):
        start, end = first - loopback.GUARD, last + loopback.GUARD
        guess = onset - first
        candidates = []
        for offset in range(guess - loopback.SEARCH_RADIUS, guess + loopback.SEARCH_RADIUS + 1):
            begin, stop = start + offset, end + offset
            if not 0 <= begin < stop <= len(observed):
                continue
            predicted = master[start * packets.STRIDE:end * packets.STRIDE]
            measured = raw[begin * packets.STRIDE:stop * packets.STRIDE]
            levels = gain.compare_playback_levels(info, (begin, stop), predicted, measured)
            if levels["status"] == "compared" and levels["predictedScale"] > 0:
                candidates.append((levels["maximumAbsoluteError"], offset, levels))
        if not candidates:
            raise ValueError("The endpoint did not supply a stable, nonzero level for a guarded window.")
        error, offset, levels = min(candidates, key=lambda row: row[0])
        if error > MAX_ERROR:
            raise ValueError(f"The endpoint PCM differs from the level-adjusted host window (peak {error:.6g}).")
        windows.append({"referenceFrames": [start, end], "captureFrames": [start + offset, end + offset],
                        "offsetFrames": offset, "levels": levels})
    if len({window["offsetFrames"] for window in windows}) != 1:
        raise ValueError("The three endpoint windows disagree on relative timing.")
    first = windows[0]["captureFrames"][0]
    last = windows[-1]["captureFrames"][1]
    if any((start < last and start + count > first and flags & packets.TIMESTAMP_ERROR)
           or (first < start < last and flags & packets.DISCONTINUITY)
           for start, count, flags, *_ in clock["rows"]):
        raise ValueError("Invalid endpoint packet between the first and final windows.")
    span_start = windows[0]["referenceFrames"][0]
    span_end = windows[-1]["referenceFrames"][1]
    span = gain.compare_playback_levels(info, (first, last), master[span_start * packets.STRIDE:span_end * packets.STRIDE],
                                        raw[first * packets.STRIDE:last * packets.STRIDE])
    if span["status"] != "compared" or span["maximumAbsoluteError"] > MAX_ERROR:
        raise ValueError("The endpoint PCM differs within the full guarded playback span.")
    device = packets.inspect(info, raw, [first, last - 1], device_window=(first, last))
    if device["devicePositionWindow"]["status"] != "continuous":
        raise ValueError("The WASAPI device clock has a break between the measured windows.")
    return {"pcmSha256": evidence["pcmSha256"], "sessionChecks": info["sessionChecks"],
            "windows": windows, "span": span, "deviceAnchors": device["anchors"]}


def compare_process(folder, master, process_id, bounds):
    trace = json.loads(qualified.read(folder, "process.json", 1_048_576))
    ready = json.loads(qualified.read(folder, "ready.json", 4096))
    clock = trace["packetClock"]
    if (trace["processId"] != process_id or trace["sampleRateHz"] != RATE or clock["waitMode"] != "event"
            or any(clock[key] != ready[key] for key in ("captureReadyQpc", "qpcFrequencyHz"))):
        raise ValueError("The process-only receipt does not match the capture setup.")
    raw = packets.read_bounded(folder / "process.f32le", RATE * 8 * packets.STRIDE)
    first, last = bounds
    expected = master[first * packets.STRIDE:last * packets.STRIDE]
    match = raw.find(expected)
    if match < 0 or match % packets.STRIDE or raw.find(expected, match + 1) >= 0:
        raise ValueError("Expected a unique, exact process-loopback match of the guarded host span.")
    start = match // packets.STRIDE
    stop = start + last - first
    observation = packets.inspect(trace, raw, [start, stop - 1])
    if any((packet < stop and packet + count > start and flags & packets.TIMESTAMP_ERROR)
           or (start < packet < stop and flags & packets.DISCONTINUITY)
           for packet, count, flags, *_ in clock["rows"]):
        raise ValueError("The matched process-only span contains a packet break.")
    return {"pcmSha256": observation["pcmSha256"], "referenceFrames": [first, last],
            "captureFrames": [start, stop], "bitExactFrames": stop - start}


def verify(evidence, pin, rehearsal, capture, *, process_capture=None):
    host = qualified.verify(evidence, pin, rehearsal, capture, positive_only=True)
    processes = json.loads(qualified.read(capture, "processes.json", 16_384))
    process_host = (qualified.verify(evidence, pin, rehearsal, process_capture, positive_only=True)
                    if process_capture is not None else None)
    process_receipts = (json.loads(qualified.read(process_capture, "processes.json", 16_384))
                        if process_capture is not None else {})
    endpoint, process = {}, {}
    for phase in ("first", "reopen"):
        if processes[phase]["exitCode"] != 0:
            raise ValueError("The captured REAPER process did not exit successfully.")
        master = qualified.read(capture, f"{phase}.f32le", 3 * qualified.audio.FRAMES * packets.STRIDE)
        endpoint[phase] = compare(capture / phase, master, processes[phase]["pid"])
        if process_host is not None:
            if (process_receipts[phase]["exitCode"] != 0 or host["runs"][phase]["masterPcmSha256"]
                    != process_host["runs"][phase]["masterPcmSha256"]):
                raise ValueError("The independent process-only run does not reproduce the host master.")
            windows = endpoint[phase]["windows"]
            bounds = (windows[0]["referenceFrames"][0], windows[-1]["referenceFrames"][1])
            process[phase] = compare_process(process_capture / phase, master, process_receipts[phase]["pid"], bounds)
    return {"scope": "reaper-qualified-wasapi-endpoint-loopback", "host": host, "endpoint": endpoint,
            **({"process": process} if process else {})}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("rehearsal", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--process-capture", type=Path, help="Independent process-only recording with endpoint output enabled")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.rehearsal, args.capture,
                                process_capture=args.process_capture), indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Qualified REAPER endpoint replay failed: {error}\n")


if __name__ == "__main__":
    main()
