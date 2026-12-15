# SPDX-License-Identifier: MIT
"""Prepare and compare a position-marked VST3 sidechain playback fixture."""

from argparse import ArgumentParser
from bisect import bisect_right
from hashlib import sha256, shake_256
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack, pack, unpack

BASE = import_module("check-vst3-sidechain-wasapi")
float_wave = import_module("check-vst3-sidechain-host-exports").float_wave
RATE = 48000
FRAMES = 131069
STRIDE = 480
ANCHOR_FRAMES = 128
LEVEL_TOLERANCE = 2 ** -24


def pcm(values):
    return pack(f"<{len(values)}f", *values)


def float32(value):
    return unpack("<f", pack("<f", value))[0]


def position_inputs():
    # Each 128-frame sign sequence identifies a source position independently of output gain.
    symbols = shake_256(b"OSTF VST3 Sidechain WASAPI Position Fixture 1").digest(FRAMES)
    program = [(0.5 + ((symbol >> 1) & 7) / 32) * (-1 if symbol & 1 else 1) for symbol in symbols]
    detector = [((symbol >> 4) & 3) / 8 for symbol in symbols]
    return program, detector


def fixture():
    program, detector = position_inputs()
    expected = [float32(float32(sample * float32(0.35)) * (1 - key))
                for sample, key in zip(program, detector, strict=True)]
    expected_pcm = pcm(expected)
    return {"program.wav": float_wave(pcm(program), 1, RATE), "detector.wav": float_wave(pcm(detector), 1, RATE),
            "expected-left.wav": float_wave(expected_pcm, 1, RATE)}, expected_pcm


def signs(values):
    return bytes(1 if sample < 0 else 2 if sample > 0 else 0 for sample in values)


def locate_markers(capture, expected):
    frames = list(iter_unpack("<ff", capture))
    if any(not (isfinite(left) and isfinite(right)) for left, right in frames):
        raise ValueError("Loopback capture contains a non-finite sample.")
    if any(right for _, right in frames):
        raise ValueError("Expected a silent right loopback channel.")
    source = [left for (left,) in iter_unpack("<f", expected)]
    captured_signs = signs(left for left, _ in frames)
    source_signs = signs(source)
    offsets = sorted({*range(0, FRAMES - ANCHOR_FRAMES + 1, STRIDE), FRAMES - ANCHOR_FRAMES})
    matches, missing = [], []
    for start in offsets:
        signature = source_signs[start:start + ANCHOR_FRAMES]
        if source_signs.find(signature) != start or source_signs.find(signature, start + 1) >= 0:
            raise ValueError("Expected each fixture marker to identify one reference position.")
        found = captured_signs.find(signature)
        if found < 0:
            missing.append(start)
            continue
        if captured_signs.find(signature, found + 1) >= 0 or (matches and found <= matches[-1][1]):
            raise ValueError("Loopback marker position is ambiguous or out of order.")
        matches.append((start, found))
    if len(matches) < 2:
        raise ValueError("Loopback capture does not contain enough position markers.")
    pairs = {(a + i, b + i) for a, b in matches for i in range(ANCHOR_FRAMES)}
    changes = [{"referenceFrame": current[0], "captureFrame": current[1],
                "previousReferenceFrame": previous[0], "previousCaptureFrame": previous[1],
                "offsetDeltaFrames": (current[1] - current[0]) - (previous[1] - previous[0])}
               for previous, current in zip(matches, matches[1:])
               if current[1] - current[0] != previous[1] - previous[0]]
    return {"fixtureAnchors": len(offsets), "matchedAnchors": len(matches), "matchedAnchorFrames": len(pairs),
            "firstMatchedPosition": list(matches[0]), "lastMatchedPosition": list(matches[-1]),
            "missingReferenceAnchors": missing, "observedOffsetChanges": changes}, frames, source, pairs


def observed_endpoint_level(receipt, start, end):
    levels = receipt["playbackLevels"]
    rows = levels["rows"]
    if (levels["version"] != 1 or levels["unavailable"] or not rows
            or any(len(row) != 6 or row[3] is not False or row[4] != 1 or row[5] is not False
                   or not isfinite(row[2]) or row[2] != rows[0][2] for row in rows)):
        raise ValueError("Expected a constant unmuted endpoint level and unity session level.")
    packet_acquisition = [row[5] for row in receipt["packetClock"]["rows"]
                          if row[0] < end and row[0] + row[1] > start]
    if (not packet_acquisition or rows[0][1] > min(packet_acquisition)
            or rows[-1][0] < max(packet_acquisition)):
        raise ValueError("Endpoint level observations do not span the comparison window.")
    device_db = rows[0][2]
    return device_db, 10 ** (device_db / 20)


