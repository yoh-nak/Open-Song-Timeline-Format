# SPDX-License-Identifier: MIT
"""Test fixed center periods on disjoint neighboring windows of the same note."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_boundary_validation import gaps
from onset_compare import RATE, read_take
from onset_double_period import study as double_period
from onset_instruments import TAKES
from onset_half_period import POWER_RATIO, evidence
from onset_tone_controls import LONG, MIN_HZ, residual

CHECKS = ("better", "strong", "harmonic")
POLICIES = {"either":any, "both":all}


def measure(samples, start, original, lower, *, upper_hz=700):
    """Hold both measured lags fixed. Never use the score to select a period."""
    if (type(start) is not int or start < 0 or len(samples) != LONG
            or not all(map(math.isfinite, samples))
            or upper_hz not in (700, 1400) or lower > 700
            or not MIN_HZ <= lower < original <= upper_hz):
        raise ValueError("Expected one finite window and ordered center frequencies")
    obs = evidence(samples, lower)
    a = residual(samples, RATE/original)
    b = obs["fullResidual"]
    better = b < a
    strong = b < a/2
    return dict(frames=[start,start+LONG], originalResidual=a, lowerResidual=b,
                odd=obs["odd"], even=obs["even"],
                votes=dict(better=better, strong=strong,
                           harmonic=strong and obs["odd"] > POWER_RATIO*obs["even"]))


def decisions(sides):
    if len(sides) != 2:
        raise ValueError("Expected both neighbors")
    return {policy+"-"+key:combine(side["votes"][key] for side in sides)
            for policy,combine in POLICIES.items() for key in CHECKS}


def inspect(folder, clip):
    start, end = clip["requested"]
    samples = None
    selected = []
    spans = []
    for r in clip["rows"]:
        a,b = r["processed"]
        spans.append([a,b])
        alt = r["alternative"]
        if not alt or not alt["choose"]["supported"]:
            continue
        if b-a != LONG or a-LONG < start or b+LONG > end:
            raise ValueError("Incomplete adjacent windows")
        if samples is None:
            program, ids = TAKES[clip["instrument"]]
            if clip["id"] not in ids:
                raise ValueError("Unexpected recording for instrument")
            samples,_ = read_take(folder, dict(clip, program=program), start=start)
        high, low = r["wide"]["hz"], alt["estimate"]["hz"]
        sides = [measure(samples[i-start:i-start+LONG], i, high, low) for i in (a-LONG,b)]
        spans.extend(s["frames"] for s in sides)
        selected.append(dict(center=[a,b], originalHz=high, lowerHz=low, neighbors=sides,
                             chooseLow=decisions(sides), expectedHz=r["expectedHz"],
                             original=r["results"]["1400"], lower=r["results"]["supported"]))
    identity = {k:clip[k] for k in ("id","instrument","wavSha256","csvSha256","requested")}
    return dict(**identity, centers=[r["processed"] for r in clip["rows"]],
                selected=selected, unprocessed=gaps(start,end,spans))


def summarize(rows):
    result = {}
    for mode in ("center", *(p+"-"+k for p in POLICIES for k in CHECKS)):
        pairs = Counter((r["original"]["outcome"],r["lower"]["outcome"]) for r in rows
                        if mode=="center" or r["chooseLow"][mode])
        result[mode] = dict(changed=sum(pairs.values()),
                            gained=sum(n for (a,b),n in pairs.items() if a!=b and b=="within25"),
                            lost=sum(n for (a,b),n in pairs.items() if a!=b and a=="within25"),
                            transitions={a+"->"+b:n for (a,b),n in pairs.items()})
    return result


def study(folder):
    base = double_period(folder)
    clips = [inspect(folder,c) for g in base["groups"].values() for c in g["excerpts"]]
    rows = [r for c in clips for r in c["selected"]]
    return dict(contract="onset-adjacent-period/1", centerContract=base["contract"],
                sampleRateHz=RATE, channels=1, windowFrames=LONG, offsetsFrames=[-LONG,LONG],
                strongRatio=0.5, oddEvenPowerRatio=POWER_RATIO, scoreToleranceCents=25,
                confidence=None, baseline=base["overall"], excerpts=clips, modes=summarize(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    print(report["modes"])
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
