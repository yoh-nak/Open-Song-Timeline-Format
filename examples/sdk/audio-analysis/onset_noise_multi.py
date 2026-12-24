# SPDX-License-Identifier: MIT
"""Compare single and repeated upper-band projections for offline pitch analysis."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_noise_covariance import FIRST, correct_model, select
from onset_noise_grid import compensated, score, signal
from onset_noise_peaks import LEVEL, masked_fit, suppress
from onset_noise_shapes import FREQUENCIES, SEEDS, SHAPES, background
from onset_tone_controls import LONG, RATE, period

BIN = RATE/LONG
LIMIT = 3


def project(samples, *, search_bin=FIRST):
    """Re-detect the strongest remaining peak. Keep the initial noise fit fixed."""
    model,excluded = masked_fit(samples, search_bin=search_bin)
    work = samples
    tones = []
    first = None
    stop = "limit"
    for i in range(LIMIT):
        if i:
            _,excluded = masked_fit(work, search_bin=search_bin)
        candidate,hz = suppress(work,excluded, search_bin=search_bin)
        if hz is None:
            stop = "no-peak" if not excluded else "edge"
            break
        if any(abs(hz-old)<1.5*BIN for old in tones):
            stop = "too-close"
            break
        tones.append(hz)
        work = candidate
        if not i:
            first = work

    def estimate(x):
        lag = period(x)
        return select(compensated(x,lag),correct_model(x,lag,model))

    multi = estimate(work)
    single = estimate(first) if len(tones)>1 else multi
    return dict(removedHz=tones,stop=stop,single=single,multi=multi,confidence=None)


def fixtures(hz):
    a = 32*hz
    return {"control":[], "single":[a], "wide":[a,48*hz],
            "adjacent":[a,33*hz], "triple":[a,40*hz,48*hz],
            "twoBins":[a,a+2*BIN], "oneBin":[a,a+BIN]}


def summarize(rows):
    old,new = [[r[k]["outcome"] for r in rows] for k in ("baseline","trial")]
    return dict(total=len(rows),baseline=dict(Counter(old)),trial=dict(Counter(new)),
                gained=sum(x!="within25" and y=="within25" for x,y in zip(old,new)),
                lost=sum(x=="within25" and y!="within25" for x,y in zip(old,new)),
                resolved=sum(r["resolved"] for r in rows),
                stops=dict(Counter(r["stop"] for r in rows)))


def cases():
    for shape in SHAPES:
        for db in (-30,-20):
            for seed in SEEDS:
                bg = background(seed,db,shape)
                for amp in (0.02,0.06):
                    for hz in FREQUENCIES:
                        base = signal(hz,amp,bg)
                        for name,tones in fixtures(hz).items():
                            samples = list(base)
                            for tone in tones:
                                samples = [x+0.5*LEVEL*math.sin(math.tau*tone*i/RATE)
                                           for i,x in enumerate(samples)]
                            yield dict(shape=shape,noiseDb=db,seed=seed,fundamental=amp,
                                       expectedHz=hz,case=name,tonesHz=tones),samples


def study():
    rows = []
    for meta,samples in cases():
        hz,tones = meta["expectedHz"],meta["tonesHz"]
        obs = project(samples)
        found = sorted(obs["removedHz"])
        resolved = len(found)==len(tones) and all(abs(x-y)<=0.5*BIN for x,y in zip(found,tones))
        rows.append(dict(**meta,resolved=resolved,peak=max(map(abs,samples)),**obs,
                         baseline=score(hz,obs["single"]),trial=score(hz,obs["multi"])))
    return dict(contract="onset-noise-multi/1",sampleRateHz=RATE,channels=1,processed=[0,LONG],
                binHz=BIN,maxPeaks=LIMIT,upperAmplitude=LEVEL,gain=0.5,rows=rows,
                overall=summarize(rows),cases={k:summarize([r for r in rows if r["case"]==k])
                                              for k in fixtures(FREQUENCIES[0])})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