def endpoint_analysis(receipt, capture, expected):
    markers, frames, source, pairs = locate_markers(capture, expected)
    ratios = [frames[b][0] / source[a] for a, b in pairs]
    first_source, first_capture = markers["firstMatchedPosition"]
    last_capture = markers["lastMatchedPosition"][1] + ANCHOR_FRAMES
    device_db, observed_gain = observed_endpoint_level(receipt, first_capture, last_capture)
    residual = max(abs(frames[b][0] - source[a] * observed_gain) for a, b in pairs)
    full_window = None
    if first_source == 0 and not markers["observedOffsetChanges"] and len(frames) >= first_capture + FRAMES:
        errors = [abs(frames[first_capture + i][0] - sample * observed_gain) for i, sample in enumerate(source)]
        full_window = {"captureFrame": first_capture, "frames": FRAMES, "maxAbsoluteError": max(errors),
                       "framesOutsideTolerance": sum(error > LEVEL_TOLERANCE for error in errors),
                       "absoluteTolerance": LEVEL_TOLERANCE}
    return {"endpointLevelDb": device_db, "expectedLevelRatio": observed_gain,
            "observedRatioRange": [min(ratios), max(ratios)], "maxObservedLevelResidual": residual,
            **markers, "constantOffsetWindow": full_window}


def correlate_clocks(trace, receipt, markers):
    """Correlate observed positions without interpreting QPC offsets as output latency."""
    clock = receipt["packetClock"]
    frequency = trace["qpcFrequency"]
    if clock["version"] != 2 or frequency != clock["qpcFrequencyHz"]:
        raise ValueError("The processor and WASAPI acquisition must share a QPC frequency.")
    packets = clock["rows"]
    blocks = trace["blocks"]
    packet_positions = [row[0] for row in packets]
    block_positions = [row["offset"] for row in blocks]
    timestamps = [row[4] for row in packets if not row[2] & BASE.PACKETS.TIMESTAMP_ERROR]
    if not timestamps or any(right <= left for left, right in zip(timestamps, timestamps[1:])):
        raise ValueError("Expected advancing valid WASAPI packet timestamps.")
    device_advances = len({row[3] for row in packets if not row[2] & BASE.PACKETS.TIMESTAMP_ERROR}) > 1
    packet_hz = BASE.PACKETS.TICKS_PER_SECOND
    rate = receipt["sampleRateHz"]

    def marker(source, copied):
        block = blocks[bisect_right(block_positions, source) - 1]
        packet = packets[bisect_right(packet_positions, copied) - 1]
        span = copied - packet[0]
        valid = not packet[2] & BASE.PACKETS.TIMESTAMP_ERROR
        return {"referenceFrame": source, "copiedFrame": copied, "processorBlockFrame": block["offset"],
                "processorStartQpc": block["qpcStart"], "packetCopiedFrame": packet[0], "packetFlags": packet[2],
                "packetQpc100ns": packet[4] if valid else None, "packetAcquiredQpc": packet[5],
                "deviceFrame": packet[3] + span if valid and device_advances else None}

    shifts = []
    for shift in markers["observedOffsetChanges"]:
        before = marker(shift["previousReferenceFrame"], shift["previousCaptureFrame"])
        after = marker(shift["referenceFrame"], shift["captureFrame"])
        lower = bisect_right(packet_positions, before["copiedFrame"]) - 1
        upper = bisect_right(packet_positions, after["copiedFrame"])
        packet_steps = []
        for previous, current in zip(packets[lower:upper], packets[lower + 1:upper]):
            valid = not (previous[2] | current[2]) & BASE.PACKETS.TIMESTAMP_ERROR
            device_step = current[3] - previous[3] - previous[1] if valid and device_advances else None
            time_ticks = (current[4] - previous[4]) * rate - previous[1] * packet_hz if valid else None
            flags = current[2] & (BASE.PACKETS.DISCONTINUITY | BASE.PACKETS.TIMESTAMP_ERROR)
            if flags or device_step or (time_ticks is not None and abs(time_ticks) >= packet_hz):
                packet_steps.append({"copiedFrame": current[0], "flags": current[2],
                                     "devicePositionStepFrames": device_step,
                                     "packetTimeStepFrames": round(time_ticks / packet_hz, 3) if valid else None})
        first_block = bisect_right(block_positions, before["referenceFrame"]) - 1
        last_block = bisect_right(block_positions, after["referenceFrame"])
        windows = blocks[first_block:last_block]
        max_call_gap = max((current["qpcStart"] - previous["qpcStart"]
                            for previous, current in zip(windows, windows[1:])), default=0)
        shifts.append({"offsetDeltaFrames": shift["offsetDeltaFrames"], "before": before, "after": after,
                       "maxProcessorStartGapMs": round(max_call_gap * 1000 / frequency, 4),
                       "packetSteps": packet_steps})
    return {"processorQpcHz": frequency, "packetTimestampHz": packet_hz, "deviceClockAdvances": device_advances,
            "firstMarker": marker(*markers["firstMatchedPosition"]),
            "lastMarker": marker(*markers["lastMatchedPosition"]), "positionShifts": shifts}


