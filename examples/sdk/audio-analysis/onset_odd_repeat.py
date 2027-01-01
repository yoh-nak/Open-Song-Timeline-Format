# SPDX-License-Identifier: MIT
"""Test same-order confirmation with independent noise in adjacent windows."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random

from onset_odd_limits import (FREQUENCIES, LONG, ORDERS, PEAK, RATE, RATIOS, REPEATS,
                              SEED, background, detected, recordings, rms, spectrum)

RULES = ("center","either","both")
LEVELS = {40:(-50,-60),20:(-30,-40)}


def windows(hz, snr, trial):
    """Preserve the center control. Extend its sinusoid with separate noise streams."""
    phase = math.tau*random.Random(SEED+trial).random()
    out = []
    for offset in (-1,0,1):
        if not offset:
            out.append(background(hz,snr,trial))
            continue
        rng = random.Random(SEED+(3+offset)*REPEATS+trial)
        tone = [PEAK*math.cos(phase+math.tau*2*hz*(i+offset*LONG)/RATE) for i in range(LONG)]
        noise = [2*rng.random()-1 for _ in tone]
        gain = rms(tone)*10**(-snr/20)/rms(noise)
        out.append([x+gain*n for x,n in zip(tone,noise)])
    return out


def confirm(spectra, ratio):
    if len(spectra)!=3:
        raise ValueError("Expected three windows")
    a,b,c = (detected(s,ratio) for s in spectra)
    return dict(center=b,either=b & (a|c),both=a & b & c)


def cell(hz,snr, *, evaluate=confirm, rules=RULES, envelope=None):
    stats = {str(ratio):{key:dict(falseOrders=0,falseTriplets=0,
             hits=[0,0],newHits=[0,0]) for key in rules} for ratio in RATIOS}
    for trial in range(REPEATS):
        base = windows(hz,snr,trial)
        gains = (1.0,1.0,1.0)
        if envelope is not None:
            base,gains = envelope(hz,trial,base)
        controls = [spectrum(x,i*LONG,hz) for i,x in enumerate(base)]
        nulls = {k:evaluate(controls,k) for k in RATIOS}
        for ratio in RATIOS:
            for key,orders in nulls[ratio].items():
                m = stats[str(ratio)][key]
                m["falseOrders"] += len(orders)
                m["falseTriplets"] += bool(orders)
        phase = math.tau*random.Random(SEED+REPEATS+trial).random()
        for order in ORDERS:
            wave = [PEAK*math.cos(phase+math.tau*order*hz*j/RATE) for j in range(-LONG,2*LONG)]
            for index,db in enumerate(LEVELS[snr]):
                gain = 10**(db/20)
                spectra = [spectrum([v+gains[i]*gain*y for v,y in zip(x,wave[i*LONG:(i+1)*LONG])],
                                    i*LONG,hz) for i,x in enumerate(base)]
                for ratio in RATIOS:
                    for key,orders in evaluate(spectra,ratio).items():
                        m = stats[str(ratio)][key]
                        if order in orders:
                            m["hits"][index] += 1
                            m["newHits"][index] += order not in nulls[ratio][key]
    return dict(hz=hz,snrDb=snr,levelsDb=list(LEVELS[snr]),stats=stats)


def replay(report, *, evaluate=confirm, rules=RULES):
    baseline = recordings(report)
    rows = []
    for group in report["groups"].values():
        for clip in group["excerpts"]:
            for r in clip["selected"]:
                if not r["relaxed"]:
                    continue
                a,b = r["center"]
                spectra = r["oddWindows"]
                if b-a!=LONG or [s["frames"] for s in spectra]!=[[a-LONG,a],[a,b],[b,b+LONG]]:
                    raise ValueError("Missing or shifted neighbors")
                orders = {str(k):{key:sorted(v) for key,v in evaluate(spectra,k).items()}
                          for k in RATIOS}
                rows.append(dict(id=clip["id"],wavSha256=clip["wavSha256"],center=r["center"],
                                 original=r["original"]["outcome"],lower=r["lower"]["outcome"],
                                 orders=orders))
    stats = {}
    for k in map(str,RATIOS):
        stats[k] = {}
        for key in rules:
            chosen = [r for r in rows if r["orders"][k][key]]
            stats[k][key] = dict(changed=len(chosen),
                gained=sum(r["original"]!="within25" and r["lower"]=="within25" for r in chosen),
                lost=sum(r["original"]=="within25" and r["lower"]!="within25" for r in chosen))
        if stats[k]["center"] != baseline["centerOne"][k]:
            raise ValueError("Center replay mismatch")
    return dict(total=baseline["total"],eligible=len(rows),rows=rows,stats=stats)


def study():
    return dict(contract="onset-odd-repeat/1",sampleRateHz=RATE,channels=1,
                frames=[0,3*LONG],windowFrames=LONG,unprocessed=[],seed=SEED,repeats=REPEATS,
                orders=list(ORDERS),ratios=list(RATIOS),confidence=None,
                cells=[cell(hz,snr) for snr in LEVELS for hz in FREQUENCIES])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    parser.add_argument("--recordings",type=Path,help="Local onset-odd-bands/1 JSON")
    args = parser.parse_args()
    report = study()
    if args.recordings:
        raw = args.recordings.read_bytes()
        report["recordings"] = replay(json.loads(raw))
        report["recordings"]["sha256"] = hashlib.sha256(raw).hexdigest()
        print(report["recordings"]["stats"])
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
