# SPDX-License-Identifier: MIT
"""Paired comparison of the dominant frequency floor and Hann window length."""
import argparse
import cmath
import json
import math
from pathlib import Path

from onset_compare import HOP, RATE, SIZE, spectrum, windowed_fft
from onset_harmonics import OFFSETS, supported_partials
from onset_string_gate import passages
from onset_string_harmonics import study as harmonic_study

LONG = 2048
WINDOW = [0.5-0.5*math.cos(2*math.pi*i/LONG) for i in range(LONG)]
REVERSE = [int(f"{i:011b}"[::-1],2) for i in range(LONG)]
ROOTS = [cmath.exp(-2j*math.pi*i/LONG) for i in range(LONG//2)]
METHODS = ("base", "low", "long", "both")


def compare(samples, center):
    """Apply two cutoffs to the same global maximum at each window size."""
    frames = {k:[] for k in METHODS}
    for offset in OFFSETS:
        pos = center+offset*HOP
        if pos-LONG//2 < 0 or pos+LONG//2 > len(samples):
            raise ValueError("Incomplete window")
        short = [math.expm1(x) for x in spectrum(samples,pos-SIZE//2)]
        # Normalize Hann coherent gain to keep the magnitude floor comparable.
        long = [abs(x)*SIZE/LONG for x in windowed_fft(samples,pos-LONG//2,WINDOW,REVERSE,ROOTS)]
        for k,bins,size,low in (("base",short,SIZE,180),("low",short,SIZE,60),
                                ("long",long,LONG,180),("both",long,LONG,60)):
            frames[k].append(supported_partials(bins,size,low))
    result = {}
    for key,windows in frames.items():
        complete = all(windows)
        common = sorted(set.intersection(*(set(w["multiples"]) for w in windows))) if complete else []
        result[key] = dict(windows=windows, complete=complete, common=common)
    selected = "low" if result["low"]["complete"] else "both"
    chosen = result[selected]
    result["fallback"] = dict(selected=selected, complete=chosen["complete"], common=chosen["common"])
    return result


def summarize(items):
    result = {}
    for key in (*METHODS,"fallback"):
        variants = [c["methods"][key] for c in items]
        base = [c["methods"]["base"] for c in items]
        result[key] = dict(total=len(items), complete=sum(v["complete"] for v in variants),
                           gained=sum(v["complete"] and not b["complete"] for b,v in zip(base,variants)),
                           lost=sum(b["complete"] and not v["complete"] for b,v in zip(base,variants)),
                           common=sum(bool(v["common"]) for v in variants))
    return result


def study(folder, audit):
    prior = harmonic_study(folder,audit)
    rows = prior["recordings"]
    for row,(_,start,samples,_) in zip(rows,passages(folder),strict=True):
        for c in row["candidates"]:
            original = c.pop("harmonic")
            c["centers"] = original["centers"]
            c["methods"] = compare(samples,c["frame"]-start)
            if c["methods"]["base"]["windows"] != original["windows"]:
                raise ValueError("Baseline mismatch")
    items = [c for row in rows for c in row["candidates"]]
    return dict(contract="onset-string-windows/1", source=prior["source"], method="height",
                sampleRateHz=RATE, channels=1, toleranceFrames=2*HOP, recordings=rows,
                conditions={k:dict(size=n,lowHz=f,highHz=1500) for k,n,f in
                            zip(METHODS,(SIZE,SIZE,LONG,LONG),(180,60,180,60))},
                fallbackOrder=["low","both"], overall=summarize(items), confidence=None,
                byReason={r:summarize([c for c in items if c["reason"]==r])
                          for r in sorted({c["reason"] for c in items})})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("audit",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    result = study(args.folder,json.loads(args.audit.read_text(encoding="utf8")))
    with args.output.open("x",encoding="utf8") as out:
        json.dump(result,out,allow_nan=False,indent=2)
        out.write("\n")
