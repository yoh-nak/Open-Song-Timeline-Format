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


def _unchanged_edges(x, y, a, b):
    """Count consecutive identical PCM16 frames inside each end of [a,b)."""
    first = a
    while first < b and x[2*first:2*first+2] == y[2*first:2*first+2]:
        first += 1
    last = b
    while last > first and x[2*last-2:2*last] == y[2*last-2:2*last]:
        last -= 1
    return dict(leadingFrames=first-a, trailingFrames=b-last if first < b else b-a)


def _transition_steps(x, y, a, b, rate, edges):
    """Compare PCM16 first differences at each join and up to 25 ms inward."""
    first = a + edges["leadingFrames"]
    stop = b - edges["trailingFrames"]
    if first >= stop:
        return None
    _require(a < first and stop < b, "seam-mismatch")
    width = min(math.ceil(rate / 40), stop-first)

    def inspect(start, join):
        # The right-hand frame identifies each step, including the return to dry.
        def steps(pcm):
            values = struct.unpack_from(f"<{width+1}h", pcm, 2*(start-1))
            return [v-u for u, v in zip(values, values[1:])]

        dry, wet = steps(x), steps(y)
        gains = [abs(v)-abs(u) for u, v in zip(dry, wet)]
        peak = max(0, max(gains))
        return dict(joinFrame=join, stepStartFrame=start, stepCount=width,
                    joinDelta=wet[join-start]-dry[join-start],
                    sourcePeak=max(map(abs, dry)), renderedPeak=max(map(abs, wet)),
                    maxIncrease=peak, maxIncreaseFrame=start+gains.index(peak) if peak else None)

    return dict(leading=inspect(first, first), trailing=inspect(stop-width+1, stop))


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
        spans = []
        for a, b, kind in receipt["spans"]:
            if kind == "voiced":
                span = inspect_span(x, y, rate, a, b, points)
                span["unchangedEdges"] = _unchanged_edges(x, y, a, b)
                span["transitionSteps"] = _transition_steps(x, y, a, b, rate, span["unchangedEdges"])
            else:
                span = dict(startFrame=a, endFrameExclusive=b, status=kind, windows=[],
                            dryFrames=b-a)
            spans.append(span)
        return dict(format="pitch-motion/1", handoffSha256=trusted, receipt=receipt,
                    checks=checks, spans=spans)


def _pair(left, right):
    # Only consume freshly audited reports. A curve and its WAV are expected to differ.
    a, b = left["receipt"], right["receipt"]
    _require(all(a[k] == b[k] for k in ("source", "analysisSha256", "spans", "startFrame",
             "endFrameExclusive", "sampleRateHz", "outputFrames", "latencyFrames", "tailFrames"))
             and left["checks"] == right["checks"], "different-analysis-or-timing")
    rows = []
    for x, y in zip(left["spans"], right["spans"], strict=True):
        row = dict(startFrame=x["startFrame"], endFrameExclusive=x["endFrameExclusive"])
        if not x["windows"] or not y["windows"]:
            if "dryFrames" in x:
                row["dryFrames"] = x["dryFrames"]
            rows.append(dict(row, status="excluded", reasons=[x["status"], y["status"]]))
            continue
        _require(x["offsetCents"] == -y["offsetCents"] != 0, "expected-opposite-shifts")
        up, down = (x, y) if x["offsetCents"] > 0 else (y, x)
        row["unchangedEdges"] = dict(up=up["unchangedEdges"], down=down["unchangedEdges"])
        row["transitionSteps"] = dict(up=up["transitionSteps"], down=down["transitionSteps"])
        windows = []
        for u, d in zip(up["windows"], down["windows"], strict=True):
            _require(u["original"] == d["original"], "different-source-window")
            windows.append(dict(startFrame=u["original"]["startFrame"],
                                upErrorCents=u["errorCents"], downErrorCents=d["errorCents"]))
        valid = sum(w["upErrorCents"] is not None and w["downErrorCents"] is not None
                    for w in windows)
        row.update(windows=windows, pairedWindows=valid, magnitudeCents=up["offsetCents"])
        if valid != len(windows):
            rows.append(dict(row, status="unreliable"))
            continue
        for key, span in (("up", up), ("down", down)):
            row[key] = {k: span[k] for k in ("maxAbsErrorCents", "maxStepErrorCents")}
        gap = max(abs(abs(w["upErrorCents"])-abs(w["downErrorCents"])) for w in windows)
        rows.append(dict(row, status="measured", maxMagnitudeGapCents=gap))
    return dict(format="pitch-motion-pair/1", handoffSha256=[left["handoffSha256"],
                right["handoffSha256"]], source=a["source"], analysisSha256=a["analysisSha256"],
                checks=left["checks"], latencyFrames=a["latencyFrames"], tailFrames=a["tailFrames"],
                spans=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("trusted", help="handoffSha256 retained at preview")
    parser.add_argument("--node", default="node")
    parser.add_argument("--native", type=Path)
    parser.add_argument("--opposite", nargs=2, metavar=("HANDOFF", "SHA256"),
                        help="compare opposite shifts on the same source windows")
    try:
        args = parser.parse_args()
        report = audit(args.source, args.handoff, args.trusted, args.node, args.native)
        if args.opposite:
            other, digest = args.opposite
            report = _pair(report, audit(args.source, Path(other), digest, args.node, args.native))
        print(json.dumps(report, allow_nan=False, indent=2))
    except (ValueError, TypeError, KeyError, OSError, RecursionError, subprocess.TimeoutExpired) as exc:
        parser.exit(2, f"pitch motion: {exc}\n")
