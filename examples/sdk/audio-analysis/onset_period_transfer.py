# SPDX-License-Identifier: MIT
"""Replay period choices by instrument on the original octave-band passages."""
import argparse
from collections import Counter
import json
from pathlib import Path

from onset_adjacent_period import inspect as fixed, summarize
from onset_balanced import manifest
from onset_ceiling_context import EXTRA
from onset_compare import END, RATE
from onset_double_period import TOLERANCE, inspect as center, summarize as center_stats
from onset_half_period import POWER_RATIO
from onset_instruments import select
from onset_noise_grid import score
from onset_period_drift import inspect as local
from onset_pitch_ceiling import BLOCKS
from onset_shared_drift import ANCHORS, inspect as shared
from onset_tone_controls import LONG, MIN_HZ, MAX_HZ


def inspect(folder, take, block):
    data = center(folder, take, block)
    clip = shared(folder, local(folder, fixed(folder, data)))
    for row in data["rows"]:
        alt = row["alternative"]
        row["minimumScore"] = score(row["expectedHz"],alt["estimate"]) if alt else None
    return dict(clip, rows=data["rows"])


def summarize_clips(clips):
    rows = [r for c in clips for r in c["rows"]]
    selected = [r for c in clips for r in c["selected"]]
    base = center_stats(rows)
    opportunities = Counter()
    for r in rows:
        if r["results"]["1400"]["outcome"] == "within25":
            continue
        if r["minimumScore"] and r["minimumScore"]["outcome"] == "within25":
            opportunities["minimum"] += 1
        if r["wide"] and r["narrow"] != r["wide"]:
            if score(r["expectedHz"],r["narrow"])["outcome"] == "within25":
                opportunities["excludedByDisagreement"] += 1
    methods = {"fixed":summarize([dict(r,chooseLow=r["fixedChooseLow"]) for r in selected]),
               "independent":summarize(selected)}
    for anchor in ANCHORS:
        methods[anchor] = summarize([dict(r,chooseLow=r["sharedChooseLow"][anchor]) for r in selected])
    for modes in methods.values():
        for m in modes.values():
            m["matches"] = base["matches"] + m["gained"] - m["lost"]
    return dict(baseline=base, recoverable=opportunities["minimum"],
                excludedByDisagreement=opportunities["excludedByDisagreement"],
                selected=len(selected), modes=methods)


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    clips = []
    seen = set()
    for group in ("prior","extra"):
        for take in takes:
            blocks = BLOCKS.get(take["instrument"],()) if group=="prior" else EXTRA.get(take["id"],())
            for block in blocks:
                key = (take["wavSha256"],block)
                if key in seen:
                    raise ValueError("Duplicate recording block")
                seen.add(key)
                clips.append(dict(inspect(folder,take,block),group=group))
        print(group,len(clips),flush=True)
    instruments = {name:summarize_clips([c for c in clips if c["instrument"]==name])
                   for name in sorted({c["instrument"] for c in clips})}
    return dict(contract="onset-period-transfer/1", sourceSelection="onset-octave-bands/1",
                comparison="onset-shared-drift/1", sampleRateHz=RATE, channels=1,
                blockFrames=END, windowFrames=LONG, ceilingsHz=[700,1400], searchHz=[MIN_HZ,MAX_HZ],
                radiusCents=TOLERANCE, scoreToleranceCents=25, oddEvenPowerRatio=POWER_RATIO,
                strongRatio=0.5, differenceLimit=0.1, confidence=None,
                instruments=instruments, overall=summarize_clips(clips), excerpts=clips)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    for name,s in report["instruments"].items():
        b = s["baseline"]
        print(name,b["total"],b["matches"],b["agreed"],b["minima"],s["recoverable"],
              s["excludedByDisagreement"],s["selected"],b["modes"]["supported"])
        for k,m in s["modes"].items():
            print(k,m["both-better"])
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
