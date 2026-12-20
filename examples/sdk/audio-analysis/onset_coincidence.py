# SPDX-License-Identifier: MIT
"""Offline comparison of simultaneous phase changes at previously selected peaks."""
import argparse
import json
from pathlib import Path

from onset_compare import END, FIRST, HOP, LAST, RATE, read_take
from onset_harmonics import annotations
from onset_phase import MIN_RADIANS, OFFSETS, PASSAGES, analyze, evaluate
from onset_repeat import aggregate

WINDOWS = {"2202": 84, "2203": 96, "2232": 24, "2411": 72}
GATES = {"strict": MIN_RADIANS, "relaxed": MIN_RADIANS/2}
METHODS = ("guarded", "phase", "strict", "strictControl", "relaxed", "relaxedControl")


def coincidence(partials, threshold):
    """List distinct FFT bins that cross the gate in each of the two triplets."""
    bins = [sorted({p["bin"] for p in partials if p["steps"][i] >= threshold})
            for i in range(2)]
    return dict(bins=bins, passes=any(len(group) >= 2 for group in bins))


def filter_peaks(analysis):
    # Only remove phase additions. Do not re-fill newly opened spacing gaps.
    source = analysis["additions"]
    selected = set(source["phase"])
    peaks = [p for p in analysis["candidates"] if p["frame"] in selected]
    ranked = sorted(peaks, key=lambda p: (-p["evidence"]["radians"], p["frame"]))
    additions = {"guarded": [], "phase": source["phase"]}
    decisions = {}
    for name, gate in GATES.items():
        accepted = []
        for peak in peaks:
            result = coincidence(peak["evidence"]["partials"], gate)
            frame = peak["frame"]
            decisions.setdefault(frame, {})[name] = result
            if result["passes"]:
                accepted.append(frame)
        additions[name] = sorted(accepted)
        additions[name+"Control"] = sorted(p["frame"] for p in ranked[:len(accepted)])
    return dict(base=analysis["base"], additions=additions,
                candidates=[dict(**p, coincidence=decisions[p["frame"]]) for p in peaks])


def summarize(rows):
    totals = aggregate(rows, METHODS)
    for i, entry in enumerate(totals):
        for name in METHODS:
            missed = gained = shallow = 0
            for row in rows:
                ref = set(row["methods"]["phase"]["scores"][i]["repeatMatches"])
                score = row["methods"][name]["scores"][i]
                hits = set(score["repeatMatches"])
                missed += len(ref-hits)
                gained += len(hits-ref)
                shallow += len(score["shallowMatches"])
            entry[name].update(lostVsPhase=missed, gainedVsPhase=gained, shallowMatches=shallow)
    return totals


def evaluate_take(folder, take, start):
    samples, labels = read_take(folder, take, start=start)
    analysis = filter_peaks(analyze(samples, start, include_steps=True))
    repeats = annotations(folder, take, start)
    result = evaluate(analysis, labels, repeats, start, samples, methods_to_score=METHODS)
    return dict(take=take, processed=[start, start+END], scored=[start+FIRST, start+LAST],
                **result)


def study(folder, *, calibration=False):
    takes = {}
    for name in ("harmonics.json", "transients.json"):
        for take in json.loads(Path(__file__).with_name(name).read_text(encoding="utf8"))["takes"]:
            takes[take["id"]] = take
    rows = []
    windows = PASSAGES if calibration else WINDOWS
    for key, seconds in windows.items():
        start, take = seconds*RATE, takes[key]
        if abs(PASSAGES[key]-WINDOWS[key])*RATE < END:
            raise ValueError("Overlapping calibration and evaluation intervals")
        rows.append(evaluate_take(folder, take, start))
    return dict(contract="onset-coincidence/1", detector="onset-phase/1", sampleRateHz=RATE,
                role="calibration" if calibration else "evaluation", offsets=OFFSETS, hopFrames=HOP,
                thresholdsRadians=GATES, recordings=rows, overall=summarize(rows))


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
