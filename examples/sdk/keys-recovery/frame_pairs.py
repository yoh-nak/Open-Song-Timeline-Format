"""Compare adjacent fill/wait trials only at verified device positions."""
from collections import Counter
import csv
from pathlib import Path
from statistics import median
import sys

import early

FIELDS = early.FIELDS + "target origin device confirmed".split()


def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != FIELDS:
            raise ValueError("unexpected frame-pair header")
        rows = []
        for i, line in enumerate(reader):
            if len(line) != len(FIELDS):
                raise ValueError("wrong column count")
            r = {k: v if k == "policy" else int(v) for k, v in zip(FIELDS, line)}
            if (r["target"] != (480, 960)[(i//8+i//2) % 2]
                    or not r["origin"]+r["target"] <= r["device"] <= r["confirmed"]):
                raise ValueError(f"invalid device readings at trial {i+1}")
            rows.append(r)
    return early.validate(rows, frame_pairs=True)


def classify(wait, fill):
    pair = (wait, fill)
    if any(r["device"]-r["origin"] > r["target"] for r in pair):
        return "overshoot"
    if any(r["confirmed"] != r["device"] for r in pair):
        return "moved"
    if wait["padding"] != fill["padding"]:
        return "padding"
    if wait["resume"] != fill["resume"]:
        return "resume"
    if not wait["padding"] or wait["padding"] == wait["capacity"]:
        return "empty_or_full"
    return "matched"


def pairs(rows):
    for i in range(0, len(rows), 2):
        a, b = rows[i:i+2]
        wait, fill = (a, b) if a["policy"] == "wait" else (b, a)
        yield classify(wait, fill), wait, fill


def report(paths):
    rows = [r for path in paths for r in load(path)]
    if not rows:
        raise ValueError("no complete runs")
    print("stereo frames", sum(72000-r["resume"] for r in rows))
    print("all pairs", Counter(reason for reason, _, _ in pairs(rows)))
    for cap in sorted({r["capacity"] for r in rows}):
        for target in (480, 960):
            group = [r for r in rows if r["capacity"] == cap and r["target"] == target]
            matched = [(w, f) for reason, w, f in pairs(group) if reason == "matched"]
            print(cap, target, "matched", len(matched), "of", len(group)//2)
            if matched:
                delta = [f["release_ns"]-w["release_ns"] for w, f in matched]
                print("fill minus wait median us", median(delta)/1000,
                      "fill faster", sum(d < 0 for d in delta),
                      "first empty wait/fill", *(sum(not p[i]["first_padding"] for p in matched)
                                                 for i in (0, 1)))


if __name__ == "__main__":
    report(sys.argv[1:] or sorted(Path(__file__).parent.glob("paired-?.tsv")))
