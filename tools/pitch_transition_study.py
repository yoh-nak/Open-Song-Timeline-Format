# SPDX-License-Identifier: MIT
"""Study a short residual fade at verified pitch joins without changing saved renders."""
import argparse
import contextlib
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from pitch_edge_study import EDGE, GUARD, RATE, energy, peak
from pitch_session import _require
from test_pitch_edges import CASES, EXAMPLES, check

FADE = round(RATE / 1000)


def probe(source, edited):
    # Index 0 is dry. Index 1 is the first changed sample going inward at either end.
    _require(len(source) == len(edited) == GUARD+1 and source[0] == edited[0]
             and source[1] != edited[1], "invalid-transition")
    candidate = list(edited)
    for i in range(1, FADE+1):
        mix = (1-math.cos(math.pi*i/(FADE+1)))/2
        candidate[i] = round(source[i]+mix*(edited[i]-source[i]))

    def metrics(samples):
        first = next((i for i in range(1, GUARD+1) if samples[i] != source[i]), None)
        increase = max(abs(samples[i]-samples[i-1])-abs(source[i]-source[i-1])
                       for i in range(1, GUARD+1))
        return dict(first=first, join=abs(samples[first]-source[first]) if first else None,
                    peak=peak(samples, GUARD), increase=max(0, increase))

    before, after = metrics(edited), metrics(candidate)
    old, new = energy(edited), energy(candidate)
    db = 10*math.log10(new/old) if old and new else None
    use = (after["join"] is not None and after["join"] < before["join"]
           and after["peak"] <= before["peak"] and after["increase"] <= before["increase"]
           and db is not None and abs(db) <= 0.25)
    return (candidate if use else edited), dict(before=before, candidate=after, use=use, deltaDb=db)


def render_candidate(root, pair, direction, cents):
    def read(path):
        return struct.unpack("<88200h", path.read_bytes()[44:])

    source = read(root/"clip.wav")
    edited = read(root/str(cents)/"preview.wav")
    output = list(edited)
    rows = []
    for span in pair["spans"]:
        if "dryFrames" in span:
            continue
        for side, step in span["transitionSteps"][direction].items():
            sign = 1 if side == "leading" else -1
            anchor = step["joinFrame"] - int(sign == 1)
            indices = range(anchor, anchor+sign*(GUARD+1), sign)
            _require(span["startFrame"] <= min(indices) and max(indices) < span["endFrameExclusive"],
                     "short-context")
            trial, row = probe(*([v[i] for i in indices] for v in (source, edited)))
            _require(row["before"]["join"] == abs(step["joinDelta"])
                     and row["before"]["peak"] == step["renderedPeak"]
                     and row["before"]["increase"] == step["maxIncrease"], "wrong-window")
            for i, value in zip(indices, trial):
                output[i] = value
            rows.append(dict(row, side=side, joinFrame=step["joinFrame"]))
    for span in pair["spans"]:
        a, b = span["startFrame"], span["endFrameExclusive"]
        if "dryFrames" in span:
            _require(tuple(output[a:b]) == source[a:b], "changed-break")
        for window in span.get("windows", []):
            i = window["startFrame"]
            _require(tuple(output[i:i+2208]) == edited[i:i+2208], "changed-pitch-window")
        _require(output[a] == source[a] and output[b-1] == source[b-1], "changed-seam")
    return rows, struct.pack(f"<{len(output)}h", *output)


def compare(root, pair, direction, cents):
    return render_candidate(root, pair, direction, cents)[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--node", default="node")
    args = parser.parse_args()
    refs = json.loads((EXAMPLES/"pitch_listen.json").read_bytes())["results"]
    hashes = {r["file"]: r["sourceSha256"] for r in refs}
    results = {}
    for singer, start, left, right, kind in CASES:
        source = args.takes/(singer+"_long_straight_a.wav")
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(sys.stderr):
            root = Path(tmp)
            pair = check(source, hashes[source.name], start, left, right, kind, root, args.node)
            for direction, cents in (("up", 200), ("down", -200)):
                results[singer+"/"+direction] = compare(root, pair, direction, cents)
    print(json.dumps(results, indent=2, allow_nan=False))
