# SPDX-License-Identifier: MIT
"""Separate boundary leakage from moving the inner Hann windows."""
import argparse
import json
import math
from statistics import median
from pathlib import Path

from onset_compare import HOP, RATE, SIZE, windowed_fft
from onset_harmonics import supported_partials
from onset_string_gate import passages
from onset_string_harmonics import study as harmonic_study
from onset_string_windows import LONG, WINDOW, REVERSE, ROOTS

HALF = LONG//2
MODES = ("cross", "masked", "split")


def measure(samples, frame, start):
    """All ranges are half-open source frames. The candidate belongs to the right."""
    if frame-start < HALF+4*HOP or start+len(samples)-frame < HALF+4*HOP:
        raise ValueError("Incomplete boundary context")
    result = {}
    cache = {}
    for mode in MODES:
        inner = HALF if mode == "split" else 2*HOP
        windows = []
        for delta in (-4*HOP, -inner, inner, 4*HOP):
            left = frame+delta-HALF
            right = left+LONG
            first, last = left, right
            if mode == "masked":
                if delta < 0:
                    last = min(right,frame)
                else:
                    first = max(left,frame)
            key = (left,first,last)
            if key not in cache:
                block = [0.0]*(first-left)+list(samples[first-start:last-start])+[0.0]*(right-last)
                bins = [abs(x)*SIZE/LONG for x in windowed_fft(block,0,WINDOW,REVERSE,ROOTS)]
                cache[key] = dict(window=[left,right], used=[first,last],
                                  peak=supported_partials(bins,LONG,60))
            windows.append(cache[key])
        peaks = [w["peak"] for w in windows]
        common = sorted(set.intersection(*(set(p["multiples"]) for p in peaks))) if all(peaks) else []
        result[mode] = dict(windows=windows,complete=all(peaks),common=common)
    return result


def summarize(items):
    out = {}
    for mode in MODES:
        pairs = [(c["methods"]["cross"],c["methods"][mode]) for c in items]
        shifts = []
        for a,b in pairs:
            for i in (1,2):
                x,y = a["windows"][i]["peak"],b["windows"][i]["peak"]
                if x and y:
                    shifts.append(abs(1200*math.log2(y["dominantHz"]/x["dominantHz"])))
        out[mode] = dict(total=len(pairs),pairedInnerWindows=len(shifts),
                         medianAbsCents=median(shifts) if shifts else None,
                         maxAbsCents=max(shifts,default=None),
                         over50Cents=sum(x > 50 for x in shifts))
        for key in ("complete","common"):
            out[mode][key] = dict(count=sum(bool(b[key]) for a,b in pairs),
                                  gained=sum(bool(b[key]) and not a[key] for a,b in pairs),
                                  lost=sum(bool(a[key]) and not b[key] for a,b in pairs))
    return out


def study(folder, audit):
    rows = harmonic_study(folder,audit)["recordings"]
    for row,(_,start,samples,_) in zip(rows,passages(folder),strict=True):
        for c in row["candidates"]:
            del c["harmonic"]
            c["methods"] = measure(samples,c["frame"],start)
    items = [c for row in rows for c in row["candidates"]]
    return dict(contract="onset-string-boundary/1",source=audit["contract"],method="height",
                sampleRateHz=RATE,channels=1,toleranceFrames=2*HOP,windowFrames=LONG,
                lowHz=60,highHz=1500,confidence=None,recordings=rows,overall=summarize(items),
                byReason={r:summarize([c for c in items if c["reason"]==r])
                          for r in sorted({c["reason"] for c in items})})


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
