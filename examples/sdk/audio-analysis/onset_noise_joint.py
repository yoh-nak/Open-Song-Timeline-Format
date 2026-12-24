# SPDX-License-Identifier: MIT
"""Fit two nearby stationary upper peaks jointly when sequential projection stalls."""
import argparse
import cmath
import json
import math
from pathlib import Path

from onset_compare import windowed_fft
from onset_noise_covariance import correct_model, select
from onset_noise_grid import compensated, score
from onset_noise_multi import BIN, cases, project, summarize
from onset_noise_peaks import masked_fit
from onset_noise_covariance import FIRST
from onset_string_windows import REVERSE, ROOTS, WINDOW
from onset_tone_controls import LONG, RATE, period


def response(x):
    """Centered Hann main lobe and sidelobes in fractional FFT bins."""
    if abs(x)<1e-9:
        return 1.0
    if abs(abs(x)-1)<1e-9:
        return 0.5
    return math.sin(math.pi*x)/(math.pi*x*(1-x*x))


def fit_pair(samples,anchor):
    """Complex least squares in 13 bins around a sequential peak."""
    k = round(anchor/BIN)
    if k-6 < 1 or k+6 >= LONG//2:
        return None
    bins = windowed_fft(samples,0,WINDOW,REVERSE,ROOTS)
    band = range(k-6,k+7)
    data = [bins[i-1]*(-1)**i*(4/LONG) for i in band]
    power = sum(abs(x)**2 for x in data)
    if power < 1e-16:
        return None
    cache = {}

    def column(f):
        if f not in cache:
            v = [response(f-i) for i in band]
            cache[f] = v,sum(x*x for x in v),sum(x*y for x,y in zip(v,data))
        return cache[f]

    def solve(a,b):
        u,p,x = column(a)
        v,q,y = column(b)
        r = sum(i*j for i,j in zip(u,v))
        det = p*q-r*r
        ca,cb = (q*x-r*y)/det,(p*y-r*x)/det
        error = power-(ca.conjugate()*x+cb.conjugate()*y).real
        return max(0.0,error)/power,a,b,ca,cb

    grid = [k+i/4 for i in range(-12,13)]
    best = min(solve(a,b) for a in grid for b in grid if 0.75<=b-a<=3)
    for step in (0.125,0.0625,0.03125,0.015625,0.0078125):
        a,b = best[1:3]
        best = min(solve(a+i*step,b+j*step) for i in range(-2,3) for j in range(-2,3)
                   if 0.75<=b-a+(j-i)*step<=3)
    error,a,b,ca,cb = best
    if error>0.1 or min(abs(ca),abs(cb))<0.15*max(abs(ca),abs(cb)):
        return None
    return dict(hz=[a*BIN,b*BIN],coefficients=[[c.real,c.imag] for c in (ca,cb)],
                residualFraction=error)


def analyze(samples, *, search_bin=FIRST):
    old = project(samples, search_bin=search_bin)
    result = dict(previous=old["multi"],estimate=old["multi"],stop=old["stop"],
                  removedHz=old["removedHz"],pair=None,confidence=None)
    if old["stop"]!="too-close" or len(old["removedHz"])>2:
        return result
    if max(old["removedHz"])-min(old["removedHz"]) > 3*BIN:
        return result
    pair = fit_pair(samples,old["removedHz"][0])
    if not pair:
        return result
    work = list(samples)
    for hz,parts in zip(pair["hz"],pair["coefficients"]):
        c = complex(*parts)
        omega = math.tau*hz/RATE
        work = [v-(c*cmath.exp(1j*omega*(i-LONG//2))).real for i,v in enumerate(work)]
    model,_ = masked_fit(samples, search_bin=search_bin)
    lag = period(work)
    estimate = select(compensated(work,lag),correct_model(work,lag,model))
    if estimate is not None:
        result.update(estimate=estimate,pair=pair,removedHz=pair["hz"])
    return result


def study():
    rows = []
    for meta,samples in cases():
        obs = analyze(samples)
        hz = meta["expectedHz"]
        found,tones = sorted(obs["removedHz"]),meta["tonesHz"]
        resolved = len(found)==len(tones) and all(abs(x-y)<=BIN/2 for x,y in zip(found,tones))
        rows.append(dict(**meta,**obs,resolved=resolved,baseline=score(hz,obs["previous"]),
                         trial=score(hz,obs["estimate"])))
    return dict(contract="onset-noise-joint/1",sampleRateHz=RATE,channels=1,processed=[0,LONG],
                binHz=BIN,rows=rows,overall=summarize(rows),
                cases={k:summarize([r for r in rows if r["case"]==k])
                       for k in sorted({r["case"] for r in rows})})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
