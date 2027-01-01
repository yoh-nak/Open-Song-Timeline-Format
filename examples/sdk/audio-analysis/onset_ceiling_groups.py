# SPDX-License-Identifier: MIT
"""Audit lower octave candidates without requiring agreement across ceilings."""
import argparse
import json
from pathlib import Path

from onset_balanced import manifest
from onset_band_validation import GROUPS, schedule
from onset_boundary_validation import gaps
from onset_ceiling_context import EXTRA
from onset_compare import END, RATE, read_take
from onset_double_period import TOLERANCE, lower_minimum, summarize
from onset_half_period import POWER_RATIO
from onset_harmonics import read_notes
from onset_instruments import select
from onset_noise_grid import score
from onset_pitch_ceiling import BLOCKS, compare
from onset_search_transfer import isolated
from onset_tone_controls import LONG, MIN_HZ

GROUP_NAMES = ("agreed", "different", "wideOnly", "missing")


def classify(narrow, wide):
    if wide is None:
        if narrow is not None:
            raise ValueError("Narrow hit without a wide hit")
        return "missing"
    if narrow is None:
        return "wideOnly"
    return "agreed" if narrow == wide else "different"


def inspect(folder, take, block):
    start = block*END
    pcm,_ = read_take(folder,take,start=start)
    rows = []
    notes = isolated(read_notes(folder,take),start,upper_hz=1400)
    for first,midi,hz in sorted(notes):
        a = first+LONG
        samples = pcm[a-start:a-start+LONG]
        hits = compare(samples)
        narrow,wide = hits["700"],hits["1400"]
        group = classify(narrow,wide)
        alt = lower_minimum(samples,wide) if wide else None
        results = {"1400":score(hz,wide),"700":score(hz,narrow)}
        if alt:
            alt["choose"]["anyMinimum"] = True
            alt["choose"]["relaxed"] = alt["estimate"]["difference"] < 0.2
            for key,use in alt["choose"].items():
                results[key] = score(hz,alt["estimate"] if use else wide)
        rows.append(dict(processed=[a,a+LONG],midi=midi,expectedHz=hz,group=group,
                         narrow=narrow,wide=wide,alternative=alt,results=results))
    return dict(id=take["id"],instrument=take["instrument"],wavSha256=take["wavSha256"],
                csvSha256=take["csvSha256"],requested=[start,start+END],rows=rows,
                unprocessed=gaps(start,start+END,[r["processed"] for r in rows]))


def breakdown(rows):
    out = {}
    for name in GROUP_NAMES:
        subset = [r for r in rows if r["group"]==name]
        s = summarize(subset, modes=("anyMinimum","relaxed","available","better","strong","supported"))
        s["octaveHigh"] = sum(r["results"]["1400"]["outcome"]=="octaveHigh" for r in subset)
        out[name] = s
    return out


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    plans = {"bands":[(t,i) for t in takes for i in
                       (*BLOCKS.get(t["instrument"],()),*EXTRA.get(t["id"],()))],
             "validation":[pair for group in schedule(takes,GROUPS).values() for pair in group]}
    seen = set()
    groups = {}
    all_rows = []
    for name,plan in plans.items():
        clips = []
        for take,i in plan:
            key = take["wavSha256"],i
            if key in seen:
                raise ValueError("Repeated recording block")
            seen.add(key)
            clips.append(inspect(folder,take,i))
        rows = [r for c in clips for r in c["rows"]]
        all_rows.extend(rows)
        groups[name] = dict(excerpts=clips,counts=breakdown(rows))
        print(name,len(rows),flush=True)
    return dict(contract="onset-ceiling-groups/1",sampleRateHz=RATE,channels=1,blockFrames=END,
                centerFrames=LONG,minimumHz=MIN_HZ,ceilingsHz=[700,1400],radiusCents=TOLERANCE,
                differenceLimit=0.1,relaxedLimit=0.2,strongRatio=0.5,oddEvenPowerRatio=POWER_RATIO,
                scoreToleranceCents=25,confidence=None,groups=groups,overall=breakdown(all_rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    for name,s in report["overall"].items():
        print(name,s["total"],s["matches"],s["octaveHigh"],
              {k:(m["changed"],m["gained"],m["lost"]) for k,m in s["modes"].items()})
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
