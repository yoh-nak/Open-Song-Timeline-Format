# SPDX-License-Identifier: MIT
"""Separate repeated labels, pitch changes and signed offsets in string and flute passages."""
import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import median

from onset_balanced import manifest
from onset_boundary_validation import gaps
from onset_compare import END, RATE, read_take
from onset_harmonics import read_notes
from onset_instruments import select
from onset_noise_grid import score
from onset_period_context import decide, observe
from onset_period_harmonics import boundary_flags, measure, neighbors
from onset_search_transfer import isolated
from onset_tone_controls import LONG

BLOCKS = {"Solo Cello": (8,9), "Solo Flute": (3,4)}


def relation(groups, midi):
    if not groups or groups[0]["gapFrames"] != 0:
        return "detached"
    labels = {n["midi"] for n in groups[0]["notes"]}
    if len(labels) != 1:
        return "ambiguous"
    return "repeat" if midi in labels else "change"


def review(adjacent, midi, windows):
    kinds = {side:relation(groups,midi) for side,groups in adjacent.items()}
    flags = boundary_flags(adjacent,windows) if windows else None
    changed = None if flags is None else [side for side in flags if kinds[side]=="change"]
    return dict(relations=kinds, original=flags, changeOnly=changed)


def summarize(rows):
    valid = [r for r in rows if r["estimate"]]
    values = [r["errorCents"] for r in valid]
    spans = [r["spanCents"] for r in valid if r["spanCents"] is not None]
    result = dict(centers=len(rows), estimated=len(valid),
                  outcomes=dict(Counter(r["outcome"] for r in rows)),
                  medianCents=median(values) if values else None,
                  medianAbsoluteCents=median(map(abs,values)) if values else None,
                  complete=len(spans), medianSpanCents=median(spans) if spans else None,
                  before=dict(Counter(r["relations"]["before"] for r in rows)))
    for name in ("original","changeOnly"):
        flagged = [r for r in valid if r[name]]
        result[name] = dict(flagged=len(flagged),
                            matches=sum(r["outcome"]=="within25" for r in flagged),
                            unavailable=sum(r[name] is None for r in valid))
    return result


def passage(folder, take):
    blocks = BLOCKS[take["instrument"]]
    start = blocks[0]*END
    parts = [read_take(folder,take,start=i*END)[0] for i in blocks]
    samples = parts[0]+parts[1]
    stop = start+len(samples)
    notes = read_notes(folder,take)
    rows, spans = [], []
    for block in blocks:
        for first,midi,hz in sorted(isolated(notes,block*END)):
            last = first+3*LONG
            a,b,_ = next(n for n in notes if n[0] <= first and n[1] >= last)
            i = first-start
            left, center, right = [observe(samples[j:j+LONG]) for j in range(i,i+3*LONG,LONG)]
            l,r = left["fallback0.3"],right["fallback0.3"]
            candidate = decide(center,l,r)["combined"]
            readings = [score(hz,v)["errorCents"] for v in (l,candidate,r)]
            span = None if None in readings else max(readings)-min(readings)
            spans.append([first,last])
            outer = []
            if candidate and start <= a-LONG and b+LONG <= stop:
                outer = [measure(samples,j-start,j,candidate["hz"]) for j in (a-LONG,b)]
                spans.extend(w["frames"] for w in outer)
            adjacent = neighbors(notes,a,b,candidate["hz"] if candidate else hz)
            rows.append(dict(processed=[first,last], annotation=[a,b], midi=midi, expectedHz=hz,
                             estimate=candidate, retry=bool(candidate and not center["default"]),
                             offsetsCents=readings, spanCents=span, outer=outer,
                             **score(hz,candidate), **review(adjacent,midi,outer)))
    return dict(id=take["id"], instrument=take["instrument"], wavSha256=take["wavSha256"],
                csvSha256=take["csvSha256"], requested=[start,stop], unprocessed=gaps(start,stop,spans),
                rows=rows, summary=summarize(rows))


def study(folder):
    takes = select([t for name in ("musicnet","strings","transients","balanced")
                    for t in manifest(name+".json")])
    clips = []
    for take in takes:
        if take["instrument"] in BLOCKS:
            clip = passage(folder,take)
            print(clip["id"],clip["summary"],flush=True)
            clips.append(clip)
    rows = [r for c in clips for r in c["rows"]]
    return dict(contract="onset-signed-offsets/1", sampleRateHz=RATE, channels=1, windowFrames=LONG,
                scoreToleranceCents=25, confidence=None, clips=clips, total=summarize(rows),
                retries=summarize([r for r in rows if r["retry"]]),
                byPrevious={kind:summarize([r for r in rows if r["relations"]["before"]==kind])
                            for kind in ("repeat","change","detached","ambiguous")})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
    print(report["total"],report["retries"])
