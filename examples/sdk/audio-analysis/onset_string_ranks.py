# SPDX-License-Identifier: MIT
"""Check reciprocal spectral peak ranks when moving string onset windows."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_compare import RATE, SIZE, windowed_fft
from onset_string_windows import LONG, REVERSE, ROOTS, WINDOW
from onset_string_gate import passages
from onset_string_boundary import study as boundary_study
from onset_harmonics import supported_partials


def ranked(bins):
    """Rank strict local maxima of the positive spectrum, excluding DC and Nyquist."""
    peaks = [i for i in range(1,len(bins)-1) if bins[i-1] < bins[i] > bins[i+1]]
    peaks.sort(key=lambda i: (-bins[i],i))
    return [dict(bin=i+1,rank=rank,relativeDb=20*math.log10(bins[i]/bins[peaks[0]]))
            for rank,i in enumerate(peaks,1)]


def compare(a,b):
    """Only non-overlapping ±1-bin neighborhoods can support a rank reversal."""
    if not a or not b:
        raise ValueError("Missing local maximum")
    gap = abs(a[0]["bin"]-b[0]["bin"])
    def rival(peaks,target):
        return next((p for p in peaks[1:] if abs(p["bin"]-target)<=1),None)
    old = rival(a,b[0]["bin"]) if gap >= 3 else None
    new = rival(b,a[0]["bin"]) if gap >= 3 else None
    if gap <= 1:
        kind = "nearby"
    elif old and new and old["relativeDb"] < 0 and new["relativeDb"] < 0:
        kind = "reversal"
    else:
        kind = "unresolved"
    return dict(kind=kind,gapBins=gap,crossLeader=a[0],splitLeader=b[0],
                splitRivalInCross=old,crossRivalInSplit=new)


def inspect(samples,start,candidate,index):
    pair = [candidate["methods"][k]["windows"][index] for k in ("cross","split")]
    if not all(w["peak"] for w in pair):
        return None
    ranks = []
    for w in pair:
        left,right = w["window"]
        if right-left != LONG or left < start or right > start+len(samples):
            raise ValueError("Invalid source range")
        bins = [abs(z)*SIZE/LONG for z in windowed_fft(samples,left-start,WINDOW,REVERSE,ROOTS)]
        if supported_partials(bins,LONG,60) != w["peak"]:
            raise ValueError("Boundary peak mismatch")
        ranks.append(ranked(bins))
    x,y = [w["peak"]["dominantHz"] for w in pair]
    delta = 1200*math.log2(y/x)
    return dict(frame=candidate["frame"],reason=candidate["reason"],side="before" if index==1 else "after",
                crossRange=pair[0]["window"],splitRange=pair[1]["window"],crossHz=x,splitHz=y,
                shiftCents=delta,over50=abs(delta)>50,**compare(*ranks))


def summarize(items):
    return {key:dict(Counter(c["kind"] for c in items if c["over50"]==flag))
            for key,flag in (("over50",True),("atMost50",False))}


def study(folder,audit):
    prior = boundary_study(folder,audit)
    rows = []
    for row,(_,start,samples,_) in zip(prior["recordings"],passages(folder),strict=True):
        pairs,missing = [],[]
        for c in row["candidates"]:
            for index in (1,2):
                entry = inspect(samples,start,c,index)
                if entry is None:
                    missing.append(dict(frame=c["frame"],side="before" if index==1 else "after"))
                else:
                    pairs.append(entry)
        rows.append(dict(take=row["take"],processed=row["processed"],scored=row["scored"],
                         pairs=pairs,unpaired=missing))
    items = [p for row in rows for p in row["pairs"]]
    return dict(contract="onset-string-ranks/1",source=prior["contract"],sampleRateHz=RATE,
                channels=1,windowFrames=LONG,binHz=RATE/LONG,method=prior["method"],
                toleranceFrames=prior["toleranceFrames"],confidence=None,recordings=rows,
                overall=summarize(items),unpaired=sum(len(r["unpaired"]) for r in rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("audit",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    result = study(args.folder,json.loads(args.audit.read_text(encoding="utf8")))
    with args.output.open("x",encoding="utf8") as out:
        json.dump(result,out,allow_nan=False,indent=2)
        out.write("\n")
