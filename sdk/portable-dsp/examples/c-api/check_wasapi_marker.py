# SPDX-License-Identifier: MIT
"""Verify stereo Float32 continuity from this probe's process loopback."""

import argparse
from bisect import bisect_left, bisect_right
from itertools import chain
import json
from pathlib import Path
import platform
import struct
import subprocess

from check_wasapi_observation import REPORT_LIMIT, assess, identify, load_json

FORMAT = "OSTF-WASAPI-Process-Loopback-Marker-1"
SERIAL = "gain-filter-delay"
SIDECHAIN = "mono-sidechain-compressor"
SOURCE_FRAMES = 96000
DELAY = 3
RATE = 48000
GUARD = 64
FRAME = struct.Struct("<ff")
PEAK = 1 / 2048
STALL_BLOCK = 80
STALL_MS = 65
PREROLL_FRAMES = 4800


class MarkerDifference(ValueError):
    def __init__(self, frame, start, measured, target):
        super().__init__(f"PCM differs at marker-relative frame {frame}: expected {target}, got {measured}.")
        self.detail = {"markerRelativeFrame": frame, "captureFrame": start + frame,
                       "observed": list(measured), "expected": list(target)}


def expected_marker(fixture=SERIAL):
    delay, pulse_width = (0, 1) if fixture == SIDECHAIN else (DELAY, 2)
    for frame in range(SOURCE_FRAMES):
        position = frame - delay
        if position < 0 or position % 32 >= pulse_width:
            yield 0.0, 0.0
            continue
        word = ((position // 32) * 0x9E3779B9 + 0x85EBCA6B) & 0xFFFFFFFF
        word = ((word ^ (word >> 16)) * 0x7FEB352D) & 0xFFFFFFFF
        sample = PEAK if word >> 31 else -PEAK
        if fixture == SIDECHAIN and 37 <= position % 127 < 91:
            sample *= .5
        yield sample, -sample


def compare(pcm, captured_frames, sample_rate=RATE, *, fixture=SERIAL):
    if (not SOURCE_FRAMES + GUARD * 2 <= captured_frames <= sample_rate * 10
            or len(pcm) != FRAME.size * captured_frames):
        raise ValueError("The Float32 capture does not match the recorded frame count and limits.")
    first = next((index for index, pair in enumerate(FRAME.iter_unpack(pcm)) if pair != (0.0, 0.0)), None)
    if first is None:
        raise ValueError("The process capture did not contain a marker.")
    start = first if fixture == SIDECHAIN else first - DELAY
    if start < GUARD or start + SOURCE_FRAMES + GUARD > captured_frames:
        raise ValueError("Both marker silence guards must be present.")
    guards = [(0.0, 0.0)] * GUARD
    expected = chain(guards, expected_marker(fixture), guards)
    span = memoryview(pcm)[(start - GUARD) * FRAME.size:(start + SOURCE_FRAMES + GUARD) * FRAME.size]
    for frame, (measured, target) in enumerate(zip(FRAME.iter_unpack(span), expected, strict=True), start=-GUARD):
        if measured != target:
            raise MarkerDifference(frame, start, measured, target)
    return {"firstMarkerFrame": start, "sourceFramesMatched": SOURCE_FRAMES,
            "guardFramesEachSide": GUARD, "peak": PEAK, "channelCount": 2, "samplesExactlyMatched": True}


def correlate_capture_clock(observation, capture_frame):
    """Locate a copied sample on QPC and retain the nearest observed hardware positions."""
    capture = observation["processLoopback"]
    rows = capture["packetPositions"]
    rate = capture["sampleRateHz"]
    if not isinstance(rows, list) or len(rows) != capture["packets"] or not 1 <= len(rows) <= 8192:
        raise ValueError("Expected positions for every captured packet.")
    offset = previous_stamp = 0
    anchor = None
    for row in rows:
        if not isinstance(row, list) or len(row) != 4 or any(type(value) is not int for value in row):
            raise ValueError("A marker packet position is malformed.")
        start, length, flags, stamp = row
        if (start != offset or not 0 < length <= capture["frames"] - offset or not 0 <= flags <= 3
                or (offset != 0 and flags & 1) or not 0 < stamp < 2**64 or stamp <= previous_stamp):
            raise ValueError("Marker packets must have contiguous copied frames and increasing valid timestamps.")
        offset += length
        previous_stamp = stamp
        if start <= capture_frame < offset:
            anchor = row
    if offset != capture["frames"] or anchor is None:
        raise ValueError("Marker packet positions do not cover the requested capture frame.")

    start, _, flags, packet_stamp = anchor
    ticks_per_second = 10_000_000
    # Keep the sub-frame fraction for comparisons with hardware positions and the stall interval.
    qpc_numerator = packet_stamp * rate + (capture_frame - start) * ticks_per_second
    trace = observation["traceWindows"]
    hardware = [[position, stamp] for position, stamp, result in trace["deviceClock"] if result == 0]
    ticks = [stamp * rate for _, stamp in hardware]
    before = bisect_right(ticks, qpc_numerator) - 1
    after = bisect_left(ticks, qpc_numerator)
    if before >= 0 and ticks[before] == qpc_numerator:
        after = before
    report = {"captureFrame": capture_frame, "packetCopiedFrame": start, "packetFlags": flags,
              "packetQpc100ns": packet_stamp, "estimatedSampleQpc100ns": qpc_numerator // rate,
              "hardwareAtOrBefore": hardware[before] if before >= 0 else None,
              "hardwareAtOrAfter": hardware[after] if after < len(hardware) else None}
    if "markerControl" in observation:
        control_start, control_end = observation["markerControl"]["qpc"]
        estimated_raw = qpc_numerator * trace["frequencyHz"]
        scale = ticks_per_second * rate
        report["estimatedSampleDuringStall"] = control_start * scale <= estimated_raw < control_end * scale
    return report


def assess_capture(observation, blocks, pcm_path, *, expect_control=False, sample_rate=RATE, observe_device_clock=False,
                   fixture=SERIAL):
    if type(blocks) is not int or not 1 <= blocks <= 600:
        raise ValueError("Expected a marker run of at most 600 submitted blocks.")
    if sample_rate not in (44100, RATE) or (expect_control and sample_rate != RATE):
        raise ValueError("Use a 44.1 or 48 kHz marker rate. The stall control requires 48 kHz.")
    if fixture not in (SERIAL, SIDECHAIN):
        raise ValueError("Unrecognized WASAPI marker fixture.")
    base = assess(observation, fixture, blocks, trace_windows=True, sample_rate=sample_rate,
                  expect_silent=False, observe_device_clock=observe_device_clock)
    if (base["endpoint"] != "observed" or observation["channels"] != 2
            or (expect_control and observation["endpointMixRateHz"] != RATE)
            or observation["submittedFrames"] < SOURCE_FRAMES + GUARD):
        raise ValueError("Expected a stereo marker run with enough submitted samples and the required mix rate.")
    capture = observation["processLoopback"]
    if capture.get("sampleRateHz", RATE) != sample_rate:
        raise ValueError("The requested marker rate differs from the captured format.")
    preroll = capture.get("prerollFrames", 0)
    if (any(type(capture[key]) is not int or capture[key] < 0
            for key in ("frames", "packets", "discontinuitiesAfterFirst", "timestampErrors", "markerFrames"))
            or capture["markerFrames"] != SOURCE_FRAMES or not 0 < capture["packets"] <= capture["frames"]
            or type(preroll) is not int or preroll not in (0, PREROLL_FRAMES)
            or observation["submittedFrames"] < preroll + SOURCE_FRAMES + GUARD
            or capture["discontinuitiesAfterFirst"] or capture["timestampErrors"]):
        raise ValueError("The process capture is incomplete or reports a discontinuity or timestamp error.")
    with pcm_path.open("rb") as stream:
        pcm = stream.read(sample_rate * 10 * FRAME.size + 1)
    marker_control = observation.get("markerControl")
    if expect_control != (marker_control is not None):
        raise ValueError("The reported render stall does not match the requested mode.")
    if expect_control:
        trace = observation["traceWindows"]
        windows = trace["render"]
        control_start, control_end = marker_control["qpc"]
        wake, _, released, padding = windows[STALL_BLOCK - 1]
        capacity = observation["endpointBufferFrames"]
        source_frame = sum(capacity - window[3] for window in windows[:STALL_BLOCK - 1])
        marker_frame = source_frame - preroll
        if (marker_control["block"] != STALL_BLOCK or marker_control["sourceFrameBeforeBlock"] != source_frame
                or marker_control["sleepMs"] != STALL_MS or not wake <= control_start < control_end <= released
                or (control_end - control_start) * 1000 < (STALL_MS - 5) * trace["frequencyHz"]
                or padding != 0 or not capacity < marker_frame < SOURCE_FRAMES - capacity):
            raise ValueError("The recorded render stall or queue observation does not match the control.")
        try:
            compare(pcm, capture["frames"], fixture=fixture)
        except MarkerDifference as error:
            if not marker_frame - capacity <= error.detail["markerRelativeFrame"] <= marker_frame + capacity:
                raise ValueError(f"The first PCM difference ({error.detail['markerRelativeFrame']}) "
                                 f"is outside the stalled block boundary ({marker_frame}).") from error
            matching = {"samplesExactlyMatched": False, "stallControlDetected": True,
                        "firstDifference": error.detail, "sourceFrameBeforeStalledBlock": source_frame}
        else:
            raise ValueError("The render stall did not produce a detectable sample difference.")
    else:
        matching = compare(pcm, capture["frames"], sample_rate, fixture=fixture)
    clock_match = {}
    if "packetPositions" in capture:
        if not observe_device_clock:
            raise ValueError("Marker packet positions require hardware position observation.")
        if expect_control:
            observed_frame = matching["firstDifference"]["captureFrame"]
            event = "first-differing-sample"
        else:
            observed_frame = matching["firstMarkerFrame"] + (0 if fixture == SIDECHAIN else DELAY)
            event = "first-marker-pulse"
        clock_match = {"clockCorrelation": {"event": event, **correlate_capture_clock(observation, observed_frame)}}
    return {"endpoint": base["endpoint"], "renderSubmission": base["renderSubmission"],
            **({"deviceClock": base["deviceClock"]} if observe_device_clock else {}),
            "processMixMarker": matching, **clock_match, "physicalDeviceOutput": "unverified"}


def verify_marker(report, probe, library, pcm):
    identity = {"probe": identify(probe), "library": identify(library)}
    if report["format"] != FORMAT or report["binaries"] != identity or report["captureIdentity"] != identify(pcm):
        raise ValueError("The report, binaries or capture do not match.")
    control = report.get("requestedStallControl", False)
    observe_device_clock = report.get("requestedDeviceClock", False)
    if type(control) is not bool or type(observe_device_clock) is not bool:
        raise ValueError("Invalid render stall control or hardware position request.")
    assessment = assess_capture(report["observation"], report["blocks"], pcm, expect_control=control,
                                sample_rate=report.get("requestedSampleRateHz", RATE),
                                observe_device_clock=observe_device_clock, fixture=report.get("requestedFixture", SERIAL))
    if report["assessment"] != assessment:
        raise ValueError("The retained assessment differs from its observations.")
    return assessment


def verify_mismatch(directory, probe, library):
    report = load_json(directory / "mismatch.json", REPORT_LIMIT)
    raw_observation = directory / "unmatched-observation.json"
    pcm = directory / "capture.f32le"
    if (report["format"] != FORMAT or report["status"] != "pcm-mismatch"
            or report["binaries"] != {"probe": identify(probe), "library": identify(library)}
            or report["captureIdentity"] != identify(pcm) or report["observationIdentity"] != identify(raw_observation)):
        raise ValueError("The mismatch report does not match the binaries, observations or capture.")
    observation = load_json(raw_observation, REPORT_LIMIT)
    if (report["endpointMixRateHz"] != observation["endpointMixRateHz"]
            or report["sharedModeRateConversion"] is not observation["sharedModeRateConversion"]):
        raise ValueError("The mismatch report does not match the observed sample-rate conversion.")
    try:
        assess_capture(observation, observation["renderBlocks"], pcm, sample_rate=report["requestedSampleRateHz"],
                       observe_device_clock="deviceClock" in observation["traceWindows"],
                       fixture=report.get("requestedFixture", SERIAL))
    except MarkerDifference as error:
        if report["firstDifference"] != error.detail:
            raise ValueError("The reported first PCM difference does not match the capture.") from error
        return {"status": "pcm-mismatch", "firstDifference": error.detail,
                "sharedModeRateConversion": report["sharedModeRateConversion"]}
    raise ValueError("The capture matches the marker and does not reproduce a PCM mismatch.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("library", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--blocks", type=int, default=250)
    parser.add_argument("--sample-rate", type=int, choices=(44100, RATE), help="Render and capture client sample rate")
    parser.add_argument("--fixture", choices=(SERIAL, SIDECHAIN), help="Process the marker through the selected graph")
    parser.add_argument("--stall-control", action="store_true", help="Test a deliberate submission stall")
    parser.add_argument("--observe-device-clock", action="store_true", help="Record hardware positions during the marker run")
    verification = parser.add_mutually_exclusive_group()
    verification.add_argument("--verify", action="store_true")
    verification.add_argument("--verify-mismatch", action="store_true", help="Replay and verify a retained PCM mismatch")
    args = parser.parse_args()
    try:
        probe, library = (path.resolve(strict=True) for path in (args.probe, args.library))
        identity = {"probe": identify(probe), "library": identify(library)}
        pcm = args.directory.resolve() / "capture.f32le"
        report_path = pcm.with_name("report.json")
        if args.verify or args.verify_mismatch:
            if args.stall_control or args.observe_device_clock or args.sample_rate is not None or args.fixture is not None:
                raise ValueError("Verification reads the observation options from the saved report.")
            if args.verify_mismatch:
                assessment = verify_mismatch(pcm.parent, probe, library)
            else:
                report = load_json(report_path, REPORT_LIMIT)
                assessment = verify_marker(report, probe, library, pcm)
        else:
            rate = args.sample_rate or RATE
            fixture = args.fixture or SERIAL
            if args.stall_control and rate != RATE:
                raise ValueError("The stall control requires 48 kHz.")
            if not (STALL_BLOCK if args.stall_control else 0) < args.blocks <= 600:
                raise ValueError("Use up to 600 blocks and more than 80 for a stall control.")
            pcm.parent.mkdir()
            control_args = ["--marker-stall-control"] if args.stall_control else []
            clock_args = ["--observe-device-clock"] if args.observe_device_clock else []
            fixture_args = ["--sidechain"] if fixture == SIDECHAIN else []
            result = subprocess.run([probe, *fixture_args, "--expect-library", library, "--trace-windows", *clock_args, "--loopback-marker",
                                     pcm, *control_args, "--sample-rate", str(rate), "--blocks", str(args.blocks)],
                                    capture_output=True, timeout=40)
            if result.returncode:
                raise ValueError(result.stderr.decode("utf-8", errors="replace").strip() or "The marker probe failed.")
            observation = json.loads(result.stdout)
            if identity != {"probe": identify(probe), "library": identify(library)}:
                raise ValueError("The native library or probe changed during capture.")
            try:
                assessment = assess_capture(observation, args.blocks, pcm, expect_control=args.stall_control, sample_rate=rate,
                                            observe_device_clock=args.observe_device_clock, fixture=fixture)
            except MarkerDifference as error:
                observed_path = pcm.with_name("unmatched-observation.json")
                observed_path.write_bytes(result.stdout)
                mismatch = {
                    "format": FORMAT, "status": "pcm-mismatch", "os": platform.platform(),
                    "architecture": platform.machine(), "binaries": identity, "captureIdentity": identify(pcm),
                    "observationIdentity": identify(observed_path), "requestedSampleRateHz": rate, "requestedFixture": fixture,
                    "endpointMixRateHz": observation["endpointMixRateHz"],
                    "sharedModeRateConversion": observation["sharedModeRateConversion"],
                    "firstDifference": error.detail,
                }
                pcm.with_name("mismatch.json").write_text(json.dumps(mismatch, indent=2, allow_nan=False) + "\n",
                                                        encoding="utf-8")
                raise
            except ValueError:
                pcm.with_name("unmatched-observation.json").write_bytes(result.stdout)
                raise
            report = {"format": FORMAT, "os": platform.platform(), "architecture": platform.machine(),
                      "binaries": identity, "captureIdentity": identify(pcm), "blocks": args.blocks,
                      "requestedSampleRateHz": rate,
                      **({"requestedFixture": fixture} if fixture != SERIAL else {}),
                      **({"requestedDeviceClock": True} if args.observe_device_clock else {}),
                      "requestedStallControl": args.stall_control, "observation": observation, "assessment": assessment}
            with report_path.open("x", encoding="utf-8") as output:
                json.dump(report, output, indent=2, allow_nan=False)
                output.write("\n")
        print(json.dumps(assessment))
    except (KeyError, OSError, TypeError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
