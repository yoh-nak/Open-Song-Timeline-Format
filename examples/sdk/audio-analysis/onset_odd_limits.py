# SPDX-License-Identifier: MIT
"""Paired odd-order detection tests against a second harmonic and seeded noise."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random

from onset_odd_bands import FLOOR, LONG, OFFSET, ORDERS, RATE, RATIO, spectrum

FREQUENCIES = tuple((27+d)*RATE/LONG for d in (0,0.25,0.5)) + (582.18,)
SNR = (None,40,20)
LEVELS = (-20,-30,-40,-50,-60,-70,-80,-100,-120)
REPEATS = 16
SEED = 8130
PEAK = 0.5
RATIOS = (1.25,2,RATIO)


def rms(x):
    return math.sqrt(sum(v*v for v in x)/len(x))


def background(hz, snr, trial):
    """Use identical phase and noise draws across levels, orders and SNRs."""
    rng = random.Random(SEED+trial)
    phase = math.tau*rng.random()
    signal = [PEAK*math.cos(phase+math.tau*2*hz*i/RATE) for i in range(LONG)]
    if snr is None:
        return signal
    noise = [2*rng.random()-1 for _ in signal]
    gain = rms(signal)*10**(-snr/20)/rms(noise)
    return [x+gain*n for x,n in zip(signal,noise)]


def detected(window, ratio):
    return {b["order"] for b in window["bands"]
            if b["main"]>max(FLOOR*window["totalPower"],ratio*max(b["left"],b["right"]))}


def cell(hz,snr):
    controls = {str(k):0 for k in RATIOS}
    rows = []
    for trial in range(REPEATS):
        base = background(hz,snr,trial)
        control = spectrum(base,0,hz)
        for ratio in RATIOS:
            controls[str(ratio)] += len(detected(control,ratio))
        phase = math.tau*random.Random(SEED+REPEATS+trial).random()
        baseline = detected(control,RATIO)
        for index,order in enumerate(ORDERS):
            tone = [PEAK*math.cos(phase+math.tau*order*hz*i/RATE) for i in range(LONG)]
            hits = []
            for db in LEVELS:
                gain = 10**(db/20)
                obs = spectrum([x+gain*y for x,y in zip(base,tone)],0,hz)
                if obs["bands"][index]["present"]:
                    hits.append(db)
            rows.append(dict(trial=trial,order=order,
                             controlHit=order in baseline,hitLevelsDb=hits))
    counts = [sum(db in r["hitLevelsDb"] for r in rows) for db in LEVELS]
    paired = [sum(not r["controlHit"] and db in r["hitLevelsDb"] for r in rows) for db in LEVELS]
    return dict(hz=hz,binPosition=hz*LONG/RATE,snrDb=snr,controlChecks=len(rows),
                falseByRatio=controls,hits=counts,newHits=paired,rows=rows)


def recordings(report):
    """Replay only the center-one rule, keeping the original center filter."""
    if report["contract"]!="onset-odd-bands/1" or report["fftFrames"]!=LONG or (
            report["sampleRateHz"]!=RATE or report["sideOffsetBins"]!=OFFSET
            or report["relativeFloor"]!=FLOOR or report["orders"]!=list(ORDERS)
            or report["powerRatio"]!=RATIO or report["bandBins"]!=3
            or report["window"]!="periodic Hann"):
        raise ValueError("Incompatible harmonic report")
    rows = [r for g in report["groups"].values() for c in g["excerpts"] for r in c["selected"]]
    replay = {}
    for ratio in RATIOS:
        changed = gained = lost = 0
        for r in rows:
            if not r["relaxed"]:
                continue
            if len(r["oddWindows"])!=3 or r["oddWindows"][1]["frames"]!=r["center"]:
                raise ValueError("Missing or shifted center")
            if detected(r["oddWindows"][1],ratio):
                changed += 1
                a,b = r["original"]["outcome"],r["lower"]["outcome"]
                gained += a!=b and b=="within25"
                lost += a!=b and a=="within25"
        replay[str(ratio)] = dict(changed=changed,gained=gained,lost=lost)
    reference = report["overall"]["modes"]["centerOne"]
    if any(reference[k]!=v for k,v in replay[str(RATIO)].items()):
        raise ValueError("Center decisions do not match the reference")
    return dict(total=len(rows),centerOne=replay)


def study():
    cells = [cell(hz,snr) for snr in SNR for hz in FREQUENCIES]
    return dict(contract="onset-odd-limits/1",sampleRateHz=RATE,channels=1,frames=[0,LONG],
                unprocessed=[],fftFrames=LONG,window="periodic Hann",orders=list(ORDERS),
                sideOffsetBins=OFFSET,bandBins=3,powerRatio=RATIO,relativeFloor=FLOOR,
                levelsDb=list(LEVELS),secondHarmonicPeak=PEAK,seed=SEED,repeats=REPEATS,
                confidence=None,cells=cells)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--recordings",type=Path,help="Local onset-odd-bands/1 report")
    args = parser.parse_args()
    report = study()
    if args.recordings:
        raw = args.recordings.read_bytes()
        report["recordings"] = recordings(json.loads(raw))
        report["recordings"]["sha256"] = hashlib.sha256(raw).hexdigest()
        print(report["recordings"])
    for c in report["cells"]:
        print(c["snrDb"],c["hz"],c["falseByRatio"],c["hits"],c["newHits"])
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
