# SPDX-License-Identifier: MIT
"""Measure independent pitch edits across natural breaks in two VocalSet recordings."""
import argparse
import json
import math
from pathlib import Path
import statistics
import tempfile

from pitch_history import step
from pitch_handoff import EXAMPLES, encode, preview
from pitch_session import _session, _sha, _require
from pitch_session_demo import _pitch, _read, _verify


def check(source, digest, start, root, node):
    _require(_sha(source.read_bytes()) == digest, "wrong-recording")
    rate, x = _read(source)
    end = start + 2 * rate
    info = root/"analysis.json"
    analysis = _session(source, info, regions=[[start, end, "mono"]])
    print(source.name, analysis["spans"], flush=True)
    # Keep short voiced islands dry too. Three full measurement windows need edge clearance.
    width = 4 * math.ceil(rate / 80)
    voiced = [(a, b) for a, b, kind in analysis["spans"]
              if kind == "voiced" and b-a >= 4*width]
    _require(len(voiced) == 2 and voiced[1][0]-voiced[0][1] >= rate//4, "expected-natural-break")
    curve = root/"curve.json"
    curve.write_bytes(encode(dict(format="pitch-curve-v1", analysisSha256=analysis["analysisSha256"],
                                  points=[[start, 0], [end, 0]])))
    original = preview(source, info, curve, root/"dry")
    _require((root/"dry/preview.wav").read_bytes() == source.read_bytes(), "dry-mismatch")
    current = step("start", source, root/"dry/edit.json", original["handoffSha256"], root/"0", node=node)
    before = x
    for index, ((a, b), cents) in enumerate(zip(voiced, (-200, 200)), 1):
        dest = root/str(index)
        current = step("edit", source, root/str(index-1)/"history.json", current["historySha256"],
                       dest, node=node, plan=[[a, b, cents, "replace"]])
        receipt = current["receipt"]
        _verify(source, dest/"preview.wav", receipt, False)
        _require(receipt["latencyFrames"] == receipt["tailFrames"] == 0, "unexpected-delay")
        _, y = _read(dest/"preview.wav")
        _require(before[:a] == y[:a] and before[b:] == y[b:] and before[a:b] != y[a:b],
                 "edit-not-isolated")
        errors = []
        for j in (-1, 0, 1):
            pos = (a+b-width)//2 + j*width
            _require(a < pos and pos+width < b, "short-phrase")
            shift = 1200 * math.log2(_pitch(y, pos, width, rate) / _pitch(x, pos, width, rate))
            errors.append(round(shift-cents, 3))
        print(a, b, cents, errors, flush=True)
        _require(statistics.median(map(abs, errors)) < 10, "pitch-error")
        before = y
    restored = step("select", source, root/"2/history.json", current["historySha256"],
                    root/"restored", index=1, node=node)
    _require(restored["redoCount"] == 1, "lost-redo")
    for name in ("edit.json", "preview.wav"):
        _require((root/"restored"/name).read_bytes() == (root/"1"/name).read_bytes(), "replay-mismatch")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {row["file"]: row["sourceSha256"] for row in refs}
    for singer, start in (("m2", 79380), ("f1", 273420)):
        name = singer + "_long_straight_a.wav"
        with tempfile.TemporaryDirectory() as tmp:
            check(args.takes/name, hashes[name], start, Path(tmp), args.node)
