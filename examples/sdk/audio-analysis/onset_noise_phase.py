# SPDX-License-Identifier: MIT
"""Paired amplitude and phase controls for the close-peak pitch estimator."""
import argparse
import cmath
from collections import Counter
import json
import math
from pathlib import Path
from statistics import median

from onset_noise_grid import score, signal
from onset_noise_joint import analyze
from onset_noise_multi import BIN, LEVEL
from onset_noise_shapes import FREQUENCIES, SHAPES, background
from onset_tone_controls import LONG, RATE

RATIOS = (1.0,0.5,0.25,0.125)
PHASES = (0,90,180,270)


def add_pair(base,hz,gap,ratio,degrees):
    """Lower tone fixed at harmonic 32. Phase refers to source frame zero."""
    if len(base)!=LONG or gap not in (1,2) or ratio not in RATIOS or degrees not in PHASES:
        raise ValueError("Expected a complete grid window and supported controls")
    tones = [32*hz,32*hz+gap*BIN]
    samples = list(base)
    for f,amp,phase in zip(tones,(LEVEL,LEVEL*ratio),(0,math.radians(degrees))):
        samples = [x+0.5*amp*math.sin(math.tau*f*i/RATE+phase) for i,x in enumerate(samples)]
    return samples,tones


def pair_errors(pair,tones,ratio,degrees):
    """Compare only matched joint fits. Undo the frame-1024 phase reference."""
    if not pair or any(abs(x-y)>BIN/2 for x,y in zip(pair["hz"],tones,strict=True)):
        return None
    a,b = [complex(*c)*cmath.exp(-1j*math.tau*f*(LONG//2)/RATE)
           for c,f in zip(pair["coefficients"],pair["hz"],strict=True)]
    relative = b/a
    return dict(ratioDb=20*math.log10(abs(relative)/ratio),
                phaseDeg=math.remainder(math.degrees(cmath.phase(relative))-degrees,360))


def review(obs):
    """Flag octave disagreements on imbalanced fits without choosing by truth."""
    pair = obs["pair"]
    a,b = obs["previous"],obs["estimate"]
    if not pair or not a or not b:
        return False
    levels = [abs(complex(*c)) for c in pair["coefficients"]]
    jump = abs(1200*math.log2(b["hz"]/a["hz"]))
    return 3*min(levels)<max(levels) and abs(jump-1200)<=50


def summarize(rows):
    errors = [r["pairErrors"] for r in rows if r["pairErrors"] is not None]
    a,b = [[r[k]["outcome"] for r in rows] for k in ("baseline","trial")]
    return dict(total=len(rows),review=sum(r["review"] for r in rows),baseline=dict(Counter(a)),trial=dict(Counter(b)),
                gained=sum(x!="within25" and y=="within25" for x,y in zip(a,b)),
                lost=sum(x=="within25" and y!="within25" for x,y in zip(a,b)),
                joint=sum(r["pair"] is not None for r in rows),matched=len(errors),
                medianAbsolute={k:median(abs(e[k]) for e in errors) if errors else None
                                for k in ("ratioDb","phaseDeg")})


def run(seed):
    rows = []
    for shape in SHAPES:
        bg = background(seed,-20,shape)
        for amp in (0.02,0.06):
            for hz in FREQUENCIES:
                base = signal(hz,amp,bg)
                for gap in (1,2):
                    for ratio in RATIOS:
                        for phase in PHASES:
                            x,tones = add_pair(base,hz,gap,ratio,phase)
                            obs = analyze(x)
                            rows.append(dict(shape=shape,fundamental=amp,expectedHz=hz,gapBins=gap,
                                             ratio=ratio,phaseDeg=phase,tonesHz=tones,**obs,
                                             review=review(obs),pairErrors=pair_errors(obs["pair"],tones,ratio,phase),
                                             baseline=score(hz,obs["previous"]),trial=score(hz,obs["estimate"])))
    return dict(contract="onset-noise-phase/1",sampleRateHz=RATE,channels=1,processed=[0,LONG],
                seed=seed,noiseDb=-20,binHz=BIN,lowerAmplitude=LEVEL,gain=0.5,rows=rows,
                overall=summarize(rows),cells=[dict(ratio=r,phaseDeg=p,**summarize(
                    [x for x in rows if x["ratio"]==r and x["phaseDeg"]==p]))
                    for r in RATIOS for p in PHASES])


def study():
    report = run(7)
    report["additional"] = run(101)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
