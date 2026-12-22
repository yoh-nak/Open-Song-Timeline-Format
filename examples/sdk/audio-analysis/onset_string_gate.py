# SPDX-License-Identifier: MIT
"""Compare skipping weak string peaks with no additions and a fixed top five."""
import argparse
import json
from pathlib import Path

from onset_balanced import manifest
from onset_compare import END, FIRST, HOP, LAST, RATE, read_take
from onset_harmonics import annotations
from onset_instruments import TAKES
from onset_repeat import decide
from onset_string_spacing import DISTANCES, select
from onset_strings import INSTRUMENTS, STARTS
from onset_timing import timing

LIMIT = 5
GAP = 5*HOP
HEIGHT = 0.90
REBOUND = 1.5
METHODS = ("none", "fixed", "height", "rebound", "both")
TAILS = {"2191":0, "2659":1, "2298":4, "2217":7}


def passages(folder):
    takes = manifest("musicnet.json")+manifest("strings.json")
    for instrument in INSTRUMENTS:
        program,keys = TAKES[instrument]
        for key in keys:
            take, = [t for t in takes if t["id"] == key]
            if take["instrument"] != instrument or take["program"] != program:
                raise ValueError("Unexpected instrument")
            for block in (0,6,7,*range(8,8+TAILS[key])):
                start = block*END
                if any(abs(start-prior)<END for prior in STARTS):
                    raise ValueError("Overlap with spacing comparison")
                samples,labels = read_take(folder,take,start=start)
                yield take,start,samples,labels


def proposals(peaks, start):
    """Inspect only the original five flux picks. Never fill a declined slot."""
    base,pools = select(peaks,start)
    top = pools[DISTANCES.index(GAP)][:LIMIT]
    for item in top:
        item["passesHeight"] = item["height"] >= HEIGHT
        item["passesRebound"] = item["rebound"] >= REBOUND
        item["confidence"] = None
    added = dict(none=[], fixed=[p["position"] for p in top],
                 height=[p["position"] for p in top if p["passesHeight"]],
                 rebound=[p["position"] for p in top if p["passesRebound"]],
                 both=[p["position"] for p in top if p["passesHeight"] and p["passesRebound"]])
    return base,top,added


def evaluate(take,start,labels,peaks,repeats):
    base,top,added = proposals(peaks,start)
    methods = {}
    for name,extra in added.items():
        result = timing(labels,sorted(base+extra),0,start=start)
        for score in result["scores"]:
            score["repeatMatches"] = sorted(set(repeats) & {ref for ref,_ in score["pairs"]})
        methods[name] = dict(added=extra,**result)
    return dict(take=take, processed=[start,start+END], scored=[start+FIRST,start+LAST],
                group="tail" if start >= 8*END else "balanced", candidates=top,
                reference=labels, repeats=repeats, methods=methods)


def summarize(rows):
    scores = []
    for i,tol in enumerate((2*HOP,5*HOP)):
        methods = {}
        for name in METHODS:
            tp = fp = matches = gained = lost = added = skipped = 0
            for row in rows:
                method = row["methods"][name]
                added += len(method["added"])
                skipped += not method["added"]
                score = method["scores"][i]
                tp += score["tp"]
                fp += score["fp"]
                old = set(row["methods"]["none"]["scores"][i]["repeatMatches"])
                new = set(score["repeatMatches"])
                gained += len(new-old)
                lost += len(old-new)
                matches += len(new)
            methods[name] = dict(tp=tp,fp=fp,added=added,noAdditionPassages=skipped,
                                 matches=matches,gained=gained,lost=lost)
        scores.append(dict(toleranceFrames=tol,methods=methods))
    return dict(passages=len(rows),repeats=sum(len(r["repeats"]) for r in rows),scores=scores)


def study(folder):
    rows = []
    for take,start,samples,labels in passages(folder):
        rows.append(evaluate(take,start,labels,decide(samples,start),annotations(folder,take,start)))
    return dict(contract="onset-string-gate/1",detector="onset-strings/1",sampleRateHz=RATE,
                channels=1,shiftFrames=-HOP,gapFrames=GAP,limit=LIMIT,minHeight=HEIGHT,
                minRebound=REBOUND,recordings=rows,overall=summarize(rows),
                groups={g:summarize([r for r in rows if r["group"]==g]) for g in ("balanced","tail")},
                byTake={k:summarize([r for r in rows if r["take"]["id"]==k]) for k in TAILS})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    result = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(result,out,allow_nan=False,indent=2)
        out.write("\n")
