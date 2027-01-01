# SPDX-License-Identifier: MIT
"""Compare linear and normalized band sums under step changes in gain."""
import argparse
from functools import partial
import hashlib
import json
import math
from pathlib import Path
import random

from onset_odd_repeat import (FREQUENCIES, LEVELS, LONG, ORDERS, PEAK, RATE, RATIOS,
                              REPEATS, SEED, cell, detected, replay)
from onset_odd_sum import FLOOR, OFFSET, pool

PROFILES = {"flat":(0,0,0), "rise":(-24,-12,0), "accent":(-24,0,-24)}
METHODS = ("center","summed","normalized")


def shape(hz,trial,base, *, levels, fixed_noise):
    """Apply the same gain to both partials. Optionally leave the noise unchanged."""
    gains = tuple(10**(db/20) for db in levels)
    phase = math.tau*random.Random(SEED+trial).random()
    out = []
    for i,(x,g) in enumerate(zip(base,gains,strict=True)):
        if fixed_noise:
            out.append([v+(g-1)*PEAK*math.cos(phase+math.tau*2*hz*(j+(i-1)*LONG)/RATE)
                        for j,v in enumerate(x)])
        else:
            out.append([g*v for v in x])
    return out,gains


def normalize(window, *, minimum_power=0.0):
    """Silent windows contribute zero. Never divide a nonzero band by zero."""
    total = window["totalPower"]
    if not math.isfinite(total) or total < 0:
        raise ValueError("Invalid window power")
    if not math.isfinite(minimum_power) or minimum_power < 0:
        raise ValueError("Invalid normalization floor")
    denominator = max(total,minimum_power)
    bands = []
    for b in window["bands"]:
        values = {}
        for key in ("left","main","right"):
            power = b[key]
            if not 0 <= power <= total:
                raise ValueError("Invalid band power")
            values[key] = power/denominator if total else 0.0
        bands.append(dict(order=b["order"],bin=b["bin"],**values))
    return dict(frames=window["frames"],bands=bands,totalPower=total/denominator if total else 0.0)


def compare(spectra,ratio):
    linear = pool(spectra)
    normalized = pool([normalize(s) for s in spectra])
    return dict(center=detected(spectra[1],ratio),summed=detected(linear,ratio),
                normalized=detected(normalized,ratio))


def run_grid(evaluate, rules):
    groups = []
    for name,levels in PROFILES.items():
        for fixed in ((False,True) if name!="flat" else (False,)):
            envelope = partial(shape,levels=levels,fixed_noise=fixed)
            cells = [cell(hz,snr,evaluate=evaluate,rules=rules,envelope=envelope)
                     for snr in LEVELS for hz in FREQUENCIES]
            groups.append(dict(profile=name,gainDb=list(levels),fixedNoise=fixed,cells=cells))
            print(name,fixed,flush=True)
    return dict(sampleRateHz=RATE,channels=1,
                frames=[0,3*LONG],windowFrames=LONG,unprocessed=[],seed=SEED,repeats=REPEATS,
                orders=list(ORDERS),ratios=list(RATIOS),confidence=None,relativeFloor=FLOOR,
                window="periodic Hann",sideOffsetBins=OFFSET,bandBins=3,groups=groups)


def study():
    return dict(contract="onset-odd-normalized/1",**run_grid(compare,METHODS))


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