def verify(capture, module, project, expected):
    observation_path = capture / "host-observation.json"
    observation = json.loads(BASE.PACKETS.read_bounded(observation_path, 16384))
    if (observation["sampleRateHz"], observation["frames"]) != (RATE, FRAMES):
        raise ValueError("Expected the position-marked fixture clock and extent.")
    trace_path = capture / "trace/vst3-sidechain-0.json"
    processor = BASE.TRACE["verify_window"](observation_path, module, trace_path,
                                          capture / "trace/vst3-sidechain-0.f32le", expected, software_only=False)
    trace = json.loads(BASE.PACKETS.read_bounded(trace_path, 2 * 1024 * 1024))
    identity = BASE.TRACE["PROBE"]["identity"]
    project_identity = identity(project)
    if project_identity != observation["processes"][0]["project"]:
        raise ValueError("The native project differs from the host observation.")
    receipt_path = capture / "process.json"
    receipt = json.loads(BASE.PACKETS.read_bounded(receipt_path, 3 * 1024 * 1024))
    process_path = capture / "process.f32le"
    process = BASE.compare_capture(process_path, receipt, processor, expected)
    process_markers, *_ = locate_markers(BASE.PACKETS.read_bounded(process_path, BASE.MAX_CAPTURE_BYTES), expected)
    endpoint_path = capture / "endpoint.f32le"
    endpoint = BASE.compare_capture(endpoint_path, receipt["endpoint"], processor, expected)
    landmarks = endpoint_analysis(receipt["endpoint"], BASE.PACKETS.read_bounded(endpoint_path, BASE.MAX_CAPTURE_BYTES),
                                  expected)
    full = landmarks["constantOffsetWindow"]
    endpoint_conforms = (full is not None and full["framesOutsideTolerance"] == 0
                         and not endpoint["flaggedPacketStartsInWindow"]
                         and endpoint["onsetFrame"] == full["captureFrame"]
                         and endpoint["activeExtentFrames"] == FRAMES)
    return {"format": "OSTF-Vst3SidechainMarkedWasapi-1", "scope": "digital-playback-position-and-level",
            "fixturePcmSha256": sha256(expected).hexdigest(), "processor": processor, "project": project_identity,
            "captureReceipt": identity(receipt_path), "processLoopback": process, "endpointLoopback": endpoint,
            "processMarkers": process_markers, "endpointMarkers": landmarks,
            "processClock": correlate_clocks(trace, receipt, process_markers),
            "endpointClock": correlate_clocks(trace, receipt["endpoint"], landmarks),
            "endpointConformsAtObservedLevel": endpoint_conforms,
            "processConforms": (process["leftPcmByteEqualAndRightSilent"] and not process["flaggedPacketStartsInWindow"]
                                and processor["callsExceedingBlockDuration"] == 0)}


def verify_capture(directory, module, project, inputs, expected):
    for name, content in inputs.items():
        if BASE.PACKETS.read_bounded(directory / name, len(content)) != content:
            raise ValueError(f"Fixture WAV differs: {name}.")
    return verify(directory, module, project, expected)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", action="store_true")
    mode.add_argument("--verify", nargs=2, type=Path, metavar=("TRACE_MODULE", "NATIVE_PROJECT"))
    args = parser.parse_args()
    inputs, expected = fixture()
    try:
        if args.prepare:
            args.directory.mkdir()
            for name, content in inputs.items():
                (args.directory / name).write_bytes(content)
            return 0
        result = verify_capture(args.directory, *args.verify, inputs, expected)
        print(json.dumps(result, indent=2))
        return 0 if result["processConforms"] else 1
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify the marked fixture: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
