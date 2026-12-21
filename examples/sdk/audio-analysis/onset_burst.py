# SPDX-License-Identifier: MIT
"""Measure short edge bursts at proposed onset frames and spectral flux peaks."""
import argparse
import json
import math
from pathlib import Path

from onset_compare import HOP, RATE, SIZE
from onset_growth import METHODS, _recordings, compare
from onset_repeat import aggregate

HALF = 2*HOP - SIZE//2
WIDTH = round(RATE*0.002)
THRESHOLD_DB = 6
FLOOR = 1e-6
EXTRA = ("atFrame", "atPeak", "eitherBurst", "riseFrame", "risePeak")
VARIANTS = METHODS + EXTRA


def burst(samples, frame, *, start=0):
    """Find the strongest 88 first differences in the 740-frame gap, mono 44100 Hz."""
    if type(start) is not int or start < 0 or type(frame) is not int:
        raise ValueError("Invalid source coordinates")
    first, last = frame-2*HALF, frame+2*HALF
    if first < start or last > start+len(samples):
        raise ValueError("Incomplete burst context")
    x = samples[first-start:last-start]
    if not all(map(math.isfinite, x)):
        raise ValueError("Non-finite PCM")

    def power(block):
        return [(a-b)**2 for a,b in zip(block[1:], block)]

    def rms(block):
        return math.sqrt(math.fsum(power(block))/(len(block)-1))

    before, after = rms(x[:HALF]), rms(x[-HALF:])
    energy = power(x[HALF:-HALF])
    total = best = math.fsum(energy[:WIDTH])
    index = 0
    for i in range(WIDTH, len(energy)):
        total += energy[i]-energy[i-WIDTH]
        if total > best:
            best, index = total, i-WIDTH+1
    value = math.sqrt(best/WIDTH)
    gain = 20*math.log10(max(value,FLOOR)/max(before,after,FLOOR))
    rise = 20*math.log10(max(value,FLOOR)/max(before,FLOOR))
    pos = frame-HALF+index
    return dict(frame=frame, frames=[first,last], gap=[frame-HALF,frame+HALF],
                strongest=[pos,pos+WIDTH+1] if value > FLOOR else None,
                beforeRms=before, afterRms=after, burstRms=value, contrastDb=gain,
                passes=gain >= THRESHOLD_DB, riseDb=rise, rises=rise >= THRESHOLD_DB,
                confidence=None)


def detect(analysis, samples, start):
    result = compare(analysis, samples, start)
    added = result["additions"]
    for method, key, rise in (("atFrame","frame","riseFrame"), ("atPeak","peak","risePeak")):
        added[method] = []
        added[rise] = []
        for item in result["candidates"]:
            item[method] = burst(samples, item[key], start=start)
            if item[method]["passes"]:
                added[method].append(item["frame"])
            if item[method]["rises"]:
                added[rise].append(item["frame"])
    added["eitherBurst"] = sorted(set(added["atFrame"]) | set(added["atPeak"]))
    result["controls"] = [burst(samples, f, start=start) for f in result["base"]]
    return result


def study(folder, *, baseline=False):
    rows = _recordings(folder, baseline, detect, VARIANTS)
    for row in rows:
        paired = {f for _,f in row["methods"]["guarded"]["scores"][1]["pairs"]}
        for control in row["controls"]:
            control["matched50"] = control["frame"] in paired
        for check in row["audit50"]:
            for name in EXTRA:
                check[name] = check["frame"] in row["additions"][name]
    return dict(contract="onset-burst/1", detector="onset-phase/1", sampleRateHz=RATE,
                role="baseline" if baseline else "comparison", differenceCount=WIDTH,
                floor=FLOOR, thresholdDb=THRESHOLD_DB, recordings=rows,
                overall=aggregate(rows, VARIANTS))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--baseline", action="store_true")
    args = parser.parse_args()
    report = study(args.folder, baseline=args.baseline)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
