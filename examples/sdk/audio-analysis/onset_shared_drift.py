# SPDX-License-Identifier: MIT
"""Preserve the measured frequency ratio while moving both period candidates."""
import argparse
import json
import math
from pathlib import Path

from onset_adjacent_period import CHECKS, decisions, measure, summarize
from onset_compare import read_take
from onset_double_period import TOLERANCE
from onset_instruments import TAKES
from onset_period_drift import study as local_study
from onset_tone_controls import LONG, MAX_HZ, MIN_HZ

ANCHORS = ("midpoint", "original", "lower")


def shared(samples, original, lower, side):
    """Use local displacements only, without looking at labels or scores."""
    start,end = side["frames"]
    if (type(start) is not int or start < 0 or end-start != LONG or len(samples) != LONG
            or not all(map(math.isfinite,samples)) or not MIN_HZ <= lower < original <= MAX_HZ):
        raise ValueError("Expected finite adjacent window and ordered frequencies")
    shifts = dict.fromkeys(ANCHORS)
    if side["comparable"]:
        a,b = (side[k]["driftCents"] for k in ("original","lower"))
        if not all(abs(x) <= TOLERANCE for x in (a,b)):
            raise ValueError("Unexpected local displacement")
        shifts.update(midpoint=(a+b)/2, original=a, lower=b)
    result = {}
    for anchor,cents in shifts.items():
        if cents is not None:
            factor = 2**(cents/1200)
            high,low = original*factor,lower*factor
            if MIN_HZ <= low < high <= MAX_HZ:
                obs = measure(samples,start,high,low)
                result[anchor] = dict(**obs, shiftCents=cents, originalHz=high, lowerHz=low,
                                      comparable=True)
                continue
        result[anchor] = dict(frames=[start,end], shiftCents=cents, comparable=False,
                              reason="missingMinimum" if cents is None else "outOfRange",
                              votes=dict.fromkeys(CHECKS,False))
    return result


def inspect(folder, clip):
    if not clip["selected"]:
        return dict(clip)
    start,end = clip["requested"]
    program,ids = TAKES[clip["instrument"]]
    if clip["id"] not in ids:
        raise ValueError("Unexpected recording for instrument")
    samples,_ = read_take(folder,dict(clip,program=program),start=start)
    selected = []
    for row in clip["selected"]:
        a,b = row["center"]
        frames = [[a-LONG,a],[b,b+LONG]]
        if (b-a != LONG or a-LONG < start or b+LONG > end
                or [s["frames"] for s in row["neighbors"]] != frames):
            raise ValueError("Incomplete or shifted context")
        sides = [shared(samples[i-start:j-start],row["originalHz"],row["lowerHz"],s)
                 for (i,j),s in zip(frames,row["neighbors"],strict=True)]
        choices = {k:decisions([s[k] for s in sides]) for k in ANCHORS}
        selected.append(dict(row,sharedNeighbors=sides,sharedChooseLow=choices))
    return dict(clip,selected=selected)


def study(folder):
    base = local_study(folder)
    clips = [inspect(folder,c) for c in base["excerpts"]]
    rows = [r for c in clips for r in c["selected"]]
    modes = {k:summarize([dict(r,chooseLow=r["sharedChooseLow"][k]) for r in rows])
             for k in ANCHORS}
    counts = {k:sum(s[k]["comparable"] for r in rows for s in r["sharedNeighbors"])
              for k in ANCHORS}
    return dict(base,contract="onset-shared-drift/1",localContract=base["contract"],
                excerpts=clips,sharedModes=modes,sharedComparable=counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    print(report["sharedComparable"])
    for key,modes in report["sharedModes"].items():
        print(key,modes["both-better"])
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
