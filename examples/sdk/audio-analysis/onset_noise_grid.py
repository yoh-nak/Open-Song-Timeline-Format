# SPDX-License-Identifier: MIT
"""Measure octave errors under independently controlled harmonic and noise levels."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
import random

from onset_tone_controls import LONG, MIN_HZ, RATE, check_octave, period, residual

FREQUENCIES = (165,220,330)
AMPLITUDES = (0.002,0.01,0.02,0.06,0.18)
SECOND = 0.6
NOISE_DB = (None,-50,-40,-30,-20,-10,-6)
SEEDS = (7,19,43)


def rms(x):
    return math.sqrt(sum(v*v for v in x)/len(x))


def noise(seed,db):
    """Match RMS to the nominal second harmonic, independent of fundamental level."""
    if db is None:
        return [0.0]*LONG
    rng = random.Random(seed)
    values = [rng.uniform(-1,1) for _ in range(LONG)]
    scale = SECOND/math.sqrt(2)*10**(db/20)/rms(values)
    return [v*scale for v in values]


def signal(hz,amplitude,background):
    if len(background) != LONG:
        raise ValueError("Expected one noise window")
    out = []
    for i,n in enumerate(background):
        phase = math.tau*hz*i/RATE
        out.append(0.5*(amplitude*math.sin(phase)+SECOND*math.sin(2*phase)+n))
    return out


def compensated(samples,initial):
    """Experimental white-noise subtraction, using PCM alone and no known noise level."""
    if not initial:
        return None
    n = LONG-math.ceil(RATE/MIN_HZ)-1
    # The squared coefficients of the third difference sum to 20.
    variance = sum((a-3*b+3*c-d)**2 for a,b,c,d in
                   zip(samples,samples[1:],samples[2:],samples[3:]))/(20*(LONG-3))
    power = rms(samples[:n])**2
    if not power:
        return None

    def adjusted(delay):
        f = delay-int(delay)
        weight = (1-f)**2+f*f
        # Linear interpolation scales independent noise in the delayed signal.
        fraction = variance*(1+weight)/(2*power)
        return max(0.0,residual(samples,delay)-fraction)

    lag = initial["lagFrames"]
    first = adjusted(lag)
    double = adjusted(2*lag) if initial["hz"]/2 >= MIN_HZ else None
    use_double = double is not None and first >= 0.001 and double < first*0.1
    return dict(hz=initial["hz"]/(2 if use_double else 1),usedDouble=use_double,
                noiseVariance=variance,residual=first,doubleResidual=double)


def score(hz,estimate):
    if estimate is None:
        return dict(errorCents=None,outcome="missing")
    error = 1200*math.log2(estimate["hz"]/hz)
    if abs(error) <= 25:
        outcome = "within25"
    elif abs(error-1200) <= 25:
        outcome = "octaveHigh"
    elif abs(error+1200) <= 25:
        outcome = "octaveLow"
    else:
        outcome = "other"
    return dict(errorCents=error,outcome=outcome)


def summarize(rows):
    def changes(a,b):
        return sum(r[a]["outcome"]!="within25" and r[b]["outcome"]=="within25" for r in rows)
    return dict(total=len(rows),trial=dict(Counter(r["trial"]["outcome"] for r in rows)),
                trialGained=changes("checked","trial"),trialLost=changes("trial","checked"),raw=dict(Counter(r["raw"]["outcome"] for r in rows)),
                checked=dict(Counter(r["checked"]["outcome"] for r in rows)),
                rescued=sum(r["raw"]["outcome"]!="within25" and r["checked"]["outcome"]=="within25"
                            for r in rows),
                lost=sum(r["raw"]["outcome"]=="within25" and r["checked"]["outcome"]!="within25"
                         for r in rows))


def study():
    rows,cells = [],[]
    for db in NOISE_DB:
        backgrounds = [(s,noise(s,db)) for s in (SEEDS if db is not None else (None,))]
        for amp in AMPLITUDES:
            group = []
            for seed,bg in backgrounds:
                for hz in FREQUENCIES:
                    samples = signal(hz,amp,bg)
                    initial = period(samples)
                    checked = check_octave(samples,initial)
                    trial = compensated(samples,initial)
                    group.append(dict(expectedHz=hz,fundamental=amp,noiseDb=db,seed=seed,
                                      peak=max(map(abs,samples)),noiseRms=rms(bg)*0.5,
                                      compensated=trial,trial=score(hz,trial),
                                      initial=initial,estimate=checked,raw=score(hz,initial),
                                      checked=score(hz,checked)))
            rows.extend(group)
            cells.append(dict(fundamental=amp,noiseDb=db,**summarize(group)))
    return dict(contract="onset-noise-grid/1",sampleRateHz=RATE,channels=1,processed=[0,LONG],
                secondHarmonic=SECOND,gain=0.5,confidence=None,cells=cells,rows=rows,
                overall=summarize(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
