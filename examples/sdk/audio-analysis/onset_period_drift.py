# SPDX-License-Identifier: MIT
"""Compare fixed periods and local minima in the same adjacent windows."""
import argparse
import json
import math
from pathlib import Path

from onset_adjacent_period import CHECKS, decisions, measure, study as fixed_study, summarize
from onset_compare import read_take
from onset_double_period import TOLERANCE
from onset_instruments import TAKES
from onset_tone_controls import LONG, MIN_HZ, MAX_HZ, period_minima


def nearest(minima, hz):
    """Prefer minimum absolute displacement, then the shorter lag."""
    options = []
    for p in minima:
        drift = 1200*math.log2(p["hz"]/hz)
        if abs(drift) <= TOLERANCE:
            options.append(dict(**p, driftCents=drift))
    return min(options, key=lambda p:(abs(p["driftCents"]),p["lagFrames"]), default=None)


def track(samples, start, original, lower):
    if (type(start) is not int or start < 0 or len(samples) != LONG
            or not MIN_HZ <= lower < original <= MAX_HZ
            or 1200*math.log2(original/lower) <= 2*TOLERANCE):
        raise ValueError("Expected one window and two disjoint in-range search bands")
    minima = list(period_minima(samples))
    high, low = nearest(minima, original), nearest(minima, lower)
    if high is None or low is None:
        return dict(frames=[start,start+LONG], original=high, lower=low, comparable=False,
                    votes=dict.fromkeys(CHECKS, False))
    obs = measure(samples, start, high["hz"], low["hz"])
    return dict(**obs, original=high, lower=low, comparable=True)


def inspect(folder, clip):
    if not clip["selected"]:
        return dict(clip)
    start,end = clip["requested"]
    program, ids = TAKES[clip["instrument"]]
    if clip["id"] not in ids:
        raise ValueError("Unexpected recording for instrument")
    samples,_ = read_take(folder, dict(clip, program=program), start=start)
    selected = []
    for row in clip["selected"]:
        a,b = row["center"]
        expected = [[a-LONG,a],[b,b+LONG]]
        if (b-a != LONG or a-LONG < start or b+LONG > end
                or [s["frames"] for s in row["neighbors"]] != expected):
            raise ValueError("Incomplete or shifted context")
        sides = [track(samples[i-start:j-start], i, row["originalHz"], row["lowerHz"])
                 for i,j in expected]
        selected.append(dict(row, fixedNeighbors=row["neighbors"], fixedChooseLow=row["chooseLow"],
                             neighbors=sides, chooseLow=decisions(sides)))
    return dict(clip, selected=selected)


def study(folder):
    base = fixed_study(folder)
    clips = [inspect(folder, clip) for clip in base["excerpts"]]
    rows = [r for c in clips for r in c["selected"]]
    sides = [s for r in rows for s in r["neighbors"]]
    return dict(base, contract="onset-period-drift/1", fixedContract=base["contract"],
                radiusCents=TOLERANCE, searchHz=[MIN_HZ,MAX_HZ], excerpts=clips,
                adjacentWindows=len(sides), comparable=sum(s["comparable"] for s in sides),
                fixedModes=base["modes"], modes=summarize(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    print(report["comparable"], report["modes"])
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
