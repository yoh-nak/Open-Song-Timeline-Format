# SPDX-License-Identifier: MIT
"""Paired period thresholds on raw annotated string centers."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_balanced import manifest
from onset_compare import END, RATE, read_take, windowed_fft
from onset_string_windows import REVERSE, ROOTS, WINDOW
from onset_harmonics import read_notes
from onset_instruments import STARTS, select
from onset_noise_grid import score
from onset_search_transfer import isolated
from onset_strings import INSTRUMENTS
from onset_tone_controls import LONG, period_minima

SPLITS = {"prior": STARTS, "separate": (END, 2*END)}
LIMITS = (0.2, 0.3, 0.4)
OCTAVES = {"octaveLow", "octaveHigh"}


def dominant(samples):
    """Hann peak with three-bin interpolation. No use of annotation frequency."""
    if len(samples) != LONG or not all(map(math.isfinite, samples)):
        raise ValueError("Expected a finite center")
    mag = [abs(z) for z in windowed_fft(samples, 0, WINDOW, REVERSE, ROOTS)]
    i = max(range(len(mag)), key=mag.__getitem__)
    if i == 0 or i == len(mag)-1 or mag[i] < 1e-8:
        return None
    a, b, c = mag[i-1:i+2]
    return (i+1+2*(c-a)/(a+2*b+c))*RATE/LONG


def choices(minima, peak=None):
    """Compare first crossings with fallback only when the default abstains."""
    def first(limit):
        return next((p for p in minima if p["difference"] < limit), None)

    base = first(0.1)
    result = {"default": base}
    for limit in LIMITS:
        direct = first(limit)
        result[f"direct{limit}"] = direct
        result[f"fallback{limit}"] = base or direct
        agrees = peak and direct and abs(1200*math.log2(direct["hz"]/peak)) <= 50
        result[f"guard{limit}"] = base or (direct if agrees else None)
    return result


def summarize(rows):
    summary = {}
    for name in choices([]):
        pairs = Counter((r["results"]["default"]["outcome"], r["results"][name]["outcome"])
                        for r in rows)
        totals = Counter()
        for (_, new), n in pairs.items():
            totals[new] += n
        summary[name] = dict(outcomes=dict(totals), transitions={a+"->"+b:n for (a,b),n in pairs.items()},
                             recovered=pairs["missing", "within25"],
                             lost=sum(n for (a,b),n in pairs.items() if a=="within25" and b!=a),
                             newOctaves=sum(n for (a,b),n in pairs.items() if a not in OCTAVES and b in OCTAVES))
    return summary


def excerpt(folder, take, start):
    x, _ = read_take(folder, take, start=start)
    rows, gaps = [], []
    cursor = start
    for frame, midi, hz in sorted(isolated(read_notes(folder, take), start)):
        a = frame+LONG
        b = a+LONG
        if cursor > a or b > start+END:
            raise ValueError("Overlapping or invalid centers")
        if cursor < a:
            gaps.append([cursor, a])
        cursor = b
        samples = x[a-start:b-start]
        peak = dominant(samples)
        minima = list(period_minima(samples))
        results = {k: dict(estimate=p, **score(hz, p)) for k,p in choices(minima, peak).items()}
        rows.append(dict(processed=[a,b], midi=midi, dominantHz=peak, expectedHz=hz, results=results))
    if cursor < start+END:
        gaps.append([cursor, start+END])
    return dict(id=take["id"], instrument=take["instrument"], wavSha256=take["wavSha256"],
                csvSha256=take["csvSha256"], requested=[start,start+END], unprocessed=gaps, rows=rows)


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    splits = {}
    for name, starts in SPLITS.items():
        clips = [excerpt(folder, t, s) for t in takes if t["instrument"] in INSTRUMENTS for s in starts]
        rows = [r for c in clips for r in c["rows"]]
        splits[name] = dict(excerpts=clips, total=len(rows), summary=summarize(rows),
                            byInstrument={i:summarize([r for c in clips if c["instrument"]==i
                                                      for r in c["rows"]]) for i in INSTRUMENTS})
        for key, item in splits[name]["summary"].items():
            print(name, key, item["outcomes"], item["recovered"], item["lost"], item["newOctaves"], flush=True)
    return dict(contract="onset-period-limits/1", sampleRateHz=RATE, channels=1, windowFrames=LONG,
                peakToleranceCents=50, defaultLimit=0.1, limits=LIMITS, toleranceCents=25, confidence=None, splits=splits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
