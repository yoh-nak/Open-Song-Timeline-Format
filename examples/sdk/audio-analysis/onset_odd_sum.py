# SPDX-License-Identifier: MIT
"""Compare sums of linear band powers with same-order window confirmation."""
import argparse
import hashlib
import json
import math
from pathlib import Path

from onset_odd_bands import FLOOR, OFFSET
from onset_odd_repeat import (FREQUENCIES, LEVELS, LONG, ORDERS, RATE, RATIOS, REPEATS,
                              RULES, SEED, cell, confirm, detected, replay)

METHODS = RULES + ("summed", "centerAndSum")


def power_sum(values):
    if not all(math.isfinite(v) and v >= 0 for v in values):
        raise ValueError("Expected finite nonnegative power")
    return math.fsum(values)


def pool(spectra):
    """Keep left and right separate until after summation."""
    if len(spectra)!=3:
        raise ValueError("Expected three spectra")
    start = spectra[0]["frames"][0]
    for i,s in enumerate(spectra):
        if (type(start) is not int or start < 0 or
                s["frames"] != [start+i*LONG,start+(i+1)*LONG] or
                tuple(b["order"] for b in s["bands"]) != ORDERS):
            raise ValueError("Expected contiguous windows with matching harmonic orders")
    bands = []
    for group in zip(*(s["bands"] for s in spectra),strict=True):
        k = group[0]["bin"]
        if any(b["bin"]!=k for b in group):
            raise ValueError("Mismatched frequency bins")
        values = {name:power_sum([b[name] for b in group]) for name in ("left","main","right")}
        bands.append(dict(order=group[0]["order"],bin=k,**values))
    return dict(frames=[start,start+3*LONG],bands=bands,
                totalPower=power_sum([s["totalPower"] for s in spectra]))


def compare(spectra, ratio):
    summed = detected(pool(spectra),ratio)
    previous = confirm(spectra,ratio)
    return dict(previous,summed=summed,centerAndSum=previous["center"] & summed)


def study():
    return dict(contract="onset-odd-sum/1",sampleRateHz=RATE,channels=1,
                frames=[0,3*LONG],windowFrames=LONG,unprocessed=[],seed=SEED,repeats=REPEATS,
                orders=list(ORDERS),ratios=list(RATIOS),confidence=None,relativeFloor=FLOOR,
                window="periodic Hann",sideOffsetBins=OFFSET,bandBins=3,
                cells=[cell(hz,snr,evaluate=compare,rules=METHODS)
                       for snr in LEVELS for hz in FREQUENCIES])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--recordings",type=Path,help="Local onset-odd-bands/1 JSON")
    args = parser.parse_args()
    report = study()
    if args.recordings:
        raw = args.recordings.read_bytes()
        result = replay(json.loads(raw),evaluate=compare,rules=METHODS)
        report["recordings"] = dict(result,sha256=hashlib.sha256(raw).hexdigest())
        print(result["stats"])
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
