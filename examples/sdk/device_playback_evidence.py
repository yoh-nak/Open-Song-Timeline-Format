# SPDX-License-Identifier: MIT
"""Check PCM and device-level observations for a digital playback window."""

from importlib import import_module
from math import isfinite
from struct import iter_unpack, pack

MARKED = import_module("check-vst3-sidechain-marked-wasapi")
PACKETS = MARKED.BASE.PACKETS
identity = MARKED.BASE.TRACE["PROBE"]["identity"]


def verify_output(path, receipt, expected, *, endpoint, sample_rate, tolerance, require_match=True):
    pcm = PACKETS.read_bounded(path, 8 * 1024 * 1024)
    PACKETS.inspect(receipt, pcm)
    if receipt["sampleRateHz"] != sample_rate or receipt["packetClock"]["version"] != 2:
        raise ValueError("Expected a packet-clock capture.")
    observed = [frame for frame in iter_unpack("<ff", pcm)]
    if any(not isfinite(value) for frame in observed for value in frame):
        raise ValueError("Loopback contains non-finite samples.")
    reference = list(zip(expected[::2], expected[1::2], strict=True))
    expected_start = next((i for i, frame in enumerate(reference) if any(frame)), None)
    actual_start = next((i for i, frame in enumerate(observed) if any(frame)), None)
    if expected_start is None or actual_start is None:
        raise ValueError("Expected an audible reference and loopback onset.")
    start = actual_start - expected_start
    end = start + len(reference)
    if start <= 0 or end >= len(observed) or any(any(frame) for frame in observed[end:]):
        raise ValueError("Expected a complete playback window with silent guards.")
    active_end = start + 1 + max(i for i, frame in enumerate(reference) if any(frame))
    db, gain = MARKED.observed_endpoint_level(receipt, start, active_end) if endpoint else (0.0, 1.0)
    error = max(abs(actual - wanted * gain)
                for pair, target in zip(observed[start:end], reference, strict=True)
                for actual, wanted in zip(pair, target, strict=True))
    flags = PACKETS.DISCONTINUITY | PACKETS.TIMESTAMP_ERROR
    bad = [row[0] for row in receipt["packetClock"]["rows"]
           if row[0] < active_end and row[0] + row[1] > start and row[2] & flags]
    if require_match and (error > tolerance or bad):
        raise ValueError("Digital output differs from the restored instrument audition.")
    compared = pcm[start * 8:end * 8]
    return {"comparedFrames": len(reference), "captureStartFrame": start, "outputLevelDb": db,
            "maxAbsoluteError": error, "canonicalPcmByteEqual": compared == pack(f"<{len(expected)}f", *expected),
            "pcm": identity(path), "flaggedPacketsInActiveWindow": bad}
