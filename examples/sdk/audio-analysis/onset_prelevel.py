# SPDX-License-Identifier: MIT
"""Compare a fixed onset delay with a hold based only on the preceding 20 ms."""
import argparse
import json
import math
from pathlib import Path
from statistics import median

from onset_balanced import manifest
from onset_compare import END, FIRST, HOP, LAST, RATE, read_take
from onset_envelope import WINDOWS
from onset_harmonics import annotations
from onset_repeat import aggregate, decide
from onset_shift import interval
from onset_timing import timing

METHODS = ("guarded", "midpoint", "selective")
MIN_RISE = 3.0


def prelevel(samples, frame, *, start=0):
    """Compare two adjacent 10 ms mono RMS windows ending before frame."""
    if type(start) is not int or start < 0 or type(frame) is not int:
        raise ValueError("Invalid source coordinates")
    end = frame-start
    if end < 2*HOP or end > len(samples):
        raise ValueError("Incomplete pre-onset context")
    def rms(i):
        block = samples[i:i+HOP]
        if not all(map(math.isfinite,block)):
            raise ValueError("Non-finite PCM")
        return math.sqrt(math.fsum(v*v for v in block)/HOP)
    earlier, recent = rms(end-2*HOP), rms(end-HOP)
    rise = 20*math.log10(max(recent,1e-6)/max(earlier,1e-6))
    return dict(frame=frame, frames=[frame-2*HOP,frame], earlierRms=earlier,
                recentRms=recent, riseDb=rise, hold=rise >= MIN_RISE, confidence=None)


def separate_start(take):
    """First 12-second grid block from second 24 outside the three earlier studies."""
    used = [interval(take), WINDOWS.get(take["id"],36)*RATE]
    if take["id"] in WINDOWS:
        used.append(take["startSeconds"]*RATE)
    for pos in range(2*END,7*END,END):
        if all(abs(pos-other) >= END for other in used):
            return pos
    raise ValueError("No separate passage")


def proposals(samples, frames, start, stop):
    events = []
    for frame in frames:
        item = prelevel(samples,frame,start=start)
        boundary = frame+2*HOP >= stop
        shifted = frame if boundary else frame+HOP
        item.update(boundary=boundary, guarded=frame, midpoint=shifted,
                    selective=frame if item["hold"] else shifted)
        events.append(item)
    if any(a[k] >= b[k] for a,b in zip(events,events[1:]) for k in METHODS):
        raise ValueError("Unstable event ordering")
    return events


def evidence(rows):
    """Use original 50 ms pairs, including detections that later leave tolerance."""
    groups = {k:[] for k in ("held","shifted","boundary")}
    errors = {k:[] for k in METHODS}
    ranks = []
    for row in rows:
        events = {e["frame"]:e for e in row["events"]}
        early,late = [],[]
        for ref,frame in row["methods"]["guarded"]["scores"][1]["pairs"]:
            e = events[frame]
            if not e["boundary"] and frame != ref:
                (late if frame > ref else early).append(e["riseDb"])
            group = "boundary" if e["boundary"] else "held" if e["hold"] else "shifted"
            groups[group].append(frame-ref)
            for key in METHODS:
                errors[key].append(e[key]-ref)
        if early and late:
            wins = sum(x > y for x in late for y in early)
            ties = sum(x == y for x in late for y in early)
            pairs = len(early)*len(late)
            ranks.append(dict(take=row["take"]["id"],pairs=pairs,wins=wins,ties=ties,
                              fraction=(wins+ties/2)/pairs))
    counts = {k:dict(count=len(v),late=sum(x>0 for x in v),exact=v.count(0),
                     early=sum(x<0 for x in v)) for k,v in groups.items()}
    stats = {}
    for key,values in errors.items():
        changes = [abs(x)-abs(y) for x,y in zip(values,errors["guarded"])]
        stats[key] = dict(medianAbsFrames=median(map(abs,values)) if values else None,
                          worsened=sum(x>0 for x in changes), improved=sum(x<0 for x in changes),
                          outside50=sum(abs(x)>5*HOP for x in values))
    return dict(groups=counts,errors=stats,lateRanks=ranks,
                meanLateRank=math.fsum(r["fraction"] for r in ranks)/len(ranks) if ranks else None)


def study(folder, *, replay=False):
    takes = manifest("balanced.json") + [
        t for name in ("harmonics.json","transients.json") for t in manifest(name)
        if t["instrument"] == "Solo Piano"]
    if len(takes)!=13 or any(len({t[k] for t in takes})!=13 for k in ("id","wavSha256","csvSha256")):
        raise ValueError("Expected 13 distinct recordings")
    rows = []
    for take in takes:
        start = interval(take) if replay else separate_start(take)
        samples,labels = read_take(folder,take,start=start)
        frames = [p["frame"] for p in decide(samples,start) if p["stage"]=="kept"]
        events = proposals(samples,frames,start,start+LAST)
        repeats = annotations(folder,take,start)
        methods = {}
        for key in METHODS:
            result = timing(labels,[e[key] for e in events],0,start=start)
            for score in result["scores"]:
                score["repeatMatches"] = sorted(set(repeats) & {r for r,_ in score["pairs"]})
            methods[key] = result
        rows.append(dict(take=take, processed=[start,start+END], scored=[start+FIRST,start+LAST],
                         events=events, reference=labels, repeats=repeats, methods=methods))
    return dict(contract="onset-prelevel/1", detector="onset-phase/1:guarded", sampleRateHz=RATE,
                role="replay" if replay else "separate", shiftFrames=HOP, minRiseDb=MIN_RISE,
                recordings=rows, overall=aggregate(rows,METHODS), fixed50=evidence(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--replay",action="store_true")
    args = parser.parse_args()
    result = study(args.folder,replay=args.replay)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(result,out,allow_nan=False,indent=2)
        out.write("\n")
