# SPDX-License-Identifier: MIT
"""Round-trip pitch-history-diff/1 candidates against verified vocal histories."""
import argparse
import json
from pathlib import Path
import struct
import tempfile

from pitch_history_diff import compare, curve_changed
from pitch_history import step
from pitch_handoff import encode, preview
from pitch_session import _require, _sha
from test_pitch_phrases import EXAMPLES, check


def verify(source, fixture, out, node):
    record = fixture/"2/history.json"
    raw = record.read_bytes()
    trusted = _sha(raw)
    diff = compare(source, record, trusted, 0, node)
    current = (fixture/"2/preview.wav").read_bytes()
    original = source.read_bytes()
    plan = diff["restoreCandidates"]
    _require(len(plan) == 2 and diff["cursor"] == 2, "wrong-candidates")
    for span in diff["spans"]:
        start, end = span["startFrame"], span["endFrameExclusive"]
        n = end-start
        def samples(wav):
            return struct.unpack_from(f"<{n}h", wav, 44+2*start)
        count = sum(a != b for a, b in zip(samples(original), samples(current)))
        _require(count == span["changedPcmFrames"] and bool(count) == ([start, end, 0] in plan),
                 "wrong-count")
    step("restore-many", source, record, trusted, out/"restored", plan=plan, node=node)
    _require((out/"restored/preview.wav").read_bytes() == original, "wrong-restoration")
    same = compare(source, record, trusted, 2, node)
    _require(not same["restoreCandidates"] and not any(s["curveChanged"] for s in same["spans"]),
             "self-difference")
    # A triangle strictly inside an undetected region must not become a restore request.
    gap = max((s for s in diff["spans"] if s["kind"] == "undetected"),
              key=lambda s: s["endFrameExclusive"]-s["startFrame"])
    a, b = gap["startFrame"], gap["endFrameExclusive"]
    history = json.loads(raw)
    packet = json.loads(history["versions"][0])
    curve = json.loads(packet["curve"])
    curve["points"][1:1] = [[a, 0], [(a+b)//2, 100], [b-1, 0]]
    (out/"curve.json").write_bytes(encode(curve))
    preview(source, fixture/"analysis.json", out/"curve.json", out/"dry")
    history["versions"].append((out/"dry/edit.json").read_bytes().decode())
    history["cursor"] = 3
    dry = out/"dry.json"
    dry.write_bytes(encode(history))
    result = compare(source, dry, _sha(dry.read_bytes()), 0, node)
    changed = [s for s in result["spans"] if s["curveChanged"]]
    _require(len(changed) == 1 and changed[0]["startFrame"] == a and not result["restoreCandidates"]
             and result["currentWavSha256"] == result["comparedWavSha256"], "dry-candidate")
    bad = out/"bad.wav"
    bad.write_bytes(original[:-1]+bytes([original[-1] ^ 1]))
    for src, digest, index, reason in ((source, "0"*64, 0, "untrusted-record"),
                                       (source, trusted, True, "invalid-index"),
                                       (source, trusted, 3, "invalid-index"),
                                       (bad, trusted, 0, "stale-analysis")):
        try:
            compare(src, record, digest, index, node)
        except ValueError as exc:
            _require(reason in str(exc), "unexpected-refusal")
        else:
            raise AssertionError("accepted stale or invalid input")
    _require(raw == record.read_bytes(), "changed-history")
    print(source.name, [s["changedPcmFrames"] for s in diff["spans"]], "restored, dry, self, 4 refusals",
          flush=True)


def curves():
    base = [[0, 0], [12, 4]]
    _require(not curve_changed(base, [[0, 0], [6, 2], [12, 4]], 1, 11), "redundant-knot")
    _require(curve_changed(base, [[0, 0], [6, 3], [12, 4]], 1, 11), "missed-knot")
    _require(not curve_changed([[0, 0], [12, 0]], [[0, 0], [11, 0], [12, 1]], 0, 12),
             "exclusive-end")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    curves()
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {row["file"]: row["sourceSha256"] for row in refs}
    for singer, start in (("m2", 79380), ("f1", 273420)):
        source = args.takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out:
            check(source, hashes[source.name], start, Path(tmp), args.node)
            verify(source, Path(tmp), Path(out), args.node)
