# SPDX-License-Identifier: MIT
"""Compare emerging spectral peaks with fixed partial growth on the same attacks."""
import argparse
import json
import math
from pathlib import Path

from onset_compare import HOP, RATE, SIZE
from onset_growth import METHODS, OFFSETS, _recordings, _spectra, compare
from onset_repeat import aggregate

VARIANTS = METHODS + ("emerging", "either")
MIN_GAIN_DB = 12
RELATIVE_DB = -30


def emergence(samples, frame, *, start=0):
    """Measure persistent post-attack local maxima on normalized 44.1 kHz mono PCM."""
    if type(start) is not int or start < 0 or type(frame) is not int:
        raise ValueError("Invalid source coordinates")
    left, spectra = _spectra(samples, frame, start)
    # Hann coherent gain is 1/2. Convert positive-frequency magnitudes to amplitude.
    a, b, c, d = [[4*abs(z)/SIZE for z in w] for w in spectra]
    floor = max(1e-5, max(max(c), max(d))*10**(RELATIVE_DB/20))
    peaks = []
    strongest = None
    for i in range(1, len(c)-1):
        after = min(c[i], d[i])
        if after < floor or not all(w[i-1] < w[i] >= w[i+1] for w in (c,d)):
            continue
        before = max(max(w[i-1:i+2]) for w in (a,b))
        gain = 20*math.log10(after/max(before, 1e-6))
        if strongest is None or gain > strongest:
            strongest = gain
        if gain >= MIN_GAIN_DB:
            peaks.append(dict(bin=i+1, centerHz=(i+1)*RATE/SIZE, before=before,
                              after=after, gainDb=gain))
    return dict(frame=frame, windows=[[p,p+SIZE] for p in left], amplitudeFloor=floor,
                peaks=peaks, maxStableGainDb=strongest, confidence=None)


def detect(analysis, samples, start):
    result = compare(analysis, samples, start)
    added = result["additions"]
    added["emerging"] = []
    for item in result["candidates"]:
        item["emergence"] = emergence(samples, item["frame"], start=start)
        if item["emergence"]["peaks"]:
            added["emerging"].append(item["frame"])
    added["either"] = sorted(set(added["joint"]) | set(added["emerging"]))
    result["controls"] = [emergence(samples, f, start=start) for f in result["base"]]
    return result


def study(folder, *, baseline=False):
    rows = _recordings(folder, baseline, detect, VARIANTS)
    for row in rows:
        paired = {f for _, f in row["methods"]["guarded"]["scores"][1]["pairs"]}
        for control in row["controls"]:
            control["matched50"] = control["frame"] in paired
        for check in row["audit50"]:
            check["emerging"] = check["frame"] in row["additions"]["emerging"]
    return dict(contract="onset-emergence/1", detector="onset-phase/1", sampleRateHz=RATE,
                role="baseline" if baseline else "comparison", windowFrames=SIZE,
                hopFrames=HOP, offsets=OFFSETS, minGainDb=MIN_GAIN_DB, relativeDb=RELATIVE_DB,
                recordings=rows, overall=aggregate(rows, VARIANTS))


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
