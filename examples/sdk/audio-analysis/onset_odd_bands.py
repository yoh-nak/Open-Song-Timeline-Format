# SPDX-License-Identifier: MIT
"""Compare odd harmonics of a lower candidate with equal-width neighboring bands."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_compare import RATE, read_take, windowed_fft
from onset_instruments import TAKES
from onset_string_windows import LONG, WINDOW, REVERSE, ROOTS
from onset_wide_context import analyze as context, centers

ORDERS = (1, 3, 5, 7)
OFFSET = 4
RATIO = 4
FLOOR = 1e-12
MODES = ("relaxed", "centerOne", "centerTwo", "repeatOne", "repeatTwo")


def spectrum(samples, start, hz):
    if (type(start) is not int or start < 0 or len(samples)!=LONG
            or not all(map(math.isfinite,samples)) or not 330 <= hz <= 700):
        raise ValueError("Expected a finite window and a lower candidate in 330–700 Hz")
    bins = windowed_fft(samples,0,WINDOW,REVERSE,ROOTS)
    scale = 2/(LONG*LONG*0.375)
    total = scale*sum(abs(z)**2 for z in bins)

    def power(k):
        # DC omitted by windowed_fft. Sum the three bins centered at k.
        return scale*sum(abs(z)**2 for z in bins[k-2:k+1])

    bands = []
    for order in ORDERS:
        k = round(order*hz*LONG/RATE)
        left,main,right = (power(i) for i in (k-OFFSET,k,k+OFFSET))
        bands.append(dict(order=order,bin=k,left=left,main=main,right=right,
                          present=main>max(RATIO*left,RATIO*right,FLOOR*total)))
    return dict(frames=[start,start+LONG],totalPower=total,bands=bands)


def votes(windows, relaxed):
    if len(windows)!=3:
        raise ValueError("Expected preceding, center and following windows")
    before,center,after = [{b["order"] for b in w["bands"] if b["present"]} for w in windows]
    repeat = center & (before | after)
    return dict(relaxed=relaxed,centerOne=relaxed and bool(center),
                centerTwo=relaxed and len(center)>=2,repeatOne=relaxed and bool(repeat),
                repeatTwo=relaxed and len(repeat)>=2)


def inspect(folder, clip):
    if not clip["selected"]:
        return dict(clip)
    start,end = clip["requested"]
    program,ids = TAKES[clip["instrument"]]
    if clip["id"] not in ids:
        raise ValueError("Unexpected recording")
    pcm,_ = read_take(folder,dict(clip,program=program),start=start)
    rows = []
    for r in clip["selected"]:
        windows = []
        choices = dict.fromkeys(MODES,False)
        if r["candidate"]:
            a,b = r["center"]
            if (b-a!=LONG or a-LONG<start or b+LONG>end or
                    [s["frames"] for s in r["neighbors"]]!=[[a-LONG,a],[b,b+LONG]]):
                raise ValueError("Incomplete adjacent windows")
            windows = [spectrum(pcm[i-start:i-start+LONG],i,r["candidate"]["hz"])
                       for i in (a-LONG,a,b)]
            choices = votes(windows,r["relaxed"])
        rows.append(dict(r,oddWindows=windows,oddChooseLow=choices))
    return dict(clip,selected=rows)


def summarize(rows):
    matches = sum(r["original"]["outcome"]=="within25" for r in rows)
    modes = {}
    for key in MODES:
        pairs = Counter((r["original"]["outcome"],r["lower"]["outcome"])
                        for r in rows if r["oddChooseLow"][key])
        gained = sum(n for (a,b),n in pairs.items() if a!=b and b=="within25")
        lost = sum(n for (a,b),n in pairs.items() if a!=b and a=="within25")
        modes[key] = dict(changed=sum(pairs.values()),gained=gained,lost=lost,
                          falseDrops=pairs["within25","octaveLow"],matches=matches+gained-lost,
                          transitions={a+"->"+b:n for (a,b),n in pairs.items()})
    return dict(total=len(rows),matches=matches,windows=sum(len(r["oddWindows"]) for r in rows),
                modes=modes)


def analyze(folder, base):
    groups = {}
    rows = []
    for name,g in base["groups"].items():
        clips = [inspect(folder,c) for c in g["excerpts"]]
        selected = [r for c in clips for r in c["selected"]]
        rows.extend(selected)
        groups[name] = dict(excerpts=clips,counts=summarize(selected))
    return dict(base,contract="onset-odd-bands/1",contextContract=base["contract"],
                fftFrames=LONG,window="periodic Hann",orders=list(ORDERS),bandBins=3,
                sideOffsetBins=OFFSET,powerRatio=RATIO,relativeFloor=FLOOR,
                groups=groups,overall=summarize(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = analyze(args.folder,context(args.folder,centers(args.folder)))
    print(report["overall"])
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
