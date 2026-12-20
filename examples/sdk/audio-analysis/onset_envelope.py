# SPDX-License-Identifier: MIT
"""Diagnose phase additions against local mono level and first-difference envelopes."""
import argparse
import json
import math
from pathlib import Path
from statistics import median

from onset_balanced import check_takes, manifest
from onset_compare import END, FIRST, LAST, RATE, read_take
from onset_harmonics import read_notes, reference
from onset_phase import analyze, evaluate
from onset_repeat import aggregate

FLOOR = 1e-6
METHODS = ("guarded", "phase", "riseOnly", "level", "withEdge")
WINDOWS = {"2214": 62, "2302": 59, "2307": 42, "2358": 49, "2405": 117, "2442": 101}


def level_context(samples, frame, rate, *, start=0):
    """Measure mono PCM around an absolute source frame, with 40 ms of context each side."""
    if type(rate) is not int or rate not in (24000, 44100, 48000):
        raise ValueError("Unsupported sample rate")
    if type(frame) is not int or type(start) is not int or start < 0:
        raise ValueError("Expected nonnegative source coordinates")
    hop = rate//100
    first, last = frame-4*hop, frame+4*hop
    if first < start or last > start+len(samples):
        raise ValueError("Incomplete level context")
    rms, difference = [], []
    for pos in range(first-start, last-start, hop):
        cell = samples[pos:pos+hop]
        if not all(map(math.isfinite, cell)):
            raise ValueError("Non-finite PCM")
        rms.append(math.sqrt(sum(x*x for x in cell)/hop))
        difference.append(math.sqrt(sum((x-y)**2 for x,y in zip(cell[1:],cell))/(hop-1)))

    def change(values):
        before, after = median(values[:3]), median(values[-3:])
        return 20*math.log10(max(after, FLOOR)/max(before, FLOOR))

    delta, edge = change(rms), change(difference)
    if max(rms) <= FLOOR:
        state = "quiet"
    elif delta >= 3:
        state = "rising"
    elif delta <= -3:
        state = "decaying"
    else:
        state = "steady"
    return dict(frame=frame, frames=[first, last], sampleRateHz=rate, hopFrames=hop,
                rms=rms, differenceRms=difference, changeDb=delta, differenceChangeDb=edge,
                state=state, confidence=None)


def select(analysis, samples, start):
    """Only filter additions. The guarded base and all source positions stay fixed."""
    candidates = [p for p in analysis["candidates"] if p["frame"] in analysis["additions"]["phase"]]
    additions = {key: [] for key in METHODS}
    events = []
    for candidate in candidates:
        frame = candidate["frame"]
        context = level_context(samples, frame, RATE, start=start)
        state = context["state"]
        additions["phase"].append(frame)
        if state == "rising":
            additions["riseOnly"].append(frame)
        if state in ("rising", "steady"):
            additions["level"].append(frame)
        if state in ("rising", "steady") or (state == "decaying" and context["differenceChangeDb"] >= 3):
            additions["withEdge"].append(frame)
        events.append(dict(**candidate, context=context))
    return dict(base=analysis["base"], candidates=events, additions=additions)


def audit(candidates, notes, phase):
    """Post-hoc annotation context only. Do not use this in candidate selection."""
    paired = {d for _, d in phase["scores"][1]["pairs"]}
    rows = []
    for candidate in candidates:
        frame = candidate["frame"]
        distance = min(abs(frame-f) for f, _, _ in notes)
        active = sum(f <= frame < end for f, end, _ in notes)
        if frame in paired:
            category = "matched"
        elif distance <= RATE//20:
            category = "near-start"
        elif active:
            category = "inside-note"
        else:
            category = "outside-note"
        rows.append(dict(frame=frame, state=candidate["context"]["state"], category=category,
                         activeNotes=active, nearestStartFrames=distance))
    return rows


def summarize(rows):
    totals = aggregate(rows, METHODS)
    for i, entry in enumerate(totals):
        states = {k: dict(paired=0, unpaired=0) for k in ("quiet", "decaying", "steady", "rising")}
        for row in rows:
            phase = row["methods"]["phase"]["scores"][i]
            paired = {d for _, d in phase["pairs"]}
            for candidate in row["candidates"]:
                key = "paired" if candidate["frame"] in paired else "unpaired"
                states[candidate["context"]["state"]][key] += 1
        entry["phaseAdditions"] = states
        for name in METHODS:
            lost = gained = repeat_lost = 0
            for row in rows:
                a, b = (row["methods"][k]["scores"][i] for k in ("phase", name))
                old, new = ({f for f, _ in score["pairs"]} for score in (a, b))
                lost += len(old-new)
                gained += len(new-old)
                repeat_lost += len(set(a["repeatMatches"])-set(b["repeatMatches"]))
            entry[name].update(lostStartsVsPhase=lost, gainedStartsVsPhase=gained,
                               lostRepeatsVsPhase=repeat_lost)
    return totals


def study(folder, *, calibration=False):
    takes = manifest("balanced.json")
    previous = [t for name in ("musicnet.json", "strings.json", "transients.json", "harmonics.json")
                for t in manifest(name)]
    check_takes(takes, previous)
    rows = []
    for take in takes:
        original, other = take["startSeconds"]*RATE, WINDOWS[take["id"]]*RATE
        if abs(other-original) < END:
            raise ValueError("Overlapping passages")
        start = original if calibration else other
        samples, labels = read_take(folder, take, start=start)
        analysis = select(analyze(samples, start), samples, start)
        notes = read_notes(folder, take)
        repeats = reference(notes, start)
        result = evaluate(analysis, labels, repeats, start, samples, methods_to_score=METHODS)
        result["audit50"] = audit(analysis["candidates"], notes, result["methods"]["phase"])
        rows.append(dict(take=take, processed=[start, start+END], scored=[start+FIRST, start+LAST],
                         **result))
    return dict(contract="onset-envelope/1", detector="onset-phase/1", sampleRateHz=RATE,
                role="calibration" if calibration else "evaluation", rmsFloor=FLOOR,
                changeThresholdDb=3, recordings=rows, overall=summarize(rows))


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
