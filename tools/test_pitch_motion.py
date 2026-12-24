# SPDX-License-Identifier: MIT
"""Adjacent ±200-cent edits on moving portions of four pinned VocalSet vowels."""
import argparse
from copy import deepcopy
import json
from pathlib import Path
import tempfile

from pitch_motion import _pair, audit, inspect_span
from pitch_handoff import EXAMPLES, encode, preview
from pitch_revise_span import revise_many
from pitch_session import _require, _session, _sha

STARTS = {"f1": 437736, "f2": 152904, "m1": 191544, "m2": 52440}


def verify(source, digest, a, root, node):
    _require(_sha(source.read_bytes()) == digest, "wrong-recording")
    cut, end = a+11040, a+22080
    info, curve = root/"analysis.json", root/"curve.json"
    data = _session(source, info, regions=[[a, cut, "mono"], [cut, end, "mono"]])
    _require(data["spans"] == [[a, cut, "voiced"], [cut, end, "voiced"]], "unexpected-spans")
    curve.write_bytes(encode(dict(format="pitch-curve-v1", analysisSha256=data["analysisSha256"],
                                  points=[[a, 0], [end, 0]])))
    dry = preview(source, info, curve, root/"dry")
    result = revise_many(source, root/"dry/edit.json", dry["handoffSha256"],
                         [[a, cut, -200, "relative"], [cut, end, 200, "replace"]], root/"wet", node)
    packet = root/"wet/edit.json"
    report = audit(source, packet, result["handoffSha256"], node)
    receipt = report["receipt"]
    _require(receipt == result["receipt"] and receipt["latencyFrames"] == receipt["tailFrames"] == 0
             and report["checks"]["seamFrames"] == [a, cut, end], "timing-mismatch")
    for span, offset in zip(report["spans"], (-200, 200), strict=True):
        _require(span["status"] == "measured" and len(span["windows"]) == 4
                 and span["offsetCents"] == offset and span["sourceRangeCents"] >= 20,
                 "unmeasured-motion")
        _require(span["maxAbsErrorCents"] < 5 and span["maxStepErrorCents"] < 5, "motion-error")
        print(source.name, offset, *(round(span[k], 3) for k in
              ("sourceRangeCents", "maxAbsErrorCents", "maxStepErrorCents")), flush=True)
    reverse = revise_many(source, root/"dry/edit.json", dry["handoffSha256"],
                          [[a, cut, 200, "relative"], [cut, end, -200, "replace"]], root/"reverse", node)
    other = audit(source, root/"reverse/edit.json", reverse["handoffSha256"], node)
    _require(other["receipt"] == reverse["receipt"], "reverse-replay")
    rows = _pair(report, other)["spans"]
    _require(rows == _pair(other, report)["spans"], "order-dependent")
    for row in rows:
        _require(row["status"] == "measured" and row["pairedWindows"] == 4
                 and row["magnitudeCents"] == 200, "incomplete-pair")
        for direction in ("up", "down"):
            metrics = row[direction]
            _require(max(metrics.values()) < 5, "reverse-motion-error")
            print(source.name, row["startFrame"], direction, *metrics.values(),
                  row["maxMagnitudeGapCents"], flush=True)
    pair_guards(report, other)
    try:
        audit(source, packet, dry["handoffSha256"], node)
    except ValueError as exc:
        _require(str(exc) == "untrusted-handoff", "wrong-refusal")
    else:
        raise AssertionError("accepted stale handoff")
    return report, other


def pair_guards(report, other):
    for key, reason in (("analysisSha256", "different-analysis-or-timing"),
                        ("latencyFrames", "different-analysis-or-timing"),
                        ("offsetCents", "expected-opposite-shifts"),
                        ("startFrame", "different-source-window")):
        bad = deepcopy(other)
        span = bad["spans"][0]
        target = (span["windows"][0]["original"] if key == "startFrame" else
                  span if key == "offsetCents" else bad["receipt"])
        target[key] = "different" if key == "analysisSha256" else target[key]+1
        try:
            _pair(report, bad)
        except ValueError as exc:
            _require(str(exc) == reason, "wrong-pair-refusal")
        else:
            raise AssertionError(key)
    weak = deepcopy(other)
    weak["spans"][0]["windows"][1]["errorCents"] = None
    first, second = _pair(report, weak)["spans"]
    _require(first["status"] == "unreliable" and first["pairedWindows"] == 3
             and "up" not in first and "maxMagnitudeGapCents" not in first
             and second["status"] == "measured", "bridged-missing-window")


def guards():
    silence = bytes(2*6624)
    for end, points, status in ((6624, [[0, 0], [6624, 0]], "unreliable"),
                                (6624, [[0, 0], [3000, 1], [6624, 0]], "variable-offset"),
                                (6623, [[0, 0], [6623, 0]], "too-short")):
        row = inspect_span(silence, silence, 44100, 0, end, points)
        _require(row["status"] == status and "maxAbsErrorCents" not in row, "false-measurement")
        if status == "unreliable":
            _require(len(row["windows"]) == 2 and all(w["errorCents"] is None for w in row["windows"]),
                     "missing-windows")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    guards()
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {r["file"]: r["sourceSha256"] for r in refs}
    for singer, frame in STARTS.items():
        source = args.takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp:
            verify(source, hashes[source.name], frame, Path(tmp), args.node)
