# SPDX-License-Identifier: MIT
"""Separate estimator disagreements from an explicit octave stress probe."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_noise_grid import score, signal
from onset_noise_joint import analyze
from onset_noise_phase import add_pair, review
from onset_noise_shapes import SHAPES, background
from onset_octave_context import contrast, guard, neighbor, support
from onset_tone_controls import LONG, RATE, MAX_HZ, MIN_HZ
from onset_compare import windowed_fft
from onset_string_windows import WINDOW, REVERSE, ROOTS

SCENES = {"steady":(True,True),"enter":(False,True),
          "leave":(True,False),"brief":(False,False)}


def probe(samples):
    """Pair a measured spectral maximum with its suboctave. No reference pitch input."""
    if len(samples)!=LONG or not all(map(math.isfinite,samples)):
        raise ValueError("Expected a complete center window")
    mags = [abs(z) for z in windowed_fft(samples,0,WINDOW,REVERSE,ROOTS)]
    i = max(range(len(mags)),key=mags.__getitem__)
    if i==0 or i==len(mags)-1 or mags[i]<1e-8:
        return None
    a,b,c = mags[i-1:i+2]
    hz = (i+1+2*(c-a)/(a+2*b+c))*RATE/LONG
    if not 2*MIN_HZ<=hz<=MAX_HZ:
        return None
    return dict(previous=dict(hz=hz/2),estimate=dict(hz=hz))


def symmetric(choice,local):
    """Require spectral support on the same side as the temporal vote."""
    if not choice or not local:
        return None
    return choice if (choice==local["lower"])==(local["ratioDb"]>=-40) else None


def summarize(rows):
    return {k:dict(Counter(r[k]["outcome"] for r in rows)) for k in ("original","symmetric")}


def study():
    centers = []
    for seed in (37,59,113):
        for shape in SHAPES:
            bg = background(seed,-20,shape)
            for hz in (147,196,293):
                for gap in (1,2):
                    for phase in (0,90,180,270):
                        params = dict(expectedHz=hz,gapBins=gap,ratio=0.25,phaseDeg=phase,shape=shape)
                        sides = {(side,upper):analyze(neighbor(params,seed,side,1,0 if upper else 0.18))["estimate"]
                                 for side in (-1,1) for upper in (False,True)}
                        for upper in (True,False):
                            base = signal(hz,0 if upper else 0.02,bg)
                            x,_ = add_pair(base,hz,gap,0.25,phase)
                            target = hz*2 if upper else hz
                            obs = analyze(x)
                            pair = probe(x)
                            local = contrast(x,pair) if pair else None
                            scenes = {}
                            for scene,(a,b) in SCENES.items():
                                left,right = sides[-1,a==upper],sides[1,b==upper]
                                choice = support(pair,left,right) if pair else None
                                old,new = guard(choice,local),symmetric(choice,local)
                                scenes[scene] = dict(left=left,right=right,vote=choice,
                                    original=score(target,pair[old] if old else None),
                                    symmetric=score(target,pair[new] if new else None))
                            centers.append(dict(seed=seed,shape=shape,gapBins=gap,phaseDeg=phase,
                                upper=upper,expectedHz=target,review=review(obs),
                                native=score(target,obs["estimate"]),probe=pair,local=local,scenes=scenes))
    groups = {}
    for upper,name in ((True,"upper"),(False,"lower")):
        rows = [r for r in centers if r["upper"]==upper]
        groups[name] = dict(total=len(rows),review=sum(r["review"] for r in rows),
                            native=dict(Counter(r["native"]["outcome"] for r in rows)),
                            scenes={s:summarize([r["scenes"][s] for r in rows]) for s in SCENES})
    return dict(contract="onset-octave-probe/1",sampleRateHz=RATE,channels=1,noiseDb=-20,
                frames=[[0,LONG],[LONG,2*LONG],[2*LONG,3*LONG]],thresholdDb=-40,
                confidence=None,centers=centers,groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
