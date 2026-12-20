# SPDX-License-Identifier: MIT
"""Compare three onset timestamps on the second 12 seconds of six solo recordings."""
import argparse
import json
import math
from pathlib import Path

from onset_compare import END, FIRST, HOP, LAST, RATE, SIZE, flux_peaks, read_take
from onset_timing import SHIFT, timing

START = END
CELL = HOP//2


def refine(samples, scores, peak, start):
    """Locate a sharp step or the quietest cell near the foot of a spectral rise."""
    index = (peak-SIZE//2)//HOP-1
    # The peak picker provides eight hops of context in each direction.
    foot = index
    while foot > index-4 and scores[foot-1] < scores[foot]:
        foot -= 1
        if scores[foot] <= scores[index]*0.25:
            break
    anchor = peak-(index-foot)*HOP
    positions = range(peak-4*HOP, peak+HOP-CELL+1, CELL)
    levels = [(pos, math.sqrt(sum(x*x for x in samples[pos:pos+CELL])/CELL))
              for pos in positions]
    high = max(level for _, level in levels)
    # A sharp attack can occur after the FFT center because of window lookahead.
    for (before, low), (pos, level) in zip(levels, levels[1:]):
        if level > 3*low and level >= 0.5*high:
            threshold = max(3*low, level*0.25)
            frame = next(f for f in range(pos, pos+CELL) if abs(samples[f]) >= threshold)
            reason = "energy-step"
            break
    else:
        before, low = min(((p, v) for p, v in levels if abs(p-anchor) <= HOP),
                          key=lambda pair: (pair[1], abs(pair[0]-anchor)))
        frame = before+CELL
        reason = "spectral-foot"
    return dict(peak=start+peak, frame=start+frame, method=reason,
                evidence=dict(spectralFoot=start+anchor, peakFlux=scores[index],
                              footFlux=scores[foot], lowCell=[start+before, start+before+CELL],
                              lowRms=low, maxRms=high), confidence=None)


def evaluate(samples, labels, start):
    if len(samples) != END or any(not start+FIRST <= f < start+LAST for f in labels):
        raise ValueError("Expected a complete passage and source-frame labels inside scoring bounds")
    peaks, scores = flux_peaks(samples)
    events = [refine(samples, scores, peak, start) for peak in peaks]
    raw = [event["peak"] for event in events]
    local = [event["frame"] for event in events]
    methods = {name: timing(labels, hits, offset, start=start)
               for name, hits, offset in (("raw", raw, 0), ("fixed", raw, SHIFT), ("local", local, 0))}
    # No uniform offset applies to the individual estimates.
    methods["local"]["offsetFrames"] = None
    # Freeze the raw ±50 ms assignments to expose gains caused solely by re-pairing.
    by_peak = dict(zip(raw, local))
    wins = losses = ties = 0
    for reference, peak in methods["raw"]["scores"][1]["pairs"]:
        delta = abs(by_peak[peak]-reference)-abs(peak+SHIFT-reference)
        wins += delta < 0
        losses += delta > 0
        ties += delta == 0
    return dict(reference=labels, events=events, methods=methods,
                localVsFixedOnRawPairs=dict(better=wins, worse=losses, equal=ties))


def aggregate(rows):
    """Pool counts across takes, without matching across recording boundaries."""
    totals = {}
    for name in ("raw", "fixed", "local"):
        scores = []
        for index, tolerance in enumerate((2*HOP, 5*HOP)):
            values = [r["methods"][name]["scores"][index] for r in rows]
            tp, fp, fn = (sum(s[k] for s in values) for k in ("tp", "fp", "fn"))
            total = 2*tp+fp+fn
            scores.append(dict(toleranceFrames=tolerance, tp=tp, fp=fp, fn=fn,
                               f1=2*tp/total if total else None))
        totals[name] = scores
    return dict(starts=sum(len(row["reference"]) for row in rows), methods=totals,
                localVsFixedOnRawPairs={key: sum(r["localVsFixedOnRawPairs"][key] for r in rows)
                                        for key in ("better", "worse", "equal")})


def study(folder):
    rows = []
    for name in ("musicnet.json", "strings.json"):
        manifest = json.loads(Path(__file__).with_name(name).read_text(encoding="utf8"))
        for take in manifest["takes"]:
            samples, labels = read_take(folder, take, start=START)
            rows.append(dict(take=take, **evaluate(samples, labels, START)))
    groups = {}
    for row in rows:
        groups.setdefault(row["take"]["instrument"], []).append(row)
    return dict(contract="onset-refinement/1", detector="log-flux/1", sampleRateHz=RATE,
                processed=[START, START+END], scored=[START+FIRST, START+LAST], recordings=rows,
                overall=aggregate(rows), byInstrument={k: aggregate(v) for k, v in groups.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    result = study(args.folder)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(result, out, allow_nan=False, indent=2)
        out.write("\n")
