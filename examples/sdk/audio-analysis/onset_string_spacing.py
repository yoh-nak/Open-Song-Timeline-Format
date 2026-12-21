# SPDX-License-Identifier: MIT
"""Compare exclusion distances from retained string onsets at equal addition counts."""
import argparse
import json
from pathlib import Path

from onset_compare import END, FIRST, HOP, LAST, RATE
from onset_harmonics import annotations
from onset_repeat import decide
from onset_string_ranking import BUDGETS, _pool
from onset_strings import passages
from onset_timing import timing

DISTANCES = (0, 5*HOP, 9*HOP)


def select(peaks, start):
    """Filter only by distance from retained events, never from other additions."""
    base, weak = _pool(peaks, start)
    for p in weak:
        p["distanceFrames"] = min((abs(p["position"]-f) for f in base), default=None)
    weak.sort(key=lambda p: (-p["flux"], p["position"]))
    pools = [[p for p in weak if p["distanceFrames"] is None or p["distanceFrames"] >= gap]
             for gap in DISTANCES]
    return base, pools


def evaluate(take, start, labels, peaks, repeats):
    base, pools = select(peaks, start)

    def measure(frames):
        result = timing(labels, sorted(frames), 0, start=start)
        for score in result["scores"]:
            score["repeatMatches"] = sorted(set(repeats) & {f for f,_ in score["pairs"]})
        return result

    trials = []
    for budget in BUDGETS:
        count = min(budget, *(len(pool) for pool in pools))
        methods = []
        for gap,pool in zip(DISTANCES,pools):
            added = pool[:count]
            result = measure(base+[p["position"] for p in added])
            methods.append(dict(gapFrames=gap, eligible=len(pool), added=added, **result))
        trials.append(dict(budget=budget, count=count, methods=methods))
    return dict(take=take, processed=[start,start+END], scored=[start+FIRST,start+LAST],
                reference=labels, repeats=repeats, baseline=measure(base), trials=trials)


def summarize(rows):
    totals = []
    for j,budget in enumerate(BUDGETS):
        trials = [r["trials"][j] for r in rows]
        scores = []
        for i,tolerance in enumerate((2*HOP,5*HOP)):
            methods = []
            for k,gap in enumerate(DISTANCES):
                tp = fp = gains = losses = replaced = 0
                for row,trial in zip(rows,trials):
                    control,filtered = trial["methods"][0],trial["methods"][k]
                    before,after = control["scores"][i],filtered["scores"][i]
                    tp += after["tp"]
                    fp += after["fp"]
                    old,new = set(before["repeatMatches"]),set(after["repeatMatches"])
                    gains += len(new-old)
                    losses += len(old-new)
                    replaced += len(set(control["detected"])-set(filtered["detected"]))
                methods.append(dict(gapFrames=gap, tp=tp, fp=fp, replaced=replaced,
                                    repeatsGainedVsZero=gains, repeatsLostVsZero=losses,
                                    repeatsMatched=sum(len(t["methods"][k]["scores"][i]["repeatMatches"])
                                                       for t in trials)))
            scores.append(dict(toleranceFrames=tolerance, methods=methods))
        totals.append(dict(budget=budget, added=sum(t["count"] for t in trials),
                           shortPassages=sum(t["count"]<budget for t in trials), scores=scores))
    return totals


def study(folder):
    rows = []
    for take,start,samples,labels in passages(folder):
        peaks = decide(samples,start)
        rows.append(evaluate(take,start,labels,peaks,annotations(folder,take,start)))
    return dict(contract="onset-string-spacing/1", detector="onset-strings/1", sampleRateHz=RATE,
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
