# SPDX-License-Identifier: MIT
"""Offline phase evidence for repeated attacks missed by magnitude peak selection."""
import argparse
import cmath
import json
import math
from pathlib import Path
from statistics import median

from onset_compare import END, FIRST, HOP, LAST, RATE, SIZE, complex_spectrum, read_take
from onset_harmonics import annotations
from onset_repeat import SPACING, aggregate, decide, dip
from onset_timing import timing

OFFSETS = (-2, -1, 0, 1)
PASSAGES = {"2202": 96, "2203": 60, "2232": 66, "2411": 60}


def residual(a, b, c):
    """Absolute wrapped change in phase advance, radians in [0, pi]."""
    return abs(cmath.phase(c*a*b.conjugate()**2))


def evidence(samples, peak, *, include_steps=False):
    left = [peak+h*HOP-SIZE//2 for h in OFFSETS]
    if left[0] < 0 or left[-1]+SIZE > len(samples):
        raise ValueError("Incomplete phase context")
    windows = [complex_spectrum(samples, pos) for pos in left]
    # Require energy in the same bins on both sides. Do not infer a note from the peak.
    stable = [min(map(abs, values)) for values in zip(*windows)]
    i = max(range(len(stable)), key=stable.__getitem__)
    result = dict(partials=[], radians=None, confidence=None)
    if not 180 <= (i+1)*RATE/SIZE <= 1500 or stable[i] < 0.001:
        return result
    a, b, c = stable[i-1:i+2]
    if b <= a or b <= c:
        return result
    base = i+1+0.5*(a-c)/(a-2*b+c)
    for order in range(1, 6):
        target = base*order
        k = round(target)-1
        j = max(range(k-1, k+2), key=stable.__getitem__)
        if (abs(j+1-target) > 1 or stable[j] < 0.05*b or
                not stable[j-1] < stable[j] >= stable[j+1]):
            continue
        w, x, y, z = (frame[j] for frame in windows)
        steps = [residual(w, x, y), residual(x, y, z)]
        partial = dict(order=order, bin=j+1, radians=max(steps))
        if include_steps:
            partial["steps"] = steps
        result["partials"].append(partial)
    if len(result["partials"]) >= 2:
        result["radians"] = median(p["radians"] for p in result["partials"])
    return result


MIN_HEIGHT = 0.65
MIN_RADIANS = 0.35
METHODS = ("guarded", "height", "phase")


def spaced(candidates, key):
    selected = []
    for item in sorted(candidates, key=lambda p: (-key(p), p["frame"])):
        if all(abs(item["frame"]-other) >= SPACING for other in selected):
            selected.append(item["frame"])
    return selected


def additions(candidates):
    supported = [p for p in candidates if p["evidence"]["radians"] is not None
                 and p["evidence"]["radians"] >= MIN_RADIANS]
    phase = spaced(supported, lambda p: p["evidence"]["radians"])
    height = spaced(candidates, lambda p: p["relativeHeight"])
    budget = min(len(phase), len(height))
    return dict(guarded=[], height=sorted(height[:budget]), phase=sorted(phase[:budget]))


def analyze(samples, start, *, include_steps=False):
    peaks = decide(samples, start)
    base = [p["frame"] for p in peaks if p["stage"] == "kept"]
    candidates = []
    for p in peaks:
        if (p["stage"] != "below-threshold" or p["relativeHeight"] < MIN_HEIGHT or
                any(abs(p["frame"]-f) < SPACING for f in base)):
            continue
        candidates.append(dict(peak=p["peak"], frame=p["frame"], relativeHeight=p["relativeHeight"],
                               level=p["dip"], evidence=evidence(samples, p["peak"]-start,
                                                                 include_steps=include_steps)))
    return dict(base=base, candidates=candidates, additions=additions(candidates))


def evaluate(analysis, labels, repeats, start, samples, *, methods_to_score=METHODS):
    # Reference-centered diagnostics include misses and never feed the detector.
    levels = []
    for frame in repeats:
        level = dip(samples, frame+2*HOP, start)
        ratio = level["minimum"]/level["before"] if level["before"] > 0 else None
        levels.append(dict(frame=frame, ratio=ratio, level=level))
    shallow = {e["frame"] for e in levels if e["ratio"] is not None and e["ratio"] > 0.65}
    methods = {}
    for name in methods_to_score:
        frames = sorted(analysis["base"]+analysis["additions"][name])
        result = timing(labels, frames, 0, start=start)
        for score in result["scores"]:
            score["repeatMatches"] = sorted(set(repeats) & {r for r, _ in score["pairs"]})
            score["shallowMatches"] = sorted(shallow & set(score["repeatMatches"]))
        methods[name] = result
    return dict(**analysis, reference=labels, repeats=repeats, repeatLevels=levels,
                shallow=sorted(shallow), methods=methods)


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
        analysis = analyze(samples, start)
        repeats = annotations(folder, take, start)
        rows.append(dict(take=take, processed=[start, start+END], scored=[start+FIRST, start+LAST],
                         **evaluate(analysis, labels, repeats, start, samples)))
    overall = aggregate(rows, METHODS)
    for i, entry in enumerate(overall):
        entry["shallow"] = sum(len(row["shallow"]) for row in rows)
        for name in METHODS:
            entry[name]["shallowMatches"] = sum(
                len(row["methods"][name]["scores"][i]["shallowMatches"]) for row in rows)
    return dict(contract="onset-phase/1", detector="onset-harmonics/1", sampleRateHz=RATE,
                role="calibration" if calibration else "evaluation", windowFrames=SIZE,
                offsets=OFFSETS, hopFrames=HOP, spacingFrames=SPACING, minRadians=MIN_RADIANS,
                minRelativeHeight=MIN_HEIGHT, recordings=rows, overall=overall)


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
