# SPDX-License-Identifier: MIT
"""Compare raw period search ceilings on identical annotated centers."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_balanced import manifest
from onset_boundary_validation import gaps
from onset_compare import END, RATE, read_take
from onset_half_period import LIMIT, POWER_RATIO, evidence
from onset_harmonics import read_notes
from onset_instruments import select
from onset_noise_grid import score
from onset_search_transfer import isolated
from onset_tone_controls import LONG, period_minima

CEILINGS = (700, 710, 900, 1400)
BLOCKS = {"Solo Flute": (0,1,2,5,8,9), "Solo Cello": (0,)}


def compare(samples):
    """Increasing lag visits higher frequencies first. Stop once all first hits are known."""
    hits = {str(hz): None for hz in CEILINGS}
    for p in period_minima(samples, upper_hz=max(CEILINGS)):
        if p["difference"] >= 0.1:
            continue
        for hz in CEILINGS:
            if p["hz"] <= hz and hits[str(hz)] is None:
                hits[str(hz)] = p
        if hits["700"] is not None:
            break
    return hits


def guarded(samples, hits):
    """Check octave conflicts only. Retain the earlier estimate on weak evidence."""
    low, high = hits["700"], hits["1400"]
    if not low or not high or abs(1200*math.log2(high["hz"]/low["hz"])-1200) > 25:
        return high, None
    obs = evidence(samples,low["hz"])
    # The earlier detector's 700 Hz eligibility cap does not apply to this trial.
    supported = (obs["even"] > 0 and obs["odd"] <= POWER_RATIO*obs["even"]
                 and obs["halfResidual"] < LIMIT)
    return (high if supported else low), dict(odd=obs["odd"],even=obs["even"],
                                              halfResidual=obs["halfResidual"],supported=supported)


def excerpt(folder, take, block):
    start = block*END
    pcm, _ = read_take(folder,take,start=start)
    rows = []
    for first,midi,expected in sorted(isolated(read_notes(folder,take),start,upper_hz=max(CEILINGS))):
        a = first+LONG
        samples = pcm[a-start:a-start+LONG]
        estimates = compare(samples)
        estimates["guarded"], conflict = guarded(samples,estimates)
        results = {k:dict(estimate=p, **score(expected,p)) for k,p in estimates.items()}
        rows.append(dict(processed=[a,a+LONG],midi=midi,expectedHz=expected,conflict=conflict,results=results))
    return dict(id=take["id"],instrument=take["instrument"],wavSha256=take["wavSha256"],
                csvSha256=take["csvSha256"],requested=[start,start+END],
                unprocessed=gaps(start,start+END,[r["processed"] for r in rows]),rows=rows)


def summarize(rows):
    summary = {}
    for limit in (*CEILINGS,"guarded"):
        key = str(limit)
        pairs = Counter((r["results"]["700"]["outcome"],r["results"][key]["outcome"]) for r in rows)
        summary[key] = dict(total=len(rows),
            outcomes=dict(Counter(r["results"][key]["outcome"] for r in rows)),
            gained=sum(n for (a,b),n in pairs.items() if a!="within25" and b=="within25"),
            lost=sum(n for (a,b),n in pairs.items() if a=="within25" and b!="within25"),
            transitions={a+"->"+b:n for (a,b),n in pairs.items()})
    return summary


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    clips = [excerpt(folder,t,i) for t in takes for i in BLOCKS.get(t["instrument"],())]
    rows = [r for c in clips for r in c["rows"]]
    groups = {"atOrBelow700": [r for r in rows if r["expectedHz"]<=700],
              "above700": [r for r in rows if r["expectedHz"]>700],
              "midi77": [r for r in rows if r["midi"]==77]}
    return dict(contract="onset-pitch-ceiling/1",sampleRateHz=RATE,channels=1,windowFrames=LONG,
                ceilingsHz=CEILINGS, halfLimit=LIMIT, oddEvenLimit=POWER_RATIO,
                 differenceLimit=0.1,toleranceCents=25,confidence=None,
                excerpts=clips,overall=summarize(rows),
                groups={key:summarize(group) for key,group in groups.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
    for group,summary in report["groups"].items():
        for limit,s in summary.items():
            print(group,limit,s["total"],s["outcomes"],s["gained"],s["lost"])
