# SPDX-License-Identifier: MIT
"""Offline comparison of partial-band growth around phase-based onset additions."""
import argparse
import json
import math
from pathlib import Path
from statistics import median

from onset_balanced import manifest
from onset_compare import END, FIRST, HOP, LAST, RATE, SIZE, complex_spectrum, read_take
from onset_envelope import WINDOWS, audit, select
from onset_harmonics import read_notes, reference
from onset_phase import analyze, evaluate
from onset_repeat import aggregate

METHODS = ("guarded", "phase", "level", "joint", "combined")
OFFSETS = (-3, -2, 2, 3)
THRESHOLD = 3.0


def growth(samples, frame, bins, *, start=0):
    """Compare fixed 3-bin bands on 44.1 kHz mono PCM at an absolute source frame."""
    if type(start) is not int or start < 0 or type(frame) is not int:
        raise ValueError("Invalid source coordinates")
    if (len(bins) < 2 or any(type(k) is not int or not 2 <= k < SIZE//2-1 for k in bins)
            or any(b-a < 3 for a, b in zip(bins, bins[1:]))):
        raise ValueError("Expected separate ordered partial bands")
    left, windows = _spectra(samples, frame, start)
    bands = []
    for k in bins:
        power = [sum(abs(z)**2 for z in w[k-2:k+1]) for w in windows]
        before, after = sum(power[:2])/2, sum(power[2:])/2
        delta = 10*math.log10(max(after, 1e-12)/max(before, 1e-12))
        bands.append(dict(bin=k, centerHz=k*RATE/SIZE, power=power, changeDb=delta))
    return dict(frame=frame, windows=[[p,p+SIZE] for p in left], bands=bands,
                rising=sum(b["changeDb"] >= THRESHOLD for b in bands), confidence=None)


def _spectra(samples, frame, start):
    left = [frame+h*HOP-SIZE//2 for h in OFFSETS]
    windows = []
    for pos in left:
        i = pos-start
        if i < 0 or i+SIZE > len(samples):
            raise ValueError("Incomplete partial context")
        if not all(map(math.isfinite, samples[i:i+SIZE])):
            raise ValueError("Non-finite PCM")
        windows.append(complex_spectrum(samples, i))
    return left, windows


def compare(analysis, samples, start):
    result = select(analysis, samples, start)
    additions = result["additions"]
    additions.pop("riseOnly")
    additions.pop("withEdge")
    additions.update(joint=[], combined=[])
    for item in result["candidates"]:
        frame = item["frame"]
        bins = [p["bin"] for p in item["evidence"]["partials"]]
        item["growth"] = growth(samples, frame, bins, start=start)
        if item["growth"]["rising"] >= 2:
            additions["joint"].append(frame)
            if frame in additions["level"]:
                additions["combined"].append(frame)
    return result


def separation(rows):
    """Rank second-largest band changes within each take, excluding unlabeled gaps."""
    groups = {"matched": [], "inside-note": []}
    wins = ties = pairs = takes = 0
    for row in rows:
        categories = {a["frame"]: a["category"] for a in row["audit50"]}
        local = {key: [] for key in groups}
        for item in row["candidates"]:
            key = categories[item["frame"]]
            if key in groups:
                value = sorted(b["changeDb"] for b in item["growth"]["bands"])[-2]
                local[key].append(value)
                groups[key].append(value)
        if all(local.values()):
            takes += 1
        for x in local["matched"]:
            for y in local["inside-note"]:
                pairs += 1
                wins += x > y
                ties += x == y
    return dict(medianDb={k: median(v) if v else None for k,v in groups.items()},
                comparableTakes=takes, pairs=pairs, wins=wins, ties=ties,
                rankFraction=(wins+ties/2)/pairs if pairs else None)


def _passages(folder, baseline):
    previous = manifest("balanced.json")
    other = [t for filename in ("harmonics.json", "transients.json")
             for t in manifest(filename) if t["instrument"] == "Solo Piano"]
    for field in ("id", "wavSha256", "csvSha256"):
        if len({t[field] for t in previous+other}) != len(previous+other):
            raise ValueError("Duplicate recording")
    for take in previous if baseline else other:
        start = (WINDOWS[take["id"]] if baseline else 36)*RATE
        samples, labels = read_take(folder, take, start=start)
        yield take, start, samples, labels


def _recordings(folder, baseline, detector, methods):
    rows = []
    for take, start, samples, labels in _passages(folder, baseline):
        analysis = detector(analyze(samples, start), samples, start)
        notes = read_notes(folder, take)
        result = evaluate(analysis, labels, reference(notes, start), start, samples,
                          methods_to_score=methods)
        checks = audit(analysis["candidates"], notes, result["methods"]["phase"])
        for check in checks:
            check["joint"] = check["frame"] in analysis["additions"]["joint"]
        rows.append(dict(take=take, processed=[start, start+END], scored=[start+FIRST, start+LAST],
                         audit50=checks, **result))
    return rows


def study(folder, *, baseline=False):
    rows = _recordings(folder, baseline, compare, METHODS)
    return dict(contract="onset-growth/1", detector="onset-phase/1", sampleRateHz=RATE,
                role="baseline" if baseline else "comparison", windowFrames=SIZE,
                hopFrames=HOP, offsets=OFFSETS, thresholdDb=THRESHOLD,
                recordings=rows, overall=aggregate(rows, METHODS), separation50=separation(rows))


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
