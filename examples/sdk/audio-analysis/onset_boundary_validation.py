# SPDX-License-Identifier: MIT
"""Evaluate the frozen adjacent-note flag on disjoint source intervals."""
import argparse
from collections import Counter
import json
from pathlib import Path

from onset_balanced import manifest
from onset_compare import END, RATE, read_take
from onset_harmonics import read_notes
from onset_instruments import select
from onset_period_context import excerpt
from onset_period_harmonics import replay
from onset_period_limits import SPLITS
from onset_strings import INSTRUMENTS
from onset_tone_controls import LONG

STARTS = (3*END, 4*END, 5*END)


def classify(outcome, sides):
    if outcome not in ("within25", "other", "octaveHigh", "octaveLow"):
        raise ValueError("Expected a scored retry")
    if sides is None:
        return "unavailable"
    if outcome == "within25":
        return "falseFlag" if sides else "clearMatch"
    return "flaggedMiss" if sides else "missedError"


def gaps(start, end, spans):
    cursor = start
    result = []
    for a,b in sorted(spans):
        if not start <= a < b <= end:
            raise ValueError("Out-of-range window")
        if cursor < a:
            result.append([cursor,a])
        cursor = max(cursor,b)
    if cursor < end:
        result.append([cursor,end])
    return result


def check(folder, take, start):
    if any(abs(start-old) < END for group in SPLITS.values() for old in group):
        raise ValueError("Overlaps the period comparison")
    clip = excerpt(folder,take,start)
    notes = read_notes(folder,take)
    spans = [r["processed"] for r in clip["rows"]]
    samples = None
    for row in clip["rows"]:
        d = row["results"]
        if d["default"]["estimate"] or not d["combined"]["estimate"]:
            continue
        center = row["center"][0]
        a,b,_ = next(n for n in notes if n[0] <= center-LONG and n[1] >= center+2*LONG)
        sides = None
        if start <= a-LONG and b+LONG <= start+END:
            if samples is None:
                samples, _ = read_take(folder,take,start=start)
            audit = replay(samples,start,notes,center)
            if audit["estimatedHz"] != d["combined"]["estimate"]["hz"]:
                raise ValueError("Retry mismatch")
            row["audit"] = audit
            spans.extend(w["frames"] for w in audit["windows"])
            sides = audit["reviewSides"]
        else:
            row["reason"] = "outside-excerpt"
        row["classification"] = classify(d["combined"]["outcome"],sides)
    clip["unprocessed"] = gaps(start,start+END,spans)
    return clip


def continuous(folder, take, clips):
    """Recheck only unavailable contexts inside this take's selected span."""
    spans = []
    start, end = STARTS[0], STARTS[-1]+END
    if [c["requested"] for c in clips] != [[s,s+END] for s in STARTS] or any(
            c["wavSha256"] != take["wavSha256"] or c["csvSha256"] != take["csvSha256"]
            for c in clips):
        raise ValueError("Expected consecutive excerpts from one take")
    notes = read_notes(folder,take)
    pcm = None
    for clip in clips:
        cursor, stop = clip["requested"]
        for a,b in clip["unprocessed"]:
            if cursor < a:
                spans.append([cursor,a])
            cursor = b
        if cursor < stop:
            spans.append([cursor,stop])
        for row in clip["rows"]:
            if row.get("classification") != "unavailable":
                continue
            center = row["center"][0]
            a,b,_ = next(n for n in notes if n[0] <= center-LONG and n[1] >= center+2*LONG)
            if a-LONG < start or b+LONG > end:
                continue
            if pcm is None:
                blocks = [read_take(folder,take,start=s)[0] for s in STARTS]
                pcm = blocks[0]+blocks[1]+blocks[2]
            # Keep the original 12 s eligibility span but center it on this retry.
            base = max(start,min(center-END//2,end-END))
            audit = replay(pcm[base-start:base-start+END],base,notes,center)
            d = row["results"]["combined"]
            if audit["estimatedHz"] != d["estimate"]["hz"]:
                raise ValueError("Changed center estimate")
            row["continuousAudit"] = audit
            row["continuousClass"] = classify(d["outcome"],audit["reviewSides"])
            spans.extend(w["frames"] for w in audit["windows"])
    return dict(id=take["id"],requested=[start,end],unprocessed=gaps(start,end,spans))


def summarize(clips, *, joined=False):
    rows = [r for c in clips for r in c["rows"]]
    counts = Counter((r.get("continuousClass",r["classification"]) if joined else r["classification"]) for r in rows if "classification" in r)
    return dict(centers=len(rows),
                missingDefault=sum(r["results"]["default"]["estimate"] is None for r in rows),
                additions=sum(counts.values()), flaggedMiss=counts["flaggedMiss"],
                missedError=counts["missedError"], falseFlag=counts["falseFlag"],
                clearMatch=counts["clearMatch"], unavailable=counts["unavailable"])


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    clips, selections = [], []
    for take in takes:
        if take["instrument"] in INSTRUMENTS:
            for start in STARTS:
                clips.append(check(folder,take,start))
            selections.append(continuous(folder,take,clips[-len(STARTS):]))
            print(take["id"],summarize(clips[-len(STARTS):]),flush=True)
    return dict(contract="onset-boundary-validation/1", sampleRateHz=RATE, channels=1,
                windowFrames=LONG, neighborToleranceCents=25, peakToleranceCents=50,
                scoreToleranceCents=25, confidence=None, excerpts=clips, totals=summarize(clips),
                selections=selections, continuousTotals=summarize(clips,joined=True),
                byInstrument={i:summarize([c for c in clips if c["instrument"]==i])
                              for i in INSTRUMENTS})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
    print(report["totals"],report["continuousTotals"])
