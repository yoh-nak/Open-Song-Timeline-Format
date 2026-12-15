# SPDX-License-Identifier: MIT
"""Replay a receiving host's fixed graph export and process capture."""

import argparse
from hashlib import file_digest, sha256
from importlib import import_module
import json
from math import isfinite
import os
from pathlib import Path
import struct


FORMAT = "OSTF-Basic-Graph-Host-Playback-1"
PROCESSOR = "gain-filter-delay"
CHANNELS = 2
MAX_WAVE = 1024 * 1024
MAX_CAPTURE = 8 * 1024 * 1024
ABSOLUTE_ERROR = 1e-7


def identify(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def binary_identity(path):
    with path.open("rb") as stream:
        identity = {"byteLength": os.fstat(stream.fileno()).st_size, "sha256": file_digest(stream, "sha256").hexdigest()}
    if identity["byteLength"] < 1:
        raise ValueError(f"{path.name} is empty.")
    return identity


def expected_wave(dry):
    """Apply y[n] = 0.25 * (x[n-3] + x[n-4]) independently to each channel."""
    both = (0.0, 0.0)
    padded = [both] * 4 + dry
    return [(0.25 * (left + previous_left), 0.25 * (right + previous_right))
            for (left, right), (previous_left, previous_right) in
            zip(padded[1:len(dry) + 1], padded[:len(dry)], strict=True)]


def check_signal(expected, actual, limit):
    peak_error, first_difference = 0.0, None
    for frame, (wanted, heard) in enumerate(zip(expected, actual, strict=True)):
        for channel, (reference, sample) in enumerate(zip(wanted, heard, strict=True)):
            error = abs(reference - sample)
            if not isfinite(error):
                raise ValueError("The compared signal has a non-finite value.")
            peak_error = max(peak_error, error)
            if error > limit and first_difference is None:
                first_difference = {"frame": frame, "channel": channel, "absoluteError": error}
    return {"peakAbsoluteError": peak_error, "firstDifference": first_difference}


def replay(folder, host, module, host_build, rate, start):
    if (type(rate) is not int or not 1 <= rate <= 768000 or type(start) is not int or start < 0 or
            not isinstance(host_build, str) or not host_build.strip() or len(host_build) > 256):
        raise ValueError("Expected the host build, valid sample rate and nonnegative capture offset.")
    reader = import_module("check-retained-dawproject-capture")
    files = {}
    waves = []
    for name in ("dry.wav", "graph.wav", "reopened.wav"):
        data = reader.read_bounded(folder / name, MAX_WAVE)
        files[name] = identify(data)
        _, pcm = reader.float32_wave(data, CHANNELS, rate)
        waves.append(list(struct.iter_unpack("<ff", pcm)))
    dry, wet, reopened = waves
    if len(dry) != len(wet) or len(wet) != len(reopened):
        raise ValueError("The dry, processed and reopened exports must have the same frame count.")
    if not all(any(frame[channel] for frame in dry[:-4]) for channel in range(CHANNELS)):
        raise ValueError("The dry fixture must exercise both channels before the four-frame tail.")
    if not all(all(isfinite(value) for value in frame) for frame in dry):
        raise ValueError("The dry signal must contain finite samples.")
    expected = expected_wave(dry)
    results = {"fixedGraph": check_signal(expected, wet, ABSOLUTE_ERROR),
               "reopen": check_signal(wet, reopened, 0)}
    receipt_data = reader.read_bounded(folder / "capture.json", 4096)
    capture = json.loads(receipt_data)
    fields = ("processId", "sampleRateHz", "channels", "frames", "packets", "discontinuities", "timestampErrors")
    if (not isinstance(capture, dict) or any(type(capture.get(field)) is not int for field in fields)
            or capture["processId"] < 1 or not 1 <= capture["packets"] <= capture["frames"]
            or (capture["sampleRateHz"], capture["channels"]) != (rate, CHANNELS)
            or capture["discontinuities"] != 0 or capture["timestampErrors"] != 0):
        raise ValueError("The receipt must describe continuous stereo process capture at the requested rate.")
    raw = reader.read_bounded(folder / "live.f32le", MAX_CAPTURE)
    end = start + len(wet)
    if len(raw) != capture["frames"] * CHANNELS * 4 or end > capture["frames"]:
        raise ValueError("The captured bytes or chosen playback window do not match the receipt.")
    stereo = struct.iter_unpack("<ff", raw[start * 8:end * 8])
    results["playback"] = check_signal(wet, stereo, ABSOLUTE_ERROR)
    files.update({"capture.json": identify(receipt_data), "live.f32le": identify(raw),
                  "project.bin": identify(reader.read_bounded(folder / "project.bin", 64 * 1024 * 1024))})
    return {"format": FORMAT, "processor": PROCESSOR, "sampleRateHz": rate, "channels": CHANNELS,
            "scope": "process-output-pcm", "hostBuild": host_build,
            "hostExecutable": binary_identity(host), "processorModule": binary_identity(module),
            "files": files, "captureFrameRange": [start, end], "processId": capture["processId"],
            "checks": results, "status": "matched" if all(item["firstDifference"] is None
                                                        for item in results.values()) else "refused"}


def verify(report_path, host, module, rate):
    reader = import_module("check-retained-dawproject-capture")
    report_data = reader.read_bounded(report_path, 16384)
    report = json.loads(report_data)
    if (not isinstance(report, dict) or report.get("format") != FORMAT or report.get("processor") != PROCESSOR
            or report.get("sampleRateHz") != rate or report.get("scope") != "process-output-pcm"
            or not isinstance(report.get("captureFrameRange"), list) or len(report["captureFrameRange"]) != 2):
        raise ValueError("The report does not describe the requested fixed graph, sample rate and capture scope.")
    replayed = replay(report_path.parent, host, module, report.get("hostBuild"), rate, report["captureFrameRange"][0])
    if replayed != report or replayed["status"] != "matched":
        raise ValueError("The replay did not match the report, binaries, project and observed audio.")
    return {**replayed, "reportIdentity": identify(report_data)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="Report stored alongside the input capture files")
    parser.add_argument("host", type=Path, help="Local file for the receiving host executable")
    parser.add_argument("module", type=Path, help="Local file for the observed processing module")
    parser.add_argument("--rate", type=int, default=48000)
    parser.add_argument("--host-build")
    parser.add_argument("--start-frame", type=int)
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    try:
        if args.verify:
            if args.host_build is not None or args.start_frame is not None:
                parser.error("--verify uses the build and offset from the report.")
            result = verify(args.report, args.host, args.module, args.rate)
        else:
            result = replay(args.report.parent, args.host, args.module, args.host_build, args.rate, args.start_frame)
            with args.report.open("x", encoding="utf-8") as stream:
                json.dump(result, stream, indent=2, allow_nan=False)
                stream.write("\n")
        print(json.dumps(result, allow_nan=False))
        return int(result["status"] != "matched")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
