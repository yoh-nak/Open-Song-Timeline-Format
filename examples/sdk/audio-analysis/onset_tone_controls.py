# SPDX-License-Identifier: MIT
"""Independent pitch and harmonic-level controls for spectral rank comparisons."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_compare import RATE, windowed_fft
from onset_string_windows import LONG, REVERSE, ROOTS, WINDOW
from onset_string_ranks import compare, ranked

RAMP = 441
BEFORE = (0.6,0.2)
LEVELS = {"steady": BEFORE, "gain": (0.15,0.05), "swap": (0.2,0.6), "weak": (0.02,0.6),
          "pure": (0.6,0.0)}
SHIFTS = (-1200,-100,0,100,1200)
MIN_HZ, MAX_HZ = 80, 700


def synthesize(hz, cents, levels):
    """Two stationary sections joined by a phase-continuous linear ramp."""
    phase = 0.0
    out = []
    for i in range(2*LONG+RAMP):
        t = min(1.0,max(0.0,(i-LONG+1)/(RAMP+1)))
        a,b = [x+t*(y-x) for x,y in zip(BEFORE,levels)]
        out.append(a*math.sin(phase)+b*math.sin(2*phase))
        phase += math.tau*hz*(1+t*(2**(cents/1200)-1))/RATE
    return out


def period(samples):
    """First well-supported local minimum of normalized lag difference."""
    return next((p for p in period_minima(samples) if p["difference"] < 0.1), None)


def period_minima(samples, *, upper_hz=None):
    """Yield interpolated local minima in increasing lag order."""
    if upper_hz is None:
        upper_hz = MAX_HZ
    if not MIN_HZ <= upper_hz <= 1400:
        raise ValueError("Expected a search ceiling from 80 to 1400 Hz")
    if len(samples) != LONG or not all(map(math.isfinite,samples)):
        raise ValueError("Expected one finite 2048-frame window")
    if max(samples)-min(samples) < 1e-8:
        return None
    # Use equal overlap lengths at every lag.
    n = LONG-math.ceil(RATE/MIN_HZ)-1
    a = samples[:n]
    energy = sum(x*x for x in a)
    values = []
    for lag in range(math.floor(RATE/upper_hz)-1,LONG-n+1):
        b = samples[lag:lag+n]
        total = energy+sum(x*x for x in b)
        d = sum((x-y)*(x-y) for x,y in zip(a,b))/total if total else 1.0
        values.append(d)
        if len(values) < 3:
            continue
        left,mid,right = values[-3:]
        if left > mid <= right:
            delay = lag-1+0.5*(left-right)/(left+right-2*mid)
            hz = RATE/delay
            if MIN_HZ <= hz <= upper_hz:
                yield dict(hz=hz,lagFrames=delay,difference=mid)
    return None


def residual(samples,lag):
    """Fractional-delay normalized difference over the same fixed overlap."""
    i = int(lag)
    f = lag-i
    n = LONG-math.ceil(RATE/MIN_HZ)-1
    a = samples[:n]
    b = [(1-f)*x+f*y for x,y in zip(samples[i:i+n],samples[i+1:i+n+1])]
    energy = sum(x*x+y*y for x,y in zip(a,b))
    return sum((x-y)**2 for x,y in zip(a,b))/energy if energy else 1.0


def check_octave(samples,initial):
    if initial is None:
        return None
    lag = initial["lagFrames"]
    first = residual(samples,lag)
    double = residual(samples,2*lag) if initial["hz"]/2 >= MIN_HZ else None
    use_double = double is not None and first >= 0.001 and double < first*0.1
    return dict(hz=initial["hz"]/(2 if use_double else 1),usedDouble=use_double,
                residual=first,doubleResidual=double)


def analyze(samples):
    """Use only PCM, excluding the known transition from both measurements."""
    if len(samples) != 2*LONG+RAMP:
        raise ValueError("Expected two windows and one ramp")
    ranks,periods = [],[]
    for start in (0,LONG+RAMP):
        periods.append(period(samples[start:start+LONG]))
        ranks.append(ranked([abs(x) for x in windowed_fft(samples,start,WINDOW,REVERSE,ROOTS)]))
    checked = [check_octave(samples[i:i+LONG],p) for i,p in zip((0,LONG+RAMP),periods)]
    rank = compare(*ranks) if all(ranks) else None
    shift = raw = None
    if all(periods):
        raw = 1200*math.log2(periods[1]["hz"]/periods[0]["hz"])
        shift = 1200*math.log2(checked[1]["hz"]/checked[0]["hz"])
    return dict(rank=rank,periods=periods,checked=checked,rawCents=raw,shiftCents=shift,confidence=None)


def study():
    rows = []
    for hz in (165,220,330):
        for cents in SHIFTS:
            for name,levels in LEVELS.items():
                estimate = analyze(synthesize(hz,cents,levels))
                shift = estimate["shiftCents"]
                error = None if shift is None else shift-cents
                rows.append(dict(initialHz=hz,expectedCents=cents,level=name,estimate=estimate,
                                 errorCents=error,within25=error is not None and abs(error)<=25))
    summary = {}
    for name in LEVELS:
        subset = [r for r in rows if r["level"]==name]
        raw = [r["estimate"]["rawCents"] for r in subset]
        summary[name] = dict(total=len(subset),within25=sum(r["within25"] for r in subset),
                             rawWithin25=sum(x is not None and abs(x-r["expectedCents"])<=25
                                             for x,r in zip(raw,subset)),
                             missing=sum(r["errorCents"] is None for r in subset),
                             ranks=dict(Counter((r["estimate"]["rank"] or {"kind":"missing"})["kind"] for r in subset)))
    return dict(contract="onset-tone-controls/1",sampleRateHz=RATE,channels=1,
                processed=[[0,LONG],[LONG+RAMP,2*LONG+RAMP]],excluded=[[LONG,LONG+RAMP]],
                initialLevels=BEFORE,finalLevels=LEVELS,summary=summary,rows=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
