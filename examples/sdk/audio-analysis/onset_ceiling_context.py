# SPDX-License-Identifier: MIT
"""Two-sided evidence for octave disagreements between 700 and 1400 Hz searches."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_balanced import manifest
from onset_boundary_validation import gaps
from onset_compare import END, RATE, read_take
from onset_instruments import select
from onset_noise_grid import score
from onset_octave_context import support
from onset_pitch_ceiling import BLOCKS, compare, excerpt
from onset_tone_controls import LONG

EXTRA = {"2203": (10,11,12), "2204": (10,)}
MODES = ("700", "1400", "keepLow", "keepHigh", "defer")


def decide(low, high, left, right):
    """Both adjacent wide scans must agree with one another and a single candidate."""
    vote = support(dict(previous=low,estimate=high),left,right)
    selected = {"previous":low, "estimate":high, None:None}[vote]
    return dict(keepLow=selected or low, keepHigh=selected or high, defer=selected), vote


def review_reason(low, left, right, vote):
    """Categorize evidence only. Missing estimates never count as votes."""
    if vote is not None:
        return "bothLow" if vote == "previous" else "bothHigh"
    if any(p and abs(1200*math.log2(p["hz"]/low["hz"])) <= 50 for p in (left,right)):
        return "lowEvidence"
    return "incomplete" if not left or not right else "disagreement"


def inspect(folder, take, block):
    clip = excerpt(folder,take,block)
    start,end = clip["requested"]
    pcm = None
    spans = []
    for row in clip["rows"]:
        a,b = row["processed"]
        row["center"] = [a,b]
        results = row["results"]
        if row["conflict"] is None:
            estimates = dict.fromkeys(MODES[2:],results["1400"]["estimate"])
        else:
            if not start <= a-LONG < b+LONG <= end:
                raise ValueError("Incomplete temporal context")
            if pcm is None:
                pcm,_ = read_take(folder,take,start=start)
            left,right = [compare(pcm[i:i+LONG])["1400"] for i in (a-start-LONG,b-start)]
            estimates,vote = decide(results["700"]["estimate"],results["1400"]["estimate"],left,right)
            reason = review_reason(results["700"]["estimate"],left,right,vote)
            row["context"] = dict(left=left,right=right,vote=vote,reason=reason,
                                  review=reason in ("bothLow","lowEvidence"))
            row["processed"] = [a-LONG,b+LONG]
        spans.append(row["processed"])
        for key,p in estimates.items():
            results[key] = dict(estimate=p, **score(row["expectedHz"],p))
    clip["unprocessed"] = gaps(start,end,spans)
    return clip


def summarize(rows):
    votes = Counter(r["context"]["vote"] or "unresolved" for r in rows if "context" in r)
    modes = {}
    for key in MODES:
        outcomes = Counter(r["results"][key]["outcome"] for r in rows)
        pairs = Counter((r["results"]["1400"]["outcome"],r["results"][key]["outcome"])
                        for r in rows)
        modes[key] = dict(outcomes=dict(outcomes),
                          gained=sum(n for (a,b),n in pairs.items() if a!="within25" and b=="within25"),
                          lost=sum(n for (a,b),n in pairs.items() if a=="within25" and b!="within25"),
                          transitions={a+"->"+b:n for (a,b),n in pairs.items()})
    conflicts = [r for r in rows if "context" in r]
    review = Counter(r["results"]["1400"]["outcome"] for r in conflicts if r["context"]["review"])
    reasons = Counter(r["context"]["reason"] for r in conflicts)
    return dict(total=len(rows),votes=dict(votes),modes=modes,
                reasons=dict(reasons),reviewOutcomes=dict(review))


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    groups = {}
    for name in ("prior","extra"):
        clips = []
        for t in takes:
            blocks = BLOCKS.get(t["instrument"],()) if name=="prior" else EXTRA.get(t["id"],())
            for block in blocks:
                clips.append(inspect(folder,t,block))
        rows = [r for c in clips for r in c["rows"]]
        groups[name] = dict(excerpts=clips, overall=summarize(rows),
                            high=summarize([r for r in rows if r["expectedHz"]>700]),
                            lower=summarize([r for r in rows if r["expectedHz"]<=700]))
        for k in ("overall","high","lower"):
            s = groups[name][k]
            print(name,k,s["total"],s["votes"],{m:(d["outcomes"].get("within25",0),d["gained"],d["lost"])
                  for m,d in s["modes"].items()},flush=True)
    return dict(contract="onset-ceiling-context/1", sampleRateHz=RATE, channels=1,
                windowFrames=LONG, ceilingsHz=[700,1400], octaveToleranceCents=25,
                agreementCents=50, scoreToleranceCents=25, confidence=None, groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
