# SPDX-License-Identifier: MIT
"""Offline peak selection and error attribution with disjoint MusicNet passages."""
import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import median

from onset_compare import END, FIRST, HOP, LAST, RATE, SIZE, flux_peaks, read_take
from onset_timing import SHIFT, timing

PROFILES = {
    "baseline": dict(ratio=1.5, spacingHops=6, order="earliest"),
    "ranked": dict(ratio=1.25, spacingHops=9, order="relative-height"),
}


def select(scores, start, profile):
    """Keep all local maxima, including rejection evidence and absolute source frames."""
    config = PROFILES[profile]
    peaks = []
    for i in range(8, len(scores)-8):
        value = scores[i]
        if value <= max(scores[i-2:i]) or value < max(scores[i+1:i+3]):
            continue
        gate = config["ratio"]*median(scores[i-8:i+9])+1
        peak = start+(i+1)*HOP+SIZE//2
        peaks.append(dict(peak=peak, frame=peak+SHIFT, flux=value, threshold=gate,
                          relativeHeight=value/gate, decision="below-threshold", blockedBy=None))
    eligible = [p for p in peaks if p["flux"] > p["threshold"]]
    if config["order"] == "relative-height":
        eligible.sort(key=lambda p: (-p["relativeHeight"], p["peak"]))
    selected = []
    for p in eligible:
        blocker = next((q for q in selected
                        if abs(q-p["peak"]) < config["spacingHops"]*HOP), None)
        if blocker is None:
            selected.append(p["peak"])
            p["decision"] = "selected"
        else:
            p.update(decision="spacing", blockedBy=blocker)
    return peaks


def errors(labels, detected, peaks, score):
    """Classify unmatched events without changing the optimal one-to-one assignment."""
    tolerance = score["toleranceFrames"]
    used_ref = {a for a, _ in score["pairs"]}
    used_det = {b for _, b in score["pairs"]}
    missed, extra = [], []
    for frame in labels:
        if frame in used_ref:
            continue
        nearby = [p for p in peaks if abs(p["frame"]-frame) <= tolerance]
        if any(p["decision"] == "selected" for p in nearby):
            reason = "competing-match"
        elif any(p["decision"] == "spacing" for p in nearby):
            reason = "spacing"
        elif nearby:
            reason = "below-threshold"
        else:
            reason = "no-local-peak"
        missed.append(dict(frame=frame, reason=reason, nearby=[p["peak"] for p in nearby]))
    for frame in detected:
        if frame in used_det:
            continue
        nearest = min(labels, key=lambda f: (abs(frame-f), f), default=None)
        distance = abs(nearest-frame) if nearest is not None else None
        reason = "isolated"
        if distance is not None and distance <= 10*HOP:
            reason = "competing-match" if distance <= tolerance else "nearby-label"
        extra.append(dict(frame=frame, reason=reason, nearestLabel=nearest))
    return dict(missed=missed, extra=extra)


def evaluate(samples, labels, start):
    if len(samples) != END or labels != sorted(set(labels)) or any(
            not start+FIRST <= f < start+LAST for f in labels):
        raise ValueError("Expected a full passage and sorted unique in-range labels")
    baseline, scores = flux_peaks(samples)
    methods = {}
    for name in PROFILES:
        peaks = select(scores, start, name)
        hits = [p["peak"] for p in peaks if p["decision"] == "selected"]
        if name == "baseline" and hits != [start+p for p in baseline]:
            raise ValueError("Baseline diverged from log-flux/1")
        result = timing(labels, hits, SHIFT, start=start)
        # Context peaks may suppress a neighbor but cannot themselves count as errors.
        inside = [p for p in peaks if start+FIRST <= p["frame"] < start+LAST]
        for score in result["scores"]:
            score.update(errors(labels, result["detected"], inside, score))
        methods[name] = dict(peaks=peaks, **result)
    return dict(reference=labels, methods=methods)


def aggregate(rows):
    totals = {}
    for name in PROFILES:
        totals[name] = []
        for index, tolerance in enumerate((2*HOP, 5*HOP)):
            scores = [r["methods"][name]["scores"][index] for r in rows]
            tp, fp, fn = (sum(s[k] for s in scores) for k in ("tp", "fp", "fn"))
            reasons = {key: dict(Counter(e["reason"] for s in scores for e in s[key]))
                       for key in ("missed", "extra")}
            n = 2*tp+fp+fn
            totals[name].append(dict(toleranceFrames=tolerance, tp=tp, fp=fp, fn=fn,
                                     f1=2*tp/n if n else None, **reasons))
    return totals


def study(folder, *, calibration=False):
    start = END if calibration else 2*END
    rows, groups = [], {}
    for name in ("musicnet.json", "strings.json"):
        for take in json.loads(Path(__file__).with_name(name).read_text(encoding="utf8"))["takes"]:
            samples, labels = read_take(folder, take, start=start)
            row = dict(take=take, **evaluate(samples, labels, start))
            rows.append(row)
            groups.setdefault(take["instrument"], []).append(row)
    return dict(contract="onset-candidates/1", detector="log-flux/1", sampleRateHz=RATE,
                role="calibration" if calibration else "evaluation", profiles=PROFILES,
                processed=[start, start+END], scored=[start+FIRST, start+LAST],
                recordings=rows, overall=aggregate(rows),
                byInstrument={name: aggregate(group) for name, group in groups.items()})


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
