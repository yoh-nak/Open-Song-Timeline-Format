# SPDX-License-Identifier: MIT
"""Paired two-sided checks on raw string period retries."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_balanced import manifest
from onset_compare import END, RATE, read_take
from onset_harmonics import read_notes
from onset_instruments import select
from onset_noise_grid import score
from onset_period_limits import SPLITS, choices, dominant
from onset_search_transfer import isolated
from onset_strings import INSTRUMENTS
from onset_tone_controls import LONG, period_minima

METHODS = ("default", "retry", "peak", "temporal", "combined")
TOLERANCE = 50


def agree(left, center, right):
    if not all((left, center, right)):
        return False
    hz = [p["hz"] for p in (left, center, right)]
    return 1200*math.log2(max(hz)/min(hz)) <= TOLERANCE


def observe(samples):
    minima = []
    for p in period_minima(samples):
        minima.append(p)
        if p["difference"] < 0.1:
            break
    return choices(minima, dominant(samples))


def decide(center, left, right):
    base, retry, peak = (center[k] for k in ("default", "fallback0.3", "guard0.3"))
    supported = agree(left, retry, right)
    return dict(default=base, retry=retry, peak=peak,
                temporal=base or (retry if supported else None),
                combined=base or (peak if supported else None))


def analyze(samples, offset):
    """Offset is relative to the excerpt. Never read outside the supplied PCM."""
    if offset < LONG or offset+2*LONG > len(samples):
        raise ValueError("Incomplete context")
    center = observe(samples[offset:offset+LONG])
    left = right = None
    checked = center["default"] is None and center["fallback0.3"] is not None
    if checked:
        left = observe(samples[offset-LONG:offset])["fallback0.3"]
        right = observe(samples[offset+LONG:offset+2*LONG])["fallback0.3"]
    return decide(center, left, right), dict(checked=checked, left=left, right=right)


def excerpt(folder, take, start):
    samples, _ = read_take(folder, take, start=start)
    rows, gaps = [], []
    cursor = start
    for frame, midi, hz in sorted(isolated(read_notes(folder, take), start)):
        a = frame+LONG
        estimates, context = analyze(samples, a-start)
        lo, hi = (frame, frame+3*LONG) if context["checked"] else (a, a+LONG)
        if lo < cursor or hi > start+END:
            raise ValueError("Invalid window ordering")
        if lo > cursor:
            gaps.append([cursor, lo])
        cursor = hi
        results = {k:dict(estimate=p, **score(hz, p)) for k,p in estimates.items()}
        rows.append(dict(center=[a,a+LONG], processed=[lo,hi], context=context,
                         midi=midi, expectedHz=hz, results=results))
    if cursor < start+END:
        gaps.append([cursor,start+END])
    return dict(id=take["id"], instrument=take["instrument"], wavSha256=take["wavSha256"],
                csvSha256=take["csvSha256"], requested=[start,start+END], unprocessed=gaps, rows=rows)


def summarize(rows):
    summary = {}
    for key in METHODS:
        added = Counter(r["results"][key]["outcome"] for r in rows
                        if r["results"]["default"]["outcome"] == "missing")
        summary[key] = dict(matches=added["within25"], other=added["other"],
                            octaveLow=added["octaveLow"], octaveHigh=added["octaveHigh"],
                            missing=added["missing"])
    return summary


def deviations(report):
    """Break down added estimates only. Keep octave errors outside distance bands."""
    result = {}
    for name, split in report["splits"].items():
        bands = {k:Counter() for k in METHODS[1:]}
        for clip in split["excerpts"]:
            for row in clip["rows"]:
                scores = row["results"]
                if scores["default"]["estimate"] is not None:
                    continue
                for method, totals in bands.items():
                    obs = scores[method]
                    outcome = obs["outcome"]
                    if outcome == "missing":
                        continue
                    if outcome == "other":
                        distance = abs(obs["errorCents"])
                        if distance <= 50:
                            outcome = "over25To50"
                        elif distance <= 100:
                            outcome = "over50To100"
                        else:
                            outcome = "over100"
                    totals[outcome] += 1
        result[name] = {k:dict(v) for k,v in bands.items()}
    return result


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    splits = {}
    for name, starts in SPLITS.items():
        clips = [excerpt(folder,t,s) for t in takes if t["instrument"] in INSTRUMENTS for s in starts]
        rows = [r for c in clips for r in c["rows"]]
        splits[name] = dict(excerpts=clips, total=len(rows), summary=summarize(rows),
                            byInstrument={i:summarize([r for c in clips if c["instrument"]==i
                                                      for r in c["rows"]]) for i in INSTRUMENTS})
        print(name, splits[name]["summary"], flush=True)
    return dict(contract="onset-period-context/1", sampleRateHz=RATE, channels=1, windowFrames=LONG,
                defaultLimit=0.1, retryLimit=0.3, agreementCents=TOLERANCE, toleranceCents=25,
                confidence=None, splits=splits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
