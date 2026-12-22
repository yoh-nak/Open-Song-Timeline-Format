# SPDX-License-Identifier: MIT
"""Offline harmonic continuity check for transient exceptions."""
import argparse
import csv
import json
import math
from pathlib import Path

from onset_compare import END, FIRST, HOP, LAST, RATE, SIZE, bounded, read_take, sha, spectrum
from onset_timing import SHIFT, timing
from onset_transient import measure, rescue

OFFSETS = (-4, -2, 2, 4)
MAX_CENTS = 55
DIP_RATIO = 0.5


def partials(samples, center):
    """Find a dominant spectral peak and supported multiples, without assigning a note."""
    left = center-SIZE//2
    if left < 0 or left+SIZE > len(samples):
        raise ValueError("Incomplete FFT context")
    bins = [math.expm1(x) for x in spectrum(samples, left)]
    return supported_partials(bins, SIZE, 180)


def supported_partials(bins, size, low_hz):
    i = max(range(len(bins)), key=bins.__getitem__)
    if i == 0 or i == len(bins)-1 or bins[i] < 1e-5:
        return None
    a, b, c = bins[i-1:i+2]
    if b <= a or b <= c:
        return None
    # Interpolate the log magnitude of the Hann peak.
    l, r = math.log(max(a/b, 1e-12)), math.log(max(c/b, 1e-12))
    position = i+1+0.5*(l-r)/(l+r)
    hz = position*RATE/size
    if not low_hz <= hz <= 1500:
        return None
    supported = []
    for multiple in range(2, 6):
        expected = position*multiple
        j = round(expected)-1
        if any(bins[k] >= b*0.05 and bins[k-1] < bins[k] >= bins[k+1]
               and abs(k+1-expected) <= 1 for k in range(j-1, j+2)):
            supported.append(multiple)
    return dict(dominantHz=hz, multiples=supported)


def continuity(samples, peak):
    frames = [partials(samples, peak+h*HOP) for h in OFFSETS]
    levels = []
    for h in range(-4, 4):
        pos = peak+h*HOP
        levels.append(math.sqrt(sum(x*x for x in samples[pos:pos+HOP])/HOP))
    dip = min(levels[2:6])/max(max(levels), 1e-9)
    common, spread = [], None
    if all(frames):
        common = sorted(set.intersection(*(set(f["multiples"]) for f in frames)))
        hz = [f["dominantHz"] for f in frames]
        spread = 1200*math.log2(max(hz)/min(hz))
    if not common:
        state = "insufficient"
    elif spread > MAX_CENTS:
        state = "pitch-change"
    elif dip < DIP_RATIO:
        state = "level-dip"
    else:
        state = "continuous"
    return dict(state=state, windows=frames, common=common, spreadCents=spread, dipRatio=dip)


def classify(samples, events, start):
    decisions = []
    for event in events:
        evidence = continuity(samples, event["peak"]-start)
        suppress = event["decision"] == "transient" and evidence["state"] == "continuous"
        decisions.append(dict(**event, harmonic=evidence, suppressed=suppress))
    return decisions


def annotations(folder, take, start):
    return reference(read_notes(folder, take), start)


def read_notes(folder, take):
    data = bounded(folder/(take["id"]+".csv"), 32 << 20)
    if sha(data) != take["csvSha256"]:
        raise ValueError("Changed annotations")
    notes = [(int(n["start_time"]), int(n["end_time"]), int(n["note"]))
             for n in csv.DictReader(data.decode("utf8").splitlines())]
    return notes


def reference(notes, start):
    groups = {}
    for first, last, pitch in notes:
        if last <= first:
            raise ValueError("Invalid note length")
        group = groups.setdefault(first, {})
        group[pitch] = max(group.get(pitch, last), last)
    previous = {}
    repeats = []
    for first, group in sorted(groups.items()):
        if start+FIRST <= first < start+LAST and any(
                -5*HOP <= first-previous[p] <= 10*HOP for p in previous.keys() & group.keys()):
            repeats.append(first)
        previous = group
    return repeats


def compare(events, labels, repeats, start):
    methods = {}
    for name in ("combined", "guarded"):
        hits = [e["peak"] for e in events if e["decision"] != "rejected"
                and (name == "combined" or not e["suppressed"])]
        result = timing(labels, hits, SHIFT, start=start)
        for score in result["scores"]:
            score["repeatMatches"] = sorted(set(repeats) & {r for r, _ in score["pairs"]})
        methods[name] = result
    return dict(events=events, reference=labels, repeats=repeats, methods=methods)


def aggregate(rows):
    totals = []
    for i, tolerance in enumerate((2*HOP, 5*HOP)):
        entry = dict(toleranceFrames=tolerance, repeatStarts=sum(len(r["repeats"]) for r in rows))
        for name in ("combined", "guarded"):
            scores = [r["methods"][name]["scores"][i] for r in rows]
            tp, fp, fn = (sum(s[k] for s in scores) for k in ("tp", "fp", "fn"))
            n = 2*tp+fp+fn
            entry[name] = dict(tp=tp, fp=fp, fn=fn, f1=2*tp/n if n else None,
                               repeatMatches=sum(len(s["repeatMatches"]) for s in scores))
        lost = 0
        for row in rows:
            a, b = (set(row["methods"][key]["scores"][i]["repeatMatches"])
                    for key in ("combined", "guarded"))
            lost += len(a-b)
        totals.append(dict(**entry, repeatLost=lost))
    return totals


def study(folder, *, calibration=False):
    def takes(file):
        return json.loads(Path(__file__).with_name(file).read_text(encoding="utf8"))["takes"]
    old, new = takes("transients.json"), takes("harmonics.json")
    previous = old+takes("musicnet.json")+takes("strings.json")
    for key in ("id", "wavSha256", "csvSha256"):
        if len({t[key] for t in previous+new}) != len(previous)+len(new):
            raise ValueError("Overlapping recordings or annotations")
    start = 0 if calibration else 4*END
    rows, groups = [], {}
    for take in old if calibration else new:
        samples, labels = read_take(folder, take, start=start)
        events = classify(samples, rescue(samples, measure(samples, start), start), start)
        row = dict(take=take, **compare(events, labels, annotations(folder, take, start), start))
        rows.append(row)
        groups.setdefault(take["instrument"], []).append(row)
    return dict(contract="onset-harmonics/1", detector="onset-transient/1", sampleRateHz=RATE,
                role="calibration" if calibration else "evaluation", processed=[start, start+END],
                scored=[start+FIRST, start+LAST], windowFrames=SIZE, hopFrames=HOP,
                offsets=OFFSETS, maxCents=MAX_CENTS, minDipRatio=DIP_RATIO, recordings=rows,
                overall=aggregate(rows), byInstrument={k: aggregate(v) for k, v in groups.items()})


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
