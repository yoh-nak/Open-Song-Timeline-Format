# SPDX-License-Identifier: MIT
"""Estimate lag-one noise covariance from a high band for octave checks."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_compare import windowed_fft
from onset_noise_grid import compensated, rms, score, signal
from onset_noise_shapes import FREQUENCIES, ORDERS, SEEDS, SHAPES, UPPER, background
from onset_string_windows import REVERSE, ROOTS, WINDOW
from onset_tone_controls import LONG, MIN_HZ, RATE, period, residual

LOW = 5000
FIRST = math.ceil(LOW*LONG/RATE)
COS = [math.cos(math.tau*k/LONG) for k in range(FIRST,LONG//2)]
MEAN = sum(COS)/len(COS)
SS = sum((x-MEAN)**2 for x in COS)
NORM = sum(x*x for x in WINDOW)


def fit(samples):
    """Fit power = variance + 2 * covariance * cos(omega) above 5 kHz."""
    if len(samples)!=LONG or not all(map(math.isfinite,samples)):
        raise ValueError("Expected one finite 2048-frame window")
    bins = windowed_fft(samples,0,WINDOW,REVERSE,ROOTS)
    powers = [abs(z)**2/NORM for z in bins[FIRST-1:]]
    slope = sum((x-MEAN)*y for x,y in zip(COS,powers,strict=True))/SS
    variance = max(0.0,sum(powers)/len(powers)-slope*MEAN)
    return dict(variance=variance,covariance=max(-variance,min(variance,slope))/2)


def correct(samples,initial):
    if not initial:
        return None
    return correct_model(samples,initial,fit(samples))


def correct_model(samples,initial,model):
    """Apply the same residual correction to an explicitly supplied noise fit."""
    if not initial:
        return None
    n = LONG-math.ceil(RATE/MIN_HZ)-1
    power = rms(samples[:n])**2
    if not power:
        return None

    def adjusted(lag):
        f = lag-int(lag)
        weight = (1-f)**2+f*f
        expected = (1+weight)*model["variance"]+2*f*(1-f)*model["covariance"]
        return max(0.0,residual(samples,lag)-expected/(2*power))

    lag = initial["lagFrames"]
    first = adjusted(lag)
    double = adjusted(2*lag) if initial["hz"]/2 >= MIN_HZ else None
    use = double is not None and first >= 0.001 and double < first*0.1
    return dict(**model,hz=initial["hz"]/(2 if use else 1),usedDouble=use,
                residual=first,doubleResidual=double)


def select(old,new):
    """Retain the white-noise method when fitted correlation is weak."""
    if new is None or not new["variance"]:
        return old
    return new if abs(new["covariance"]) >= 0.25*new["variance"] else old


def summarize(rows):
    a,b = [[r[key]["outcome"] for r in rows] for key in ("baseline","trial")]
    full = [r["unconditional"]["outcome"] for r in rows]
    return dict(total=len(rows),unconditional=dict(Counter(full)),baseline=dict(Counter(a)),trial=dict(Counter(b)),
                gained=sum(x!="within25" and y=="within25" for x,y in zip(a,b)),
                lost=sum(x=="within25" and y!="within25" for x,y in zip(a,b)))


def run(seeds):
    rows = []
    for shape in SHAPES:
        for order in ORDERS:
            for db in (-30,-20):
                for seed in seeds:
                    bg = background(seed,db,shape)
                    for amp in (0.02,0.06):
                        for hz in FREQUENCIES:
                            samples = signal(hz,amp,bg)
                            if order:
                                samples = [v+0.5*UPPER*math.sin(math.tau*hz*i/RATE*order)
                                           for i,v in enumerate(samples)]
                            initial = period(samples)
                            old = compensated(samples,initial)
                            new = correct(samples,initial)
                            rows.append(dict(shape=shape,order=order,noiseDb=db,seed=seed,
                                             fundamental=amp,expectedHz=hz,initial=initial,
                                             previous=old,estimate=new,baseline=score(hz,old),
                                             unconditional=score(hz,new),trial=score(hz,select(old,new))))
    return dict(contract="onset-noise-covariance/1",sampleRateHz=RATE,channels=1,
                processed=[0,LONG],fitBins=[FIRST,LONG//2],confidence=None,rows=rows,
                overall=summarize(rows),cells=[dict(shape=s,order=o,**summarize(
                    [r for r in rows if r["shape"]==s and r["order"]==o]))
                    for s in SHAPES for o in ORDERS])


def study():
    report = run(SEEDS)
    report["additional"] = run((101,211,307))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
