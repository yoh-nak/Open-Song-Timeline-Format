# SPDX-License-Identifier: MIT
"""Check neighboring windows when only the 1400 Hz search returns a pitch."""
import argparse
import json
from pathlib import Path

from onset_adjacent_period import decisions, measure, summarize
from onset_boundary_validation import gaps
from onset_ceiling_groups import study as centers
from onset_compare import read_take
from onset_instruments import TAKES
from onset_tone_controls import LONG


def inspect(folder, clip):
    start,end = clip["requested"]
    pcm = None
    spans = []
    selected = []
    for row in clip["rows"]:
        a,b = row["processed"]
        spans.append([a,b])
        if row["group"] != "wideOnly":
            continue
        alt = row["alternative"]
        wide = row["wide"]
        if not wide or row["narrow"] is not None or not 700 < wide["hz"] <= 1400:
            raise ValueError("Expected an upper-only estimate")
        if b-a != LONG or a-LONG < start or b+LONG > end:
            raise ValueError("Incomplete adjacent windows")
        sides = []
        relaxed = False
        if alt:
            if pcm is None:
                program,ids = TAKES[clip["instrument"]]
                if clip["id"] not in ids:
                    raise ValueError("Unexpected take")
                pcm,_ = read_take(folder,dict(clip,program=program),start=start)
            low = alt["estimate"]["hz"]
            sides = [measure(pcm[i-start:i-start+LONG],i,wide["hz"],low,upper_hz=1400)
                     for i in (a-LONG,b)]
            spans.extend(s["frames"] for s in sides)
            relaxed = alt["choose"]["relaxed"]
        votes = decisions(sides) if sides else {}
        selected.append(dict(center=[a,b],expectedHz=row["expectedHz"],originalHz=wide["hz"],
                             candidate=alt["estimate"] if alt else None,neighbors=sides,
                             original=row["results"]["1400"],lower=row["results"].get("anyMinimum"),
                             relaxed=relaxed,votes=votes,
                             chooseLow={k:relaxed and v for k,v in votes.items()}))
    identity = {k:clip[k] for k in ("id","instrument","wavSha256","csvSha256","requested")}
    return dict(**identity,centers=[r["processed"] for r in clip["rows"]],selected=selected,
                unprocessed=gaps(start,end,spans))


def compare(rows):
    # The center-only reference switches exactly the same candidates as relaxed.
    eligible = [r for r in rows if r["relaxed"]]
    modes = summarize(eligible)
    matches = sum(r["original"]["outcome"]=="within25" for r in rows)
    for m in modes.values():
        m["matches"] = matches+m["gained"]-m["lost"]
        m["falseDrops"] = m["transitions"].get("within25->octaveLow",0)
    return dict(total=len(rows),matches=matches,eligible=len(eligible),
                adjacentWindows=sum(len(r["neighbors"]) for r in rows),modes=modes)


def analyze(folder, base):
    groups = {}
    all_rows = []
    for name,group in base["groups"].items():
        clips = [inspect(folder,c) for c in group["excerpts"]]
        rows = [r for c in clips for r in c["selected"]]
        groups[name] = dict(excerpts=clips,counts=compare(rows))
        all_rows.extend(rows)
    return dict(base,contract="onset-wide-context/1",centerContract=base["contract"],
                offsetsFrames=[-LONG,LONG],groups=groups,overall=compare(all_rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = analyze(args.folder,centers(args.folder))
    print(report["overall"])
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
