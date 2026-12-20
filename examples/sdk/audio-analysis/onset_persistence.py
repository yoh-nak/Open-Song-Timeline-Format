# SPDX-License-Identifier: MIT
"""Offline spectral persistence study on pinned solo recordings."""
import argparse
import json
import math
from pathlib import Path

from onset_candidates import select
from onset_compare import END, FIRST, HOP, LAST, RATE, SIZE, flux_peaks, read_take, spectrum
from onset_timing import SHIFT, timing

BEFORE = (-4, -2)
AFTER = (1, 3, 5)
GATE = 0.04


def persistence(before, after):
    """Fraction of post-peak log magnitude that remains above both earlier spectra."""
    floor = [max(pair) for pair in zip(*before, strict=True)]
    sustained = sum(max(0.0, min(values)-base)
                    for base, *values in zip(floor, *after, strict=True))
    mean = sum(map(sum, after))/len(after)
    return sustained/mean if mean else 0.0


def measure(samples, start):
    _, scores = flux_peaks(samples)
    return measure_selected(samples, start, select(scores, start, "ranked"))


def measure_selected(samples, start, peaks):
    """Reuse a traced selection without computing the initial spectra twice."""
    events = []
    for peak in peaks:
        if peak["decision"] != "selected" or not start+FIRST <= peak["frame"] < start+LAST:
            continue
        left = peak["peak"]-start-SIZE//2
        before = [spectrum(samples, left+h*HOP) for h in BEFORE]
        after = [spectrum(samples, left+h*HOP) for h in AFTER]
        events.append(dict(peak=peak["peak"], frame=peak["frame"],
                           persistence=persistence(before, after), confidence=None))
    return events


def quiet_starts(samples, labels, start):
    """Bottom quarter by RMS over the first 50 ms of each annotated start."""
    def level(frame):
        offset = frame-start
        return math.sqrt(sum(x*x for x in samples[offset:offset+5*HOP])/(5*HOP))

    levels = sorted((level(f), f) for f in labels)
    return [dict(frame=f, rms=v) for v, f in levels[:len(labels)//4]]


def passages(folder, start):
    for name in ("musicnet.json", "strings.json"):
        for take in json.loads(Path(__file__).with_name(name).read_text(encoding="utf8"))["takes"]:
            samples, labels = read_take(folder, take, start=start)
            yield dict(take=take, reference=labels, events=measure(samples, start),
                       quiet=quiet_starts(samples, labels, start))


def compare(row, start):
    quiet = {q["frame"] for q in row["quiet"]}
    methods = {}
    for name, gate in (("ranked", 0), ("persistent", GATE)):
        hits = [e["peak"] for e in row["events"] if e["persistence"] >= gate]
        result = timing(row["reference"], hits, SHIFT, start=start)
        for score in result["scores"]:
            matched = {r for r, _ in score["pairs"]}
            score["quietMatched"] = sorted(matched & quiet)
            score["quietMissed"] = sorted(quiet - matched)
        methods[name] = result
    return dict(**row, methods=methods)


def aggregate(rows):
    n = sum(len(row["quiet"]) for row in rows)
    totals = []
    for index, tolerance in enumerate((2*HOP, 5*HOP)):
        entry = dict(toleranceFrames=tolerance, quietStarts=n)
        for name in ("ranked", "persistent"):
            scores = [row["methods"][name]["scores"][index] for row in rows]
            tp, fp, fn = (sum(s[k] for s in scores) for k in ("tp", "fp", "fn"))
            denom = 2*tp+fp+fn
            quiet = sum(len(s["quietMatched"]) for s in scores)
            entry[name] = dict(tp=tp, fp=fp, fn=fn, f1=2*tp/denom if denom else None,
                               quietMatched=quiet, quietRecall=quiet/n if n else None)
        # Compare sets per recording. Identical frame numbers across takes are unrelated.
        lost = gained = 0
        for row in rows:
            a, b = (set(row["methods"][key]["scores"][index]["quietMatched"])
                    for key in ("ranked", "persistent"))
            lost += len(a-b)
            gained += len(b-a)
        totals.append(dict(**entry, quietLost=lost, quietGained=gained))
    return totals


def study(folder, *, calibration=False):
    start = (2 if calibration else 3)*END
    rows = [compare(row, start) for row in passages(folder, start)]
    groups = {}
    for row in rows:
        groups.setdefault(row["take"]["instrument"], []).append(row)
    return dict(contract="onset-persistence/1", sampleRateHz=RATE,
                detector="onset-candidates/1:ranked", gate=GATE, hopFrames=HOP,
                beforeHops=BEFORE, afterHops=AFTER, windowFrames=SIZE,
                role="calibration" if calibration else "evaluation",
                processed=[start, start+END], scored=[start+FIRST, start+LAST],
                recordings=rows, overall=aggregate(rows),
                byInstrument={key: aggregate(group) for key, group in groups.items()})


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
