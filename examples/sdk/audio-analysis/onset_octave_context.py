# SPDX-License-Identifier: MIT
"""Replay flagged octave disagreements with paired temporal counterexamples."""
import argparse
import cmath
from collections import Counter
import json
import math
from pathlib import Path

from onset_noise_grid import SECOND, score, signal
from onset_noise_joint import analyze
from onset_noise_multi import BIN, LEVEL
from onset_noise_phase import add_pair, review
from onset_noise_shapes import background
from onset_tone_controls import LONG, RATE
from onset_string_windows import WINDOW

# Multipliers for the lower two partials of each neighboring window.
SCENES = {"steady":(1,1),"down":(2,1),"up":(1,2),"briefLow":(2,2)}


def neighbor(row,seed,side,multiple,amp, *, carrier="harmonic"):
    """Keep upper interference fixed. Align phase at the nearest center boundary."""
    hz = row["expectedHz"]
    if carrier == "harmonic":
        carrier = 32*hz
    bg = background(seed+side,-20,row["shape"])
    values = []
    for i,n in enumerate(bg):
        t = i+side*LONG
        position = t*multiple if side<0 else LONG+i*multiple
        phase = math.tau*hz*position/RATE
        upper = math.tau*(carrier or 0)*t/RATE
        other = math.tau*((carrier or 0)+row["gapBins"]*BIN)*t/RATE+math.radians(row["phaseDeg"])
        values.append(0.5*(amp*math.sin(phase)+SECOND*math.sin(2*phase)+n+
                           (0 if carrier is None else LEVEL)*(math.sin(upper)+row["ratio"]*math.sin(other))))
    return values


def vote(center,left,right):
    """Return a diagnostic candidate only on unambiguous two-sided support."""
    if not review(center) or not left or not right:
        return None
    return support(center,left,right)


def support(center,left,right):
    """Compare a supplied two-frequency probe with both neighbors."""
    if not left or not right:
        return None
    def near(a,b):
        return abs(1200*math.log2(a["hz"]/b["hz"]))<=50
    if not near(left,right):
        return None
    matches = [k for k in ("previous","estimate") if near(center[k],left) and near(center[k],right)]
    return matches[0] if len(matches)==1 else None


def evidence(samples,center):
    """Measure both candidate frequencies without using the expected pitch."""
    if len(samples)!=LONG or not all(map(math.isfinite,samples)):
        raise ValueError("Expected a finite center window")
    if not review(center):
        return None
    return contrast(samples,center)


def contrast(samples,center):
    """Hann magnitude ratio for two candidates, independent of the review trigger."""
    if len(samples)!=LONG or not all(map(math.isfinite,samples)):
        raise ValueError("Expected a finite center window")
    low,high = sorted(("previous","estimate"),key=lambda k:center[k]["hz"])
    def magnitude(key):
        omega = math.tau*center[key]["hz"]/RATE
        return abs(sum(w*x*cmath.exp(-1j*omega*i) for i,(w,x) in enumerate(zip(WINDOW,samples))))
    a,b = magnitude(low),magnitude(high)
    if min(a,b)<1e-12:
        return None
    return dict(lower=low,ratioDb=20*math.log10(a/b))


def guard(choice,local):
    if not choice or not local:
        return None
    # A weak but visible lower peak contradicts an upper-only interpretation.
    if choice!=local["lower"] and local["ratioDb"]>=-40:
        return None
    return choice


def summarize(rows):
    return dict(total=len(rows),guarded=dict(Counter(r["guarded"]["outcome"] for r in rows)),
                support=dict(Counter(r["vote"] or "abstain" for r in rows)),
                outcomes=dict(Counter(r["candidate"]["outcome"] for r in rows)))


def study(report):
    if report["contract"]!="onset-noise-phase/1":
        raise ValueError("Expected phase grid")
    rows = []
    for block in (report,report["additional"]):
        seed = block["seed"]
        if (block["sampleRateHz"],block["channels"],block["noiseDb"],block["processed"])!=(RATE,1,-20,[0,LONG]):
            raise ValueError("Incompatible phase grid")
        for i,r in enumerate(block["rows"]):
            if not r["review"]:
                continue
            hz,amp = r["expectedHz"],r["fundamental"]
            base = signal(hz,amp,background(seed,-20,r["shape"]))
            x,_ = add_pair(base,hz,r["gapBins"],r["ratio"],r["phaseDeg"])
            center = analyze(x)
            if not review(center) or any(center[k]!=r[k] for k in ("previous","estimate","pair")):
                raise ValueError("Center replay mismatch")
            local = evidence(x,center)
            # Matched negative control for the spectral test only, using fixed candidate frequencies.
            high,_ = add_pair(signal(hz,0,background(seed,-20,r["shape"])),hz,r["gapBins"],r["ratio"],r["phaseDeg"])
            control = evidence(high,center)
            for strength,level in (("same",amp),("strong",0.18)):
                neighbors = {(s,m):analyze(neighbor(r,seed,s,m,level))["estimate"]
                             for s in (-1,1) for m in (1,2)}
                for scene,(a,b) in SCENES.items():
                    left,right = neighbors[-1,a],neighbors[1,b]
                    choice = vote(center,left,right)
                    selected = guard(choice,local)
                    rows.append(dict(local=local,control=control,selected=selected,
                                     guarded=score(hz,center[selected] if selected else None),
                                     seed=seed,index=i,expectedHz=hz,scene=scene,strength=strength,
                                     neighborAmplitude=level,left=left,right=right,center=center,
                                     vote=choice,candidate=score(hz,center[choice] if choice else None)))
    return dict(contract="onset-octave-context/1",lowerThresholdDb=-40,noiseDb=-20,source=report["contract"],sampleRateHz=RATE,
                channels=1,frames=[[0,LONG],[LONG,2*LONG],[2*LONG,3*LONG]],toleranceCents=50,
                confidence=None,rows=rows,groups={k:{s:summarize(
                    [r for r in rows if r["strength"]==k and r["scene"]==s])
                    for s in SCENES} for k in ("same","strong")})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    result = study(json.loads(args.phase.read_text(encoding="utf8")))
    with args.output.open("x",encoding="utf8") as out:
        json.dump(result,out,allow_nan=False,indent=2)
        out.write("\n")
