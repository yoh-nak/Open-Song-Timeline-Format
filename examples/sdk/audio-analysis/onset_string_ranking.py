# SPDX-License-Identifier: MIT
"""Compare string onset rankings at identical per-passage addition counts."""
import argparse
import json
import math
from pathlib import Path

from onset_compare import END, FIRST, HOP, LAST, RATE
from onset_harmonics import annotations
from onset_repeat import decide
from onset_strings import passages
from onset_timing import timing

BUDGETS = (1, 3, 5)
RANKINGS = ("height", "flux", "rebound", "rankSum")


def _pool(peaks, start):
    base, weak = [], []
    left = start + FIRST
    seen = set()
    for p in peaks:
        if p["stage"] not in ("kept", "below-threshold"):
            continue
        frame = p["frame"]
        if type(frame) is not int or not left <= frame < start + LAST:
            raise ValueError("Invalid peak position")
        pos = frame-HOP if frame-HOP >= left else frame
        if pos in seen:
            raise ValueError("Duplicate shifted peak")
        seen.add(pos)
        if p["stage"] == "kept":
            base.append(pos)
            continue
        dip = p["dip"]
        values = (p["relativeHeight"], p["flux"], dip["after"], dip["minimum"])
        if any(not math.isfinite(x) or x < 0 for x in values):
            raise ValueError("Invalid ranking evidence")
        weak.append(dict(frame=frame, position=pos, height=p["relativeHeight"], flux=p["flux"],
                         rebound=dip["after"]/max(dip["minimum"], 1e-6), rankSum=0))
    return sorted(base), weak


def rank(peaks, start):
    """Rank below-threshold peaks without annotations or changes to kept events."""
    base, weak = _pool(peaks, start)
    for key in RANKINGS[:-1]:
        for i, item in enumerate(sorted(weak, key=lambda e: (-e[key], e["position"]))):
            item["rankSum"] += i
    ordered = {}
    for key in RANKINGS:
        sign = 1 if key == "rankSum" else -1
        ordered[key] = sorted(weak, key=lambda e: (sign*e[key], e["position"]))[:max(BUDGETS)]
    return base, len(weak), ordered


def evaluate(take, start, labels, peaks, repeats):
    base, count, ordered = rank(peaks, start)
    def score(frames):
        result = timing(labels, sorted(frames), 0, start=start)
        for s in result["scores"]:
            s["repeatMatches"] = sorted(set(repeats) & {ref for ref,_ in s["pairs"]})
        return result

    trials = []
    for budget in BUDGETS:
        methods = {}
        for key, items in ordered.items():
            additions = [e["position"] for e in items[:budget]]
            methods[key] = dict(added=additions, **score(base+additions))
        trials.append(dict(budget=budget, added=min(count,budget), methods=methods))
    return dict(take=take, processed=[start,start+END], scored=[start+FIRST,start+LAST],
                reference=labels, repeats=repeats, candidates=count, top=ordered,
                baseline=score(base), trials=trials)


def summarize(rows):
    totals = []
    for j,budget in enumerate(BUDGETS):
        scores = []
        for i,tolerance in enumerate((2*HOP,5*HOP)):
            methods = {}
            for key in RANKINGS:
                tp = fp = gained = lost = 0
                for row in rows:
                    old = row["baseline"]["scores"][i]
                    new = row["trials"][j]["methods"][key]["scores"][i]
                    tp += new["tp"]-old["tp"]
                    fp += new["fp"]-old["fp"]
                    a,b = set(old["repeatMatches"]),set(new["repeatMatches"])
                    gained += len(b-a)
                    lost += len(a-b)
                methods[key] = dict(extraMatches=tp, extraFp=fp, repeatsGained=gained,
                                    repeatsLost=lost)
            original = [row["baseline"]["scores"][i] for row in rows]
            scores.append(dict(toleranceFrames=tolerance, baselineTp=sum(s["tp"] for s in original),
                               baselineFp=sum(s["fp"] for s in original),
                               baselineRepeats=sum(len(s["repeatMatches"]) for s in original),
                               methods=methods))
        totals.append(dict(budget=budget, added=sum(r["trials"][j]["added"] for r in rows),
                           scores=scores))
    return totals


def study(folder):
    rows = []
    for take,start,samples,labels in passages(folder):
        peaks = decide(samples,start)
        rows.append(evaluate(take,start,labels,peaks,annotations(folder,take,start)))
    return dict(contract="onset-string-ranking/1", detector="onset-strings/1", sampleRateHz=RATE,
                channels=1, shiftFrames=-HOP, recordings=rows, overall=summarize(rows),
                byTake={key:summarize([r for r in rows if r["take"]["id"]==key])
                        for key in sorted({r["take"]["id"] for r in rows})})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
