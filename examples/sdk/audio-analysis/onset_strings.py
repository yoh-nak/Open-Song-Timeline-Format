# SPDX-License-Identifier: MIT
"""Replay the fixed 10 ms advance on separate solo string passages."""
import argparse
import json
from pathlib import Path

from onset_attack import _measure, fixed
from onset_balanced import manifest
from onset_compare import END, HOP, RATE, read_take
from onset_instruments import STARTS as PREVIOUS, TAKES, advance, select
from onset_repeat import aggregate
from onset_shift import audit, summarize

INSTRUMENTS = ("Solo Violin", "Solo Cello")
STARTS = tuple(i*END for i in range(1,6))
METHODS = ("guarded","advance")


def passages(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    for take in takes:
        if take["instrument"] not in INSTRUMENTS:
            continue
        for start in STARTS:
            if any(abs(start-prior)<END for prior in (0,*PREVIOUS)):
                raise ValueError("Overlapping evaluation interval")
            samples,labels = read_take(folder,take,start=start)
            yield take,start,samples,labels


def changes(row, index):
    """Keep both the original and replacement event identities in the source clock."""
    result = audit(row,index,method="advance")
    for item in result["starts"]:
        ref = item["reference"]
        for key in ("original","shiftedOriginal","matchedAfter"):
            value = item[key]
            item[key+"ErrorFrames"] = value-ref if value is not None else None
        if item["status"] == "lost":
            item["lossReason"] = "outside-tolerance" if item["outside"] else "competing-start"
    return result


def totals(rows):
    scores = aggregate(rows,METHODS)
    for i,score in enumerate(scores):
        score["changes"] = summarize(rows,i)
    return dict(scores=scores, fixed50=fixed(rows,methods=METHODS),
                held=sum(len(r["advanceHeld"]) for r in rows),
                detections=sum(len(r["events"]) for r in rows))


def study(folder):
    rows = _measure(folder,passages(folder))
    for row in rows:
        advance(row)
        row["methods"] = {k:row["methods"][k] for k in METHODS}
        row["fixed50"] = fixed([row],methods=METHODS)
        row["shiftAudit"] = [changes(row,i) for i in range(2)]
    groups = {}
    for name in INSTRUMENTS:
        block = [r for r in rows if r["take"]["instrument"]==name]
        groups[name] = dict(combined=totals(block), byTake={
            key:totals([r for r in block if r["take"]["id"]==key]) for key in TAKES[name][1]})
    return dict(contract="onset-strings/1", detector="onset-phase/1:guarded", sampleRateHz=RATE,
                channels=1, shiftFrames=-HOP, passageFrames=END, recordings=rows,
                instruments=groups, overall=totals(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
