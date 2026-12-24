# SPDX-License-Identifier: MIT
"""Measure pitch motion inside constant-offset voiced spans of a verified handoff."""
import argparse
import json
import math
import struct
from pathlib import Path
import subprocess
import tempfile

from pitch_handoff import reopen
from pitch_history_diff import _value
from pitch_session import _document, _json, _require, _sha
from portable_dsp_analysis import analyze_pcm_window


def measure(samples, start, width, rate):
    pcm = struct.unpack_from(f"<{width}h", samples, 2*start)
    return analyze_pcm_window([x/32768 for x in pcm],
                              sample_rate_hz=rate, start_frame=start)


def inspect_span(x, y, rate, start, end, points):
    width = 4 * math.ceil(rate / 80)
    row = dict(startFrame=start, endFrameExclusive=end, windows=[])
    cents = _value(points, start)
    if _value(points, end-1) != cents or any(v != cents for f, v in points if start < f < end):
        return dict(row, status="variable-offset")
    if end-start < 3*width:
        return dict(row, status="too-short")
    row["offsetCents"] = float(cents)
    # Center non-overlapping windows with at least half a window of clearance on both sides.
    count = (end-start)//width - 1
    left = start + (end-start-count*width)//2
    for i in range(left, left+count*width, width):
        dry, wet = (measure(samples, i, width, rate) for samples in (x, y))
        reliable = all(m["pitchHz"] is not None and m["periodicity"] >= .95 for m in (dry, wet))
        error = 1200*math.log2(wet["pitchHz"]/dry["pitchHz"])-float(cents) if reliable else None
        row["windows"].append(dict(original=dry, rendered=wet, errorCents=error))
    errors = [w["errorCents"] for w in row["windows"]]
    if None in errors:
        return dict(row, status="unreliable")
    hz = [w["original"]["pitchHz"] for w in row["windows"]]
    return dict(row, status="measured", sourceRangeCents=1200*math.log2(max(hz)/min(hz)),
                maxAbsErrorCents=max(map(abs, errors)),
                maxStepErrorCents=max(abs(b-a) for a, b in zip(errors, errors[1:])))


def audit(source, handoff, trusted, node="node", native=None):
    packet = _document(handoff)
    _require(_sha(packet) == trusted, "untrusted-handoff")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        wav, record, output = root/"source.wav", root/"edit.json", root/"checked.wav"
        with source.open("rb") as stream:
            raw = stream.read(64*1024*1024+1)
        _require(len(raw) <= 64*1024*1024, "unsupported-size")
        wav.write_bytes(raw)
        record.write_bytes(packet)
        receipt = reopen(wav, record, trusted, node, target=output, native=native)
        # The verified renderer requires canonical mono PCM16. Decode only measured windows.
        x, y = memoryview(raw)[44:], memoryview(output.read_bytes())[44:]
        rate = receipt["sampleRateHz"]
        lo, hi = 2*receipt["startFrame"], 2*receipt["endFrameExclusive"]
        _require(len(x) == len(y) and x[:lo] == y[:lo] and x[hi:] == y[hi:], "exterior-mismatch")
        edges = set()
        for a, b, kind in receipt["spans"]:
            if kind != "voiced":
                _require(x[2*a:2*b] == y[2*a:2*b], "dry-mismatch")
            edges.update((a, b))
        for frame in edges:
            i = 2*frame
            _require(x[max(0, i-2):i+2] == y[max(0, i-2):i+2], "seam-mismatch")
        checks = dict(frames=len(y)//2, exteriorEqual=True, seamFrames=sorted(edges))
        points = _json(_json(packet)["curve"])["points"]
        spans = [inspect_span(x, y, rate, a, b, points) if kind == "voiced" else
                 dict(startFrame=a, endFrameExclusive=b, status=kind, windows=[])
                 for a, b, kind in receipt["spans"]]
        return dict(format="pitch-motion/1", handoffSha256=trusted, receipt=receipt,
                    checks=checks, spans=spans)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("trusted", help="handoffSha256 retained at preview")
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=Path)
    try:
        print(json.dumps(audit(**vars(parser.parse_args())), allow_nan=False, indent=2))
    except (ValueError, TypeError, KeyError, OSError, RecursionError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"pitch motion: {exc}\n")
