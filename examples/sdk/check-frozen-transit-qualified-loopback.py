# SPDX-License-Identifier: MIT
"""Verify a qualified Transit switch at the WASAPI process loopback."""

from argparse import ArgumentParser
from hashlib import sha256
from importlib import import_module
import json
from math import isfinite, sqrt
from pathlib import Path
from struct import iter_unpack

from ostf_sdk import SdkError

qualified = import_module("check-frozen-transit-qualified-live")
packets = import_module("check-wasapi-packet-clock")

RATES = (44100, 48000)
PCM_LIMIT = 48000 * 8 * packets.STRIDE
ACTIVE_THRESHOLD = 0.0001
QUIET_GAP = 1000
GUARD = 128
SEARCH_RADIUS = 8
PCM_THRESHOLDS = {44100: (0.0012, 0.0006), 48000: (0.0065, 0.0025)}


def stereo(pcm):
    samples = list(iter_unpack("<ff", pcm))
    if not all(isfinite(left) and isfinite(right) for left, right in samples):
        raise ValueError("The capture contains a nonfinite sample.")
    return samples


def linear_rate_reference(samples, rate):
    if rate == qualified.RATE:
        return samples
    count = ((len(samples) - 1) * rate) // qualified.RATE
    converted = []
    for frame in range(count):
        pos, remainder = divmod(frame * qualified.RATE, rate)
        frac = remainder / rate
        converted.append(tuple(a + frac * (b - a)
                               for a, b in zip(samples[pos], samples[pos + 1], strict=True)))
    return converted


def activity(samples, *, count=2):
    regions = []
    for frame, values in enumerate(samples):
        if max(map(abs, values)) < ACTIVE_THRESHOLD:
            continue
        if regions and frame - regions[-1][1] < QUIET_GAP:
            regions[-1][1] = frame + 1
        else:
            regions.append([frame, frame + 1])
    if len(regions) != count:
        raise ValueError(f"Expected {count} audible playback windows with silence between them.")
    return regions


def residual(reference, observed, start, end, delay):
    if not 0 <= start + delay < end + delay <= len(observed):
        return None
    maximum = squares = 0.0
    for frame in range(start, end):
        for left, right in zip(reference[frame], observed[frame + delay], strict=True):
            error = abs(left - right)
            squares += error * error
            maximum = max(maximum, error)
    return maximum, sqrt(squares / (2 * (end - start)))


def align(reference, observed, rate):
    regions = activity(reference)
    observed_regions = activity(observed)
    windows = []
    for (first, last), (found, _) in zip(regions, observed_regions, strict=True):
        start, end = first - GUARD, last + GUARD
        if not 0 <= start < end <= len(reference):
            raise ValueError("A host playback window lacks its silence guards.")
        guess = found - first
        candidates = []
        for delay in range(guess - SEARCH_RADIUS, guess + SEARCH_RADIUS + 1):
            errors = residual(reference, observed, start, end, delay)
            if errors is not None:
                peak, rms = errors
                candidates.append((rms, peak, delay))
        if not candidates:
            raise ValueError("The process capture is missing the guarded comparison window.")
        rms, peak, delay = min(candidates)
        peak_limit, rms_limit = PCM_THRESHOLDS[rate]
        if peak > peak_limit or rms > rms_limit:
            raise ValueError(f"The {rate} Hz process window differs (peak {peak:.6g}, RMS {rms:.6g}).")
        windows.append({"referenceFrames": [start, end], "captureFrames": [start + delay, end + delay],
                        "offsetFrames": delay, "peakAbsoluteDifference": peak, "rmsAbsoluteDifference": rms})
    first, last = windows
    if abs(last["offsetFrames"] - first["offsetFrames"]) > int(rate != qualified.RATE):
        raise ValueError("The two playback windows disagree on the process frame clock.")
    return windows


def check_capture(folder, master, rate):
    info = qualified.case.seek.json_file(folder / f"process-{rate}.json")
    ready = qualified.case.seek.json_file(folder / f"ready-{rate}.json")
    clock = info["packetClock"]
    if (info["sampleRateHz"] != rate or clock["waitMode"] != "event"
            or any(clock[key] != ready[key] for key in ("captureReadyQpc", "qpcFrequencyHz"))):
        raise ValueError("The process capture differs from its preparation receipt.")
    raw = packets.read_bounded(folder / f"process-{rate}.f32le", PCM_LIMIT)
    observation = packets.inspect(info, raw)
    windows = align(linear_rate_reference(stereo(master), rate), stereo(raw), rate)
    start = windows[0]["captureFrames"][0]
    end = windows[-1]["captureFrames"][1]
    rows = clock["rows"]
    if any((packet < end and packet + length > start and flags & packets.TIMESTAMP_ERROR)
           or (start < packet < end and flags & packets.DISCONTINUITY)
           for packet, length, flags, *_ in rows):
        raise ValueError("The process clock is discontinuous between the two guarded playback windows.")
    return {"processId": info["processId"], "frames": info["frames"], "windows": windows,
            "captureSha256": observation["pcmSha256"], "referencePcmSha256": sha256(master).hexdigest()}


def verify(evidence, pin, rehearsal, capture, *, device_label, separate_48000=None):
    host = qualified.verify(evidence, pin, rehearsal, capture, device_label=device_label)
    other = (qualified.verify(evidence, pin, rehearsal, separate_48000, device_label=device_label)
             if separate_48000 is not None else host)
    results = {}
    for phase in qualified.PHASES:
        folder = capture / phase
        master = qualified.playback(folder, "mix")
        if host["runs"][phase]["masterPcmSha256"] != other["runs"][phase]["masterPcmSha256"]:
            raise ValueError("The host master output differs between the two capture rates.")
        other_folder = folder if separate_48000 is None else separate_48000 / phase
        runs = {str(rate): check_capture(location, master, rate)
                for rate, location in zip(RATES, (folder, other_folder), strict=True)}
        if separate_48000 is None and len({row["processId"] for row in runs.values()}) != 1:
            raise ValueError("Capture rates do not belong to the same host process.")
        results[phase] = runs
    return {"scope": "transit-qualified-wasapi-process-loopback", "host": host, "process": results}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("rehearsal", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--separate-48000", type=Path, help="Independent 48 kHz capture of the same playback")
    parser.add_argument("--device-label", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.rehearsal, args.capture,
                                device_label=args.device_label, separate_48000=args.separate_48000), indent=2))
    except (KeyError, OSError, SdkError, TypeError, ValueError) as error:
        parser.exit(1, f"Transit process loopback replay failed: {error}\n")


if __name__ == "__main__":
    main()
