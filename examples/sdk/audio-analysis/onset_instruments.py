# SPDX-License-Identifier: MIT
"""Compare frozen onset timing methods on equal-duration solo instrument excerpts."""
import argparse
import json
from pathlib import Path

from onset_attack import METHODS, _measure, fixed
from onset_balanced import manifest
from onset_compare import END, HOP, RATE, read_take
from onset_repeat import aggregate
from onset_timing import timing

TAKES = {
    "Solo Piano": (1, ("2302","2358")),
    "Solo Flute": (74, ("2203","2204")),
    "Solo Violin": (41, ("2191","2659")),
    "Solo Cello": (43, ("2298","2217")),
}
STARTS = (72*RATE,84*RATE)
VARIANTS = METHODS + ("advance",)


def select(takes):
    """Pin two takes per instrument without treating source labels as performer IDs."""
    ordered = []
    for instrument,(program,ids) in TAKES.items():
        for key in ids:
            found = [t for t in takes if t["id"] == key]
            if (len(found)!=1 or found[0]["instrument"]!=instrument or
                    found[0]["program"]!=program):
                raise ValueError("Missing, duplicate or mislabeled take "+key)
            ordered.append(found[0])
    for field in ("wavSha256","csvSha256"):
        if len({t[field] for t in ordered}) != len(ordered):
            raise ValueError("Duplicate recording or labels")
    return ordered


def passages(folder):
    takes = select([take for name in ("musicnet","strings","transients","balanced")
                    for take in manifest(name+".json")])
    for take in takes:
        for start in STARTS:
            samples,labels = read_take(folder,take,start=start)
            yield take,start,samples,labels


def advance(row):
    """Exploratory -10 ms control. Keep events at the left boundary in the cohort."""
    start = row["processed"][0]
    frames = row["methods"]["guarded"]["detected"]
    left = row["scored"][0]
    shifted = [f-HOP if f-HOP >= left else f for f in frames]
    if any(a >= b for a,b in zip(shifted,shifted[1:])):
        raise ValueError("Advance would merge or reorder events")
    result = timing(row["reference"],shifted,0,start=start)
    for score in result["scores"]:
        score["repeatMatches"] = sorted(set(row["repeats"]) & {r for r,_ in score["pairs"]})
    row["advanceHeld"] = [a for a,b in zip(frames,shifted) if a==b]
    row["methods"]["advance"] = result


def summary(rows):
    scores = aggregate(rows,VARIANTS)
    for i,score in enumerate(scores):
        for name in VARIANTS:
            gained = lost = 0
            for row in rows:
                old,new = ({f for f,_ in row["methods"][key]["scores"][i]["pairs"]}
                           for key in ("guarded",name))
                gained += len(new-old)
                lost += len(old-new)
            score[name].update(gainedStarts=gained,lostStarts=lost)
    return dict(detections=sum(len(r["events"]) for r in rows),
                references=sum(len(r["reference"]) for r in rows),
                held=sum(len(r["held"]) for r in rows),
                advanceHeld=sum(len(r["advanceHeld"]) for r in rows),
                scores=scores,fixed50=fixed(rows, methods=VARIANTS))


def study(folder):
    rows = _measure(folder,passages(folder))
    for row in rows:
        advance(row)
        row["fixed50"] = fixed([row], methods=VARIANTS)
    groups = {}
    for instrument,(_,ids) in TAKES.items():
        block = [r for r in rows if r["take"]["instrument"]==instrument]
        groups[instrument] = dict(
            combined=summary(block),
            byTake={key:summary([r for r in block if r["take"]["id"]==key]) for key in ids},
            byStart=[dict(start=start, **summary([r for r in block if r["processed"][0]==start]))
                     for start in STARTS])
    return dict(contract="onset-instruments/1", detector="onset-phase/1:guarded",
                sampleRateHz=RATE, channels=1, passageFrames=END, shiftFrames=HOP,
                recordings=rows, instruments=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
