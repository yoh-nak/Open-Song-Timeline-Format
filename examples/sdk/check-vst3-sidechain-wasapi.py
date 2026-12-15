# SPDX-License-Identifier: MIT
"""Compare a device-backed VST3 processor trace with WASAPI loopback PCM."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from runpy import run_path
from struct import iter_unpack, unpack_from

HERE = Path(__file__).resolve().parent
TRACE = run_path(str(HERE / "check-vst3-sidechain-callback-trace.py"))
PACKETS = import_module("check-wasapi-packet-clock")
MAX_CAPTURE_BYTES = 8 * 1024 * 1024


def compare_capture(path, receipt, processor, expected):
    pcm = PACKETS.read_bounded(path, MAX_CAPTURE_BYTES)
    if (receipt["processId"] != processor["processId"]
            or receipt["sampleRateHz"] != processor["sampleRateHz"]):
        raise ValueError("The WASAPI process or sample rate differs from the processor trace.")
    PACKETS.inspect(receipt, pcm)
    if (unpack_from("<f", expected)[0] == 0 or unpack_from("<f", expected, len(expected) - 4)[0] == 0
            or receipt["packetClock"]["version"] != 2):
        raise ValueError("Expected nonzero fixture edges and packet-clock acquisition data.")
    onset = last = None
    for frame, (left, right) in enumerate(iter_unpack("<ff", pcm)):
        if not (isfinite(left) and isfinite(right)):
            raise ValueError("WASAPI loopback contains a non-finite sample.")
        if left or right:
            if onset is None:
                onset = frame
            last = frame
    if onset is None:
        raise ValueError("WASAPI loopback contains no fixture onset.")

    end = onset + processor["matchedFrames"]
    if onset == 0 or end >= receipt["frames"]:
        raise ValueError("Expected capture preroll and a postroll after the fixture window.")
    bad_flags = PACKETS.DISCONTINUITY | PACKETS.TIMESTAMP_ERROR
    damaged_packets = [row[0] for row in receipt["packetClock"]["rows"]
                       if row[0] < end and row[0] + row[1] > onset and row[2] & bad_flags]
    active = pcm[onset * 8:end * 8]
    first_difference = None
    max_error = 0.0
    right_active = 0
    for frame, (actual, right) in enumerate(iter_unpack("<ff", active)):
        index = frame * 4
        if active[frame * 8:frame * 8 + 4] != expected[index:index + 4] or right:
            if first_difference is None:
                first_difference = frame
        right_active += bool(right)
        max_error = max(max_error, abs(actual - unpack_from("<f", expected, index)[0]))
    exact = first_difference is None and last == end - 1
    return {"pcm": TRACE["PROBE"]["identity"](path), "capturedFrames": receipt["frames"],
            "onsetFrame": onset, "activeExtentFrames": last - onset + 1,
            "comparedFrames": processor["matchedFrames"], "leftPcmByteEqualAndRightSilent": exact,
            "firstDifferentFrame": first_difference, "maxLeftAbsoluteError": max_error,
            "nonSilentRightFrames": right_active, "packetCount": receipt["packets"],
            "discontinuities": receipt["discontinuities"], "timestampErrors": receipt["timestampErrors"],
            "flaggedPacketStartsInWindow": damaged_packets}


def verify(capture, evidence, module, project):
    observation = capture / "host-observation.json"
    processor_pcm = capture / "trace/vst3-sidechain-0.f32le"
    processor = TRACE["verify"](evidence, observation, module,
                                capture / "trace/vst3-sidechain-0.json", processor_pcm, software_only=False)
    host = json.loads(PACKETS.read_bounded(observation, 16384))
    project_identity = TRACE["PROBE"]["identity"](project)
    if project_identity != host["processes"][0]["project"]:
        raise ValueError("The native project differs from the host observation.")
    capture_receipt = capture / "process.json"
    loopback = json.loads(PACKETS.read_bounded(capture_receipt, 3 * 1024 * 1024))
    expected = PACKETS.read_bounded(processor_pcm, TRACE["FRAME_LIMIT"] * 4)[:processor["matchedFrames"] * 4]
    process = compare_capture(capture / "process.f32le", loopback, processor, expected)
    endpoint = (compare_capture(capture / "endpoint.f32le", loopback["endpoint"], processor, expected)
                if "endpoint" in loopback else None)
    return {"format": "OSTF-Vst3SidechainWasapiComparison-1",
            "scope": "device-backed-vst3-processor-and-digital-loopback",
            "processor": processor, "project": project_identity, "host": host["host"],
            "loopbackReceipt": TRACE["PROBE"]["identity"](capture_receipt),
            "processLoopback": process, "endpointLoopback": endpoint,
            "processConforms": (process["leftPcmByteEqualAndRightSilent"]
                                and not process["flaggedPacketStartsInWindow"]
                                and processor["callsExceedingBlockDuration"] == 0)}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("capture", "evidence", "module", "project"):
        parser.add_argument(name, type=Path)
    try:
        result = verify(**vars(parser.parse_args()))
        print(json.dumps(result, indent=2))
    except (KeyError, OSError, TypeError, ValueError) as error:
        parser.exit(1, f"Could not verify VST3 WASAPI capture: {error}\n")
    return 0 if result["processConforms"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
