# SPDX-License-Identifier: MIT
"""Adjacent ±200-cent edits on moving portions of four pinned VocalSet vowels."""
import argparse
import json
from pathlib import Path
import tempfile

from pitch_motion import audit, inspect_span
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
    try:
        audit(source, packet, dry["handoffSha256"], node)
    except ValueError as exc:
        _require(str(exc) == "untrusted-handoff", "wrong-refusal")
    else:
        raise AssertionError("accepted stale handoff")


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
