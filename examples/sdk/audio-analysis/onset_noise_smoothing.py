# SPDX-License-Identifier: MIT
"""Evaluate centered noise smoothing against the isolated center band only."""
import argparse
from collections import defaultdict
import json
import math
from pathlib import Path
from statistics import median, stdev

from onset_local_noise import LONG, ORDERS, error_db, study as local_study

LIMIT_DB = 6
RATIO = 10**(LIMIT_DB/10)
METHODS = ("single","mean","triangular","limited")


def smooth(powers):
    """Accept a neighbor only within ±6 dB of the center; no reference data."""
    if len(powers)!=3 or not all(math.isfinite(v) and v>=0 for v in powers):
        raise ValueError("Expected three finite nonnegative powers")
    a,b,c = powers
    accepted = [b]+[v for v in (a,c) if b/RATIO <= v <= b*RATIO]
    return dict(single=b,mean=sum(v/3 for v in powers),triangular=a/4+b/2+c/4,
                limited=sum(v/len(accepted) for v in accepted)),len(accepted)-1


def evaluate(trial):
    windows = trial["windows"]
    if (len(windows)!=3 or any(w["frames"]!=[i*LONG,(i+1)*LONG] or
            tuple(b["order"] for b in w["local"])!=ORDERS for i,w in enumerate(windows))):
        raise ValueError("Expected contiguous windows and matching orders")
    results = []
    for bands in zip(*(w["local"] for w in windows),strict=True):
        center = bands[1]
        if any(b["bin"]!=center["bin"] for b in bands):
            raise ValueError("Mismatched frequency bins")
        powers = [b["power"] for b in bands]
        estimates,count = smooth(powers)
        ref = center["referencePower"]
        if not math.isfinite(ref) or ref<0:
            raise ValueError("Invalid reference power")
        results.append(dict(order=center["order"],bin=center["bin"],inputPower=powers,
                            acceptedNeighbors=count,referencePower=ref,estimates=estimates,
                            errorsDb={k:error_db(v,ref) for k,v in estimates.items()}))
    return dict(hz=trial["hz"],trial=trial["trial"],bands=results)


def metrics(trials):
    stats = {}
    for method in METHODS:
        errors = []
        by_band = defaultdict(list)
        for t in trials:
            for b in t["bands"]:
                e = b["errorsDb"][method]
                if e is not None:
                    errors.append(e)
                power = b["estimates"][method]
                if power>0:
                    by_band[t["hz"],b["order"]].append(10*math.log10(power))
        spread = [stdev(v) for v in by_band.values() if len(v)>1]
        absolute = sorted(map(abs,errors))
        stats[method] = dict(count=len(errors),medianSignedDb=median(errors) if errors else None,
            medianAbsDb=median(absolute) if errors else None,
            p90AbsDb=absolute[math.ceil(0.9*len(errors))-1] if errors else None,
            spreadCount=len(spread),medianTrialStdDb=median(spread) if spread else None)
    return stats


def analyze(base):
    if base["contract"]!="onset-local-noise/1" or base["windowFrames"]!=LONG:
        raise ValueError("Expected local noise windows")
    groups = []
    for g in base["groups"]:
        trials = [evaluate(t) for t in g["trials"]]
        groups.append(dict(g,trials=trials,metrics=metrics(trials)))
    return dict(base,contract="onset-noise-smoothing/1",sourceContract=base["contract"],
                processedCenter=[LONG,2*LONG],lookaheadFrames=LONG,limitDb=LIMIT_DB,groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = analyze(local_study())
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
