# SPDX-License-Identifier: MIT
"""Trace repeated string starts and replay one rejected peak class at a time."""
import argparse
from collections import Counter
import json
from pathlib import Path

from onset_compare import END, FIRST, HOP, LAST, RATE
from onset_harmonics import annotations
from onset_repeat import aggregate, decide
from onset_strings import passages
from onset_timing import timing

STAGES = ("below-threshold", "spacing", "persistence", "harmonics")
METHODS = ("guarded", "advance", *STAGES, "allPeaks")
RADIUS = 10*HOP


def trace(frame, peaks, score):
    """Rank evidence by proximity, keeping detector decisions separate from labels."""
    tolerance = score["toleranceFrames"]
    pairs = dict(score["pairs"])
    owners = {d:r for r,d in score["pairs"]}
    nearby = []
    for p in peaks:
        delta = p["position"]-frame
        if abs(delta) <= RADIUS:
            nearby.append(dict(**p, errorFrames=delta, assignedTo=owners.get(p["position"])))
    nearby.sort(key=lambda p:(abs(p["errorFrames"]),p["position"]))
    within = [p for p in nearby if abs(p["errorFrames"]) <= tolerance]
    kept = [p for p in nearby if p["stage"]=="kept"]
    if frame in pairs:
        reason = "matched"
    elif any(p["stage"]=="kept" for p in within):
        reason = "competing-start"
    elif within:
        reason = "rejected"
    elif any(p["assignedTo"] is None for p in kept):
        reason = "timing-candidate"
    elif kept:
        reason = "occupied-neighbor"
    elif nearby:
        reason = "distant-rejection"
    else:
        reason = "no-local-peak"
    return dict(reference=frame, reason=reason, matched=pairs.get(frame), nearby=nearby,
                rejectedStages=sorted({p["stage"] for p in within if p["stage"]!="kept"}))


def evaluate(take, start, labels, peaks, repeats):
    left = start+FIRST
    events = []
    for p in peaks:
        if p["stage"] not in (*STAGES,"kept"):
            raise ValueError("Unknown peak stage")
        frame = p["frame"]
        if not left <= frame < start+LAST:
            raise ValueError("Peak outside scoring interval")
        events.append(dict(frame=frame,peak=p["peak"],stage=p["stage"],
                           relativeHeight=p["relativeHeight"],blockedBy=p["blockedBy"],
                           position=frame-HOP if frame-HOP>=left else frame))
    methods = {}
    for name in METHODS:
        key = "frame" if name=="guarded" else "position"
        detected = sorted(e[key] for e in events
                          if e["stage"]=="kept" or name in ("allPeaks",e["stage"]))
        if len(set(detected)) != len(detected):
            raise ValueError("Duplicate event position")
        result = timing(labels,detected,0,start=start)
        for score in result["scores"]:
            score["repeatMatches"] = sorted(set(repeats) & {r for r,_ in score["pairs"]})
        methods[name] = result
    audits = []
    for index,score in enumerate(methods["advance"]["scores"]):
        items = [trace(f,events,score) for f in repeats]
        for item in items:
            item["matchedWith"] = [k for k in (*STAGES,"allPeaks")
                                   if item["reference"] in methods[k]["scores"][index]["repeatMatches"]]
        audits.append(dict(toleranceFrames=score["toleranceFrames"],starts=items))
    return dict(take=take,processed=[start,start+END],scored=[left,start+LAST],
                reference=labels,repeats=repeats,methods=methods,audits=audits)


def summarize(rows):
    scores = aggregate(rows,METHODS)
    for i,score in enumerate(scores):
        items = [item for row in rows for item in row["audits"][i]["starts"]]
        score["reasons"] = dict(Counter(item["reason"] for item in items))
        for name in (*STAGES,"allPeaks"):
            old = score["advance"]
            cur = score[name]
            gained = sum(item["matched"] is None and name in item["matchedWith"] for item in items)
            cur.update(repeatsGainedVsAdvance=gained,
                       repeatsLostVsAdvance=old["matches"]+gained-cur["matches"],
                       extraFpVsAdvance=cur["fp"]-old["fp"])
    return scores


def study(folder):
    rows = []
    for take,start,samples,labels in passages(folder):
        peaks = decide(samples,start)
        rows.append(evaluate(take,start,labels,peaks,annotations(folder,take,start)))
    return dict(contract="onset-string-misses/1", detector="onset-strings/1", sampleRateHz=RATE,
                channels=1, shiftFrames=-HOP, radiusFrames=RADIUS, recordings=rows,
                overall=summarize(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
