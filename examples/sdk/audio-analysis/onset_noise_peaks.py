# SPDX-License-Identifier: MIT
"""Exclude isolated upper partials from the noise fit without editing the PCM."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
from statistics import median

from onset_compare import windowed_fft
from onset_noise_covariance import COS, FIRST, NORM, correct_model, fit, select
from onset_noise_grid import compensated, rms, score, signal
from onset_noise_shapes import FREQUENCIES, SEEDS, SHAPES, background
from onset_string_windows import REVERSE, ROOTS, WINDOW
from onset_tone_controls import LONG, RATE, period

ORDERS = (0,32,48)
LEVEL = 0.12


def masked_fit(samples, *, search_bin=FIRST):
    if type(search_bin) is not int or not 1 <= search_bin <= FIRST:
        raise ValueError("Invalid peak search bin")
    if len(samples)!=LONG or not all(map(math.isfinite,samples)):
        raise ValueError("Expected one finite 2048-frame window")
    bins = windowed_fft(samples,0,WINDOW,REVERSE,ROOTS)
    powers = [abs(z)**2/NORM for z in bins[search_bin-1:]]
    excluded = set()
    for i,y in enumerate(powers):
        if y <= 1e-14 or (i and y <= powers[i-1]) or (i+1<len(powers) and y <= powers[i+1]):
            continue
        local = powers[max(0,i-16):i+17]
        if y > 40*median(local):
            excluded.update(range(max(0,i-4),min(len(powers),i+5)))
    # Keep the covariance regression above 5 kHz in both searches.
    offset = FIRST-search_bin
    kept = [(x,y) for i,(x,y) in enumerate(zip(COS,powers[offset:],strict=True)) if i+offset not in excluded]
    if len(kept) < len(COS)//2:
        return fit(samples),[]
    mean = sum(x for x,y in kept)/len(kept)
    slope = sum((x-mean)*y for x,y in kept)/sum((x-mean)**2 for x,y in kept)
    variance = max(0.0,sum(y for x,y in kept)/len(kept)-slope*mean)
    model = dict(variance=variance,covariance=max(-variance,min(variance,slope))/2)
    return model,[i+search_bin for i in sorted(excluded)]


def suppress(samples,excluded, *, search_bin=FIRST):
    """Project one isolated, stationary high-band sinusoid out of a private copy."""
    if not excluded:
        return samples,None
    bins = windowed_fft(samples,0,WINDOW,REVERSE,ROOTS)
    k = max(excluded,key=lambda i:abs(bins[i-1]))
    if k <= search_bin or k >= LONG//2-1:
        return samples,None
    # Three-bin Hann interpolation, then a weighted complex projection.
    a,b,c = [abs(z) for z in bins[k-2:k+1]]
    pos = k+2*(c-a)/(a+2*b+c)
    omega = math.tau*pos/LONG
    basis = [complex(math.cos(omega*i),math.sin(omega*i)) for i in range(LONG)]
    coef = 2*sum(w*x*z.conjugate() for w,x,z in zip(WINDOW,samples,basis))/sum(WINDOW)
    return [x-(coef*z).real for x,z in zip(samples,basis)],pos*RATE/LONG


def analyze(samples):
    initial = period(samples)
    white = compensated(samples,initial)
    original = fit(samples)
    masked,excluded = masked_fit(samples)
    before,after = [select(white,correct_model(samples,initial,m)) for m in (original,masked)]
    copy,tone = suppress(samples,excluded)
    projected = after
    if tone is not None:
        lag = period(copy)
        projected = select(compensated(copy,lag),correct_model(copy,lag,masked))
    return dict(initial=initial,original=original,masked=masked,excludedBins=excluded,
                removedHz=tone,projected=projected,
                before=before,after=after)


def summarize(rows):
    b,a = [[r[k]["outcome"] for r in rows] for k in ("baseline","trial")]
    p = [r["projection"]["outcome"] for r in rows]
    return dict(total=len(rows),projection=dict(Counter(p)),
                projectionGained=sum(x!="within25" and y=="within25" for x,y in zip(b,p)),
                projectionLost=sum(x=="within25" and y!="within25" for x,y in zip(b,p)),
                baseline=dict(Counter(b)),trial=dict(Counter(a)),
                gained=sum(x!="within25" and y=="within25" for x,y in zip(b,a)),
                lost=sum(x=="within25" and y!="within25" for x,y in zip(b,a)),
                maskedWindows=sum(bool(r["excludedBins"]) for r in rows),
                medianAbsoluteDb={k:median(abs(r[k]) for r in rows if r[k] is not None)
                                  for k in ("beforeDb","afterDb")})


def study():
    rows = []
    for shape in SHAPES:
        for db in (-30,-20):
            for seed in SEEDS:
                bg = background(seed,db,shape)
                target = (0.5*rms(bg))**2
                for amp in (0.02,0.06):
                    for hz in FREQUENCIES:
                        base = signal(hz,amp,bg)
                        for order in ORDERS:
                            x = [v+0.5*LEVEL*math.sin(math.tau*hz*i/RATE*order)
                                 for i,v in enumerate(base)]
                            obs = analyze(x)
                            errors = [10*math.log10(m["variance"]/target) if m["variance"] else None
                                      for m in (obs["original"],obs["masked"])]
                            rows.append(dict(shape=shape,noiseDb=db,seed=seed,fundamental=amp,
                                             expectedHz=hz,order=order,noisePower=target,
                                             beforeDb=errors[0],afterDb=errors[1],**obs,
                                             projection=score(hz,obs["projected"]),
                                             baseline=score(hz,obs["before"]),trial=score(hz,obs["after"])))
    return dict(contract="onset-noise-peaks/1",sampleRateHz=RATE,channels=1,processed=[0,LONG],
                fitBins=[FIRST,LONG//2],upperAmplitude=LEVEL,gain=0.5,confidence=None,
                rows=rows,overall=summarize(rows),
                byOrder=[dict(order=o,**summarize([r for r in rows if r["order"]==o])) for o in ORDERS])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
