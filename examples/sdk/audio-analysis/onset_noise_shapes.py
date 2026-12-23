# SPDX-License-Identifier: MIT
"""Paired octave-check stress test with colored noise and higher partials."""
import argparse
import json
import math
from pathlib import Path

from onset_noise_grid import (FREQUENCIES, SECOND, SEEDS, compensated, noise, rms,
                              score, signal, summarize)
from onset_tone_controls import LONG, RATE, check_octave, period

SHAPES = {"white":0, "sum":1, "difference":-1}
ORDERS = (0,5,12)
UPPER = 0.42


def background(seed,db,shape):
    """Use the same draw for every shape and match each window's RMS."""
    x = noise(seed,db)
    sign = SHAPES[shape]
    if not sign:
        return x
    y = [v+sign*prev for v,prev in zip(x,[0.0]+x[:-1])]
    scale = rms(x)/rms(y)
    return [v*scale for v in y]


def measure(hz,amp,bg,order):
    samples = signal(hz,amp,bg)
    if order:
        samples = [v+0.5*UPPER*math.sin(math.tau*hz*i/RATE*order)
                   for i,v in enumerate(samples)]
    initial = period(samples)
    checked = check_octave(samples,initial)
    trial = compensated(samples,initial)
    return dict(expectedHz=hz,fundamental=amp,order=order,peak=max(map(abs,samples)),
                noiseRms=rms(bg)*0.5,initial=initial,estimate=checked,compensated=trial,
                raw=score(hz,initial),checked=score(hz,checked),trial=score(hz,trial))


def study():
    rows,cells = [],[]
    for shape in SHAPES:
        for order in ORDERS:
            group = []
            for db in (-30,-20):
                for seed in SEEDS:
                    bg = background(seed,db,shape)
                    for amp in (0.02,0.06):
                        for hz in FREQUENCIES:
                            group.append(dict(shape=shape,seed=seed,noiseDb=db,
                                              **measure(hz,amp,bg,order)))
            rows.extend(group)
            cells.append(dict(shape=shape,order=order,**summarize(group)))
    return dict(contract="onset-noise-shapes/1",sampleRateHz=RATE,channels=1,processed=[0,LONG],
                secondHarmonic=SECOND,upperAmplitude=UPPER,gain=0.5,confidence=None,
                cells=cells,rows=rows,overall=summarize(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
