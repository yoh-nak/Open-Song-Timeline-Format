# SPDX-License-Identifier: MIT
"""Estimate three-bin noise power from neighboring bands and audit against isolated noise."""
import argparse
import json
import math
from pathlib import Path
import random
from statistics import median

from onset_odd_bands import OFFSET, spectrum
from onset_odd_normalized import PROFILES
from onset_odd_repeat import FREQUENCIES, LEVELS, LONG, ORDERS, PEAK, RATE, REPEATS, SEED, rms, windows

COLORS = ("white","difference")


def estimate(samples,start,hz):
    """Estimates use only mixture sidebands, never the isolated reference."""
    obs = spectrum(samples,start,hz)
    local = []
    for b in obs["bands"]:
        left,right = b["left"],b["right"]
        if not all(math.isfinite(x) and x>=0 for x in (left,right)):
            raise ValueError("Invalid band power")
        local.append(dict(order=b["order"],bin=b["bin"],left=left,right=right,
                          power=(left+right)/2))
    return dict(frames=obs["frames"],local=local,pooledPower=math.fsum(b["power"] for b in local)/len(local))


def sources(hz,snr,trial,color):
    """Recover the exact paired noise draw before applying per-window gains."""
    if color not in COLORS:
        raise ValueError("Unknown noise shape")
    phase = math.tau*random.Random(SEED+trial).random()
    for i,x in enumerate(windows(hz,snr,trial)):
        tone = [PEAK*math.cos(phase+math.tau*2*hz*(j+(i-1)*LONG)/RATE) for j in range(LONG)]
        noise = [v-t for v,t in zip(x,tone)]
        if color=="difference":
            delta = [v-noise[j-1] for j,v in enumerate(noise)]
            scale = rms(noise)/rms(delta)
            noise = [v*scale for v in delta]
        yield tone,noise


def error_db(power,reference):
    if power==0 or reference==0:
        return None
    return 10*(math.log10(power)-math.log10(reference))


def inspect(hz,sources_,levels,fixed):
    rows = []
    for i,((tone,noise),db) in enumerate(zip(sources_,levels,strict=True)):
        gain = 10**(db/20)
        n = noise if fixed else [gain*v for v in noise]
        mixture = [gain*t+v for t,v in zip(tone,n)]
        obs = estimate(mixture,i*LONG,hz)
        isolated = spectrum(n,i*LONG,hz)
        obs["noiseMeanSquare"] = rms(n)**2
        for band,ref in zip(obs["local"],isolated["bands"],strict=True):
            band["referencePower"] = ref["main"]
            band["localErrorDb"] = error_db(band["power"],ref["main"])
            band["pooledErrorDb"] = error_db(obs["pooledPower"],ref["main"])
        rows.append(obs)
    return rows


def metrics(traces):
    result = {}
    for method in ("local","pooled"):
        key = method+"ErrorDb"
        errors = [b[key] for trace in traces for w in trace for b in w["local"] if b[key] is not None]
        spans = []
        for trace in traces:
            for bands in zip(*(w["local"] for w in trace),strict=True):
                values = [b[key] for b in bands]
                if len(values)==3 and None not in values:
                    spans.append(max(values)-min(values))
        signed = {}
        for order in ORDERS:
            sample = [b[key] for trace in traces for w in trace for b in w["local"]
                      if b["order"]==order and b[key] is not None]
            signed[str(order)] = median(sample) if sample else None
        absolute = sorted(map(abs,errors))
        result[method] = dict(count=len(errors),signedByOrderDb=signed,medianSignedDb=median(errors) if errors else None,
            medianAbsDb=median(absolute) if errors else None,
            p90AbsDb=absolute[math.ceil(0.9*len(errors))-1] if errors else None,
            spanCount=len(spans),medianErrorSpanDb=median(spans) if spans else None)
    return result


def study():
    groups = []
    for color in COLORS:
        for snr in LEVELS:
            draws = [(hz,t,list(sources(hz,snr,t,color))) for hz in FREQUENCIES for t in range(REPEATS)]
            for profile,levels in PROFILES.items():
                for fixed in ((False,True) if profile!="flat" else (False,)):
                    trials = [dict(hz=hz,trial=t,windows=inspect(hz,data,levels,fixed))
                              for hz,t,data in draws]
                    traces = [r["windows"] for r in trials]
                    groups.append(dict(color=color,snrDb=snr,profile=profile,gainDb=list(levels),
                                       fixedNoise=fixed,metrics=metrics(traces),trials=trials))
            print(color,snr,flush=True)
    return dict(contract="onset-local-noise/1",sampleRateHz=RATE,channels=1,frames=[0,3*LONG],
                unprocessed=[],windowFrames=LONG,window="periodic Hann",bandBins=3,
                sideOffsetBins=OFFSET,orders=list(ORDERS),seed=SEED,repeats=REPEATS,
                secondHarmonicPeak=PEAK,unit="linear mean square",confidence=None,groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
