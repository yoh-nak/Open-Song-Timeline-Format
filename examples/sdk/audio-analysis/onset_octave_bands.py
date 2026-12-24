# SPDX-License-Identifier: MIT
"""Trace odd and even harmonic bands through octave conflicts at a 256-frame hop."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_balanced import manifest
from onset_boundary_validation import gaps
from onset_ceiling_context import EXTRA
from onset_compare import END, RATE, SIZE, complex_spectrum, read_take
from onset_half_period import POWER_RATIO
from onset_instruments import select
from onset_pitch_ceiling import BLOCKS, excerpt
from onset_tone_controls import LONG

STEP = SIZE//4
MODES = ("center", "sparse", "dense", "flanks")


def column(samples, offset, low):
    """Sum three non-overlapping FFT bins per order, in linear mean-square units."""
    bins = complex_spectrum(samples,offset)
    scale = 2/(SIZE*SIZE*0.375)
    powers = []
    for order in range(1,9):
        k = round(order*low*SIZE/RATE)
        powers.append(scale*sum(abs(z)**2 for z in bins[k-2:k+1]))
    odd, even = sum(powers[::2]), sum(powers[1::2])
    return dict(powers=powers, odd=odd, even=even,
                lowEvidence=odd > POWER_RATIO*even if even > 0 else None)


def majority(columns):
    """Require a strict majority of all scheduled windows, including gaps."""
    return sum(c["lowEvidence"] is True for c in columns)*2 > len(columns)


def flanks(columns):
    """Exploratory: prefer low only if odd power dominates on both outer thirds."""
    if len(columns) != 21:
        raise ValueError("Expected 21 spectral columns")
    return all(sum(c["odd"] > c["even"] for c in group) >= 4
               for group in (columns[:7], columns[-7:]))


def trace(samples, start, low):
    if (len(samples)!=3*LONG or not all(map(math.isfinite,samples))
            or not 300 <= low <= 700 or start < 0):
        raise ValueError("Expected finite three-window PCM and a lower octave candidate")
    columns = [dict(frames=[start+i,start+i+SIZE], **column(samples,i,low))
               for i in range(0,len(samples)-SIZE+1,STEP)]
    mid = len(columns)//2
    sparse = [columns[i] for i in (mid-LONG//STEP,mid,mid+LONG//STEP)]
    return dict(columns=columns, lowVotes=sum(c["lowEvidence"] is True for c in columns),
                chooseLow=dict(center=majority([columns[mid]]),sparse=majority(sparse),
                               dense=majority(columns),flanks=flanks(columns)))


def inspect(folder,take,block):
    clip = excerpt(folder,take,block)
    start,end = clip["requested"]
    pcm = None
    spans = []
    for r in clip["rows"]:
        a,b = r["processed"]
        r["center"] = [a,b]
        results = r["results"]
        if r["conflict"] is not None:
            if pcm is None:
                pcm,_ = read_take(folder,take,start=start)
            lo,hi = a-LONG,b+LONG
            if lo < start or hi > end:
                raise ValueError("Incomplete spectral context")
            r["trace"] = trace(pcm[lo-start:hi-start],lo,results["700"]["estimate"]["hz"])
            r["processed"] = [lo,hi]
        for mode in MODES:
            lower = "trace" in r and r["trace"]["chooseLow"][mode]
            results[mode] = results["700" if lower else "1400"]
        spans.append(r["processed"])
    clip["unprocessed"] = gaps(start,end,spans)
    return clip


def summarize(rows):
    stats = {}
    for key in ("1400", *MODES):
        pairs = Counter((r["results"]["1400"]["outcome"],r["results"][key]["outcome"]) for r in rows)
        stats[key] = dict(matches=sum(n for (a,b),n in pairs.items() if b=="within25"),
                          gained=sum(n for (a,b),n in pairs.items() if a!="within25" and b=="within25"),
                          lost=sum(n for (a,b),n in pairs.items() if a=="within25" and b!="within25"),
                          transitions={a+"->"+b:n for (a,b),n in pairs.items()})
    return dict(total=len(rows), conflicts=sum("trace" in r for r in rows), modes=stats)


def compare_votes(report):
    """Cross window selection and power ratio on the same stored columns."""
    if report["contract"] != "onset-octave-bands/1":
        raise ValueError("Expected octave band report")
    out = {}
    for name, group in report["groups"].items():
        counts = {}
        for ratio in (POWER_RATIO, 1.0):
            for rule in ("all","outer"):
                changes = Counter()
                for clip in group["excerpts"]:
                    for row in clip["rows"]:
                        if "trace" not in row:
                            continue
                        columns = row["trace"]["columns"]
                        if len(columns) != 21:
                            raise ValueError("Incomplete band trace")
                        parts = [columns] if rule == "all" else [columns[:7],columns[-7:]]
                        if all(sum(c["odd"] > ratio*c["even"] and (ratio == 1.0 or c["even"] > 0)
                                   for c in part)
                               > len(part)/2 for part in parts):
                            results = row["results"]
                            changes[results["1400"]["outcome"]+"->"+results["700"]["outcome"]] += 1
                counts[f"{rule}-{ratio}"] = dict(changes)
        out[name] = counts
    return out


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    groups = {}
    for name in ("prior","extra"):
        clips = []
        for take in takes:
            blocks = BLOCKS.get(take["instrument"],()) if name=="prior" else EXTRA.get(take["id"],())
            clips.extend(inspect(folder,take,i) for i in blocks)
        rows = [r for c in clips for r in c["rows"]]
        groups[name] = dict(excerpts=clips,overall=summarize(rows),
                            high=summarize([r for r in rows if r["expectedHz"]>700]))
        for key in ("overall","high"):
            s = groups[name][key]
            print(name,key,s["total"],s["conflicts"],
                  {k:(m["matches"],m["gained"],m["lost"]) for k,m in s["modes"].items()},flush=True)
    return dict(contract="onset-octave-bands/1",sampleRateHz=RATE,channels=1,window="periodic Hann",
                fftFrames=SIZE,hopFrames=STEP,orders=list(range(1,9)),powerRatio=POWER_RATIO,
                flankWindows=7,flankPowerRatio=1.0,scoreToleranceCents=25,confidence=None,groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
