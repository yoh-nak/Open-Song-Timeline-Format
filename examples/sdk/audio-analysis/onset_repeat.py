# SPDX-License-Identifier: MIT
"""Trace repeat misses, then test level-dip timing without using annotations for decisions."""
import argparse
import json
import math
from pathlib import Path

from onset_candidates import select
from onset_compare import END, FIRST, HOP, LAST, RATE, flux_peaks, read_take
from onset_harmonics import annotations, classify
from onset_persistence import measure_selected
from onset_timing import timing
from onset_transient import rescue

CELL = HOP//2
MIN_HEIGHT = 0.75
SPACING = 9*HOP
# Source seconds, selected from annotations before measuring detector performance.
PASSAGES = {"2203": 12, "2247": 12, "2411": 36, "2232": 36}


def dip(samples, peak, start):
    """Find the low cell before a renewed attack. All output positions are absolute."""
    left = peak-start-12*CELL
    if left < 0 or left+16*CELL > len(samples):
        raise ValueError("Missing level context")
    cells = [math.sqrt(sum(x*x for x in samples[i:i+CELL])/CELL)
             for i in range(left, left+16*CELL, CELL)]
    index = min(range(4, 11), key=cells.__getitem__)
    pre, low, post = max(cells[:4]), cells[index], max(cells[11:])
    passes = low <= 0.65*pre and post >= max(0.01, 2.5*low) and pre > 0
    return dict(before=pre, minimum=low, after=post, frame=start+left+index*CELL,
                passes=passes)


def decide(samples, start):
    if len(samples) != END:
        raise ValueError("Expected a 12-second passage")
    peaks = select(flux_peaks(samples)[1], start, "ranked")
    selected = measure_selected(samples, start, peaks)
    events = classify(samples, rescue(samples, selected, start), start)
    lookup = {e["peak"]: e for e in events}
    inside = [p for p in peaks if start+FIRST <= p["frame"] < start+LAST]
    for p in inside:
        e = lookup.get(p["peak"])
        p["stage"] = p["decision"]
        if e:
            p["stage"] = ("harmonics" if e["suppressed"] else
                          "persistence" if e["decision"] == "rejected" else "kept")
        evidence = dip(samples, p["peak"], start)
        p["dip"] = evidence
        p["adjusted"] = evidence["frame"] if evidence["passes"] else p["frame"]
        p["added"] = False
    occupied = [p["adjusted"] for p in inside if p["stage"] == "kept"]
    for p in sorted(inside, key=lambda p: -p["relativeHeight"]):
        if (p["stage"] == "below-threshold" and p["relativeHeight"] >= MIN_HEIGHT
                and p["dip"]["passes"] and start+FIRST <= p["adjusted"] < start+LAST
                and all(abs(p["adjusted"]-f) >= SPACING for f in occupied)):
            p["added"] = True
            occupied.append(p["adjusted"])
    return inside


def diagnose(frame, peaks, score):
    tol = score["toleranceFrames"]
    nearby = [p for p in peaks if abs(p["frame"]-frame) <= tol]
    kept = [p for p in peaks if p["stage"] == "kept"]
    nearest = min(kept, key=lambda p: abs(p["frame"]-frame), default=None)
    matched = dict(score["pairs"])
    if frame in matched:
        status = "matched"
    elif any(p["stage"] == "kept" for p in nearby):
        status = "competing-match"
    elif not nearby:
        status = "no-local-peak"
    else:
        status = max(nearby, key=lambda p: p["relativeHeight"])["stage"]
    return dict(frame=frame, status=status, nearbyPeaks=[p["peak"] for p in nearby],
                nearestKeptDelta=nearest["frame"]-frame if nearest else None)


def compare(peaks, labels, repeats, start):
    methods = {}
    for name in ("guarded", "retimed", "expanded"):
        frames = [p["frame" if name == "guarded" else "adjusted"] for p in peaks
                  if p["stage"] == "kept" or (name == "expanded" and p["added"])]
        result = timing(labels, sorted(frames), 0, start=start)
        for score in result["scores"]:
            score["repeatMatches"] = sorted(set(repeats) & {r for r, _ in score["pairs"]})
        methods[name] = result
    original = methods["guarded"]["scores"][1]
    return dict(peaks=peaks, reference=labels, repeats=repeats, methods=methods,
                trace50=[diagnose(f, peaks, original) for f in repeats])


def aggregate(rows, methods=("guarded", "retimed", "expanded")):
    totals = []
    for i, tolerance in enumerate((2*HOP, 5*HOP)):
        entry = dict(toleranceFrames=tolerance, repeats=sum(len(r["repeats"]) for r in rows))
        for name in methods:
            tp = fp = fn = matches = gained = lost = 0
            for row in rows:
                a = row["methods"]["guarded"]["scores"][i]
                b = row["methods"][name]["scores"][i]
                tp += b["tp"]
                fp += b["fp"]
                fn += b["fn"]
                old, new = set(a["repeatMatches"]), set(b["repeatMatches"])
                matches += len(new)
                gained += len(new-old)
                lost += len(old-new)
            n = 2*tp+fp+fn
            entry[name] = dict(tp=tp, fp=fp, fn=fn, f1=2*tp/n if n else None,
                               matches=matches, gained=gained, lost=lost)
        totals.append(entry)
    return totals


def study(folder, *, calibration=False):
    takes = {}
    for name in ("harmonics.json", "transients.json"):
        for take in json.loads(Path(__file__).with_name(name).read_text(encoding="utf8"))["takes"]:
            takes[take["id"]] = take
    windows = dict.fromkeys(("2202", "2196", "2232", "2247"), 48) if calibration else PASSAGES
    rows = []
    for key, seconds in windows.items():
        start, take = seconds*RATE, takes[key]
        samples, labels = read_take(folder, take, start=start)
        peaks = decide(samples, start)
        repeats = annotations(folder, take, start)
        rows.append(dict(take=take, processed=[start, start+END], scored=[start+FIRST, start+LAST],
                         **compare(peaks, labels, repeats, start)))
    return dict(contract="onset-repeat/1", detector="onset-harmonics/1", sampleRateHz=RATE,
                role="calibration" if calibration else "evaluation", cellFrames=CELL,
                minRelativeHeight=MIN_HEIGHT, spacingFrames=SPACING, recordings=rows,
                overall=aggregate(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--calibration", action="store_true")
    args = parser.parse_args()
    report = study(args.folder, calibration=args.calibration)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
