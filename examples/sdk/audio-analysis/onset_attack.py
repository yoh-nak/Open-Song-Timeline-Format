# SPDX-License-Identifier: MIT
"""Measure piano attack timing with fixed detections and independently rematched labels."""
import argparse
import json
import math
from pathlib import Path
from statistics import median

from onset_compare import END, FIRST, HOP, LAST, RATE
from onset_growth import _passages
from onset_harmonics import annotations
from onset_repeat import aggregate, decide
from onset_timing import SHIFT, timing

WIDTH = round(0.004*RATE)
MIN_DB = 3.0
METHODS = ("guarded", "midpoint", "fluxPeak", "attack")


def attack(samples, frame, *, start=0):
    """Compare adjacent 4 ms first-difference windows on mono 44.1 kHz source PCM."""
    if type(frame) is not int or type(start) is not int or start < 0:
        raise ValueError("Invalid source coordinates")
    peak = frame-SHIFT
    first, last = frame-WIDTH-1, peak+WIDTH
    if first < start or last > start+len(samples):
        raise ValueError("Incomplete attack context")
    x = samples[first-start:last-start]
    if not all(map(math.isfinite, x)):
        raise ValueError("Non-finite PCM")
    # Index each squared difference by its later sample. A split at f puts
    # the transition x[f]-x[f-1] in the right window.
    power = [0.0]
    for a,b in zip(x,x[1:]):
        power.append(power[-1]+(b-a)**2)

    def increase(i):
        return power[i+WIDTH]-2*power[i]+power[i-WIDTH]

    i = max(range(WIDTH, WIDTH+peak-frame+1), key=increase)
    before = math.sqrt((power[i]-power[i-WIDTH])/WIDTH)
    after = math.sqrt((power[i+WIDTH]-power[i])/WIDTH)
    gain = 20*math.log10(max(after,1e-6)/max(before,1e-6))
    split = frame+i-WIDTH
    return dict(frame=frame, fluxPeak=peak, frames=[first,last], split=split,
                beforeRms=before, afterRms=after, gainDb=gain,
                proposal=split if gain >= MIN_DB else frame, confidence=None)


def positions(events, stop):
    """Keep all comparisons on the same events, including at the scoring boundary."""
    points = {key: [] for key in METHODS}
    for event in events:
        frame, peak = event["frame"], event["fluxPeak"]
        if peak >= stop:
            peak = proposed = frame
        else:
            proposed = event["proposal"]
        for method, value in zip(METHODS, (frame, (frame+peak)//2, peak, proposed)):
            points[method].append(value)
    if any(any(a >= b for a,b in zip(values,values[1:])) for values in points.values()):
        raise ValueError("Timing would merge or reorder events")
    return points


def fixed(rows, *, methods=METHODS):
    """Freeze original 50 ms pairs, retaining errors beyond the matching tolerance."""
    errors = {name: [] for name in methods}
    for row in rows:
        results = row["methods"]
        base = results["guarded"]
        indices = {f:i for i,f in enumerate(base["detected"])}
        for ref,frame in base["scores"][1]["pairs"]:
            for name in errors:
                errors[name].append(results[name]["detected"][indices[frame]]-ref)
    result = {}
    for name, residuals in errors.items():
        delta = [abs(x)-abs(y) for x,y in zip(residuals,errors["guarded"])]
        result[name] = dict(count=len(delta), improved=sum(d < 0 for d in delta),
                            worsened=sum(d > 0 for d in delta), unchanged=delta.count(0),
                            medianAbsFrames=median(map(abs,residuals)) if delta else None,
                            medianSignedFrames=median(residuals) if delta else None,
                            outside50=sum(abs(x) > 5*HOP for x in residuals))
    return result


def _measure(source, passages):
    rows = []
    for take,start,samples,labels in passages:
        events = [attack(samples,p["frame"],start=start) for p in decide(samples,start)
                  if p["stage"] == "kept"]
        points = positions(events,start+LAST)
        repeats = annotations(source,take,start)
        methods = {}
        for name,frames in points.items():
            result = timing(labels,frames,0,start=start)
            for score in result["scores"]:
                score["repeatMatches"] = sorted(set(repeats) & {f for f,_ in score["pairs"]})
            methods[name] = result
        row = dict(take=take, processed=[start,start+END], scored=[start+FIRST,start+LAST],
                   reference=labels, repeats=repeats, events=events, methods=methods,
                   held=[e["frame"] for e in events if e["fluxPeak"] >= start+LAST])
        row["fixed50"] = fixed([row])
        rows.append(row)
    return rows


def study(folder, *, baseline=False):
    rows = _measure(folder, _passages(folder,baseline))
    return dict(contract="onset-attack/1", detector="onset-phase/1:guarded", sampleRateHz=RATE,
                role="baseline" if baseline else "comparison", differenceCount=WIDTH,
                minRiseDb=MIN_DB, recordings=rows, overall=aggregate(rows,METHODS),
                fixed50=fixed(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    report = study(args.folder, baseline=args.baseline)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
