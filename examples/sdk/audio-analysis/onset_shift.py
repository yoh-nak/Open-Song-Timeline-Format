# SPDX-License-Identifier: MIT
"""Audit 10 ms onset shifts on disjoint passages, keeping detection identities."""
import argparse
from collections import Counter
import json
from pathlib import Path

from onset_attack import METHODS, _measure, fixed
from onset_balanced import manifest
from onset_compare import END, HOP, RATE, read_take
from onset_envelope import WINDOWS
from onset_repeat import aggregate


def interval(take):
    """First eligible 12-second block from second 12, independent of audio and labels."""
    prior = [WINDOWS.get(take["id"],36)*RATE]
    if take["id"] in WINDOWS:
        prior.append(take["startSeconds"]*RATE)
    for start in (12*RATE,24*RATE):
        if all(abs(start-other) >= END for other in prior):
            return start
    raise ValueError("No disjoint shift passage")


def passages(folder):
    takes = manifest("balanced.json") + [
        t for name in ("harmonics.json","transients.json") for t in manifest(name)
        if t["instrument"] == "Solo Piano"]
    for key in ("id","wavSha256","csvSha256"):
        if len({t[key] for t in takes}) != 13 or len(takes) != 13:
            raise ValueError("Expected 13 distinct piano takes")
    for take in takes:
        start = interval(take)
        samples,labels = read_take(folder,take,start=start)
        yield take,start,samples,labels


def audit(row, index, *, method="midpoint"):
    """Compare optimal assignments and follow each original event past the tolerance."""
    base,shift = (row["methods"][name] for name in ("guarded",method))
    before,after = base["detected"],shift["detected"]
    if len(before) != len(after) or any(
            a >= b for seq in (before,after) for a,b in zip(seq,seq[1:])):
        raise ValueError("Unstable detection identities")
    old,new = (dict(method["scores"][index]["pairs"]) for method in (base,shift))
    tol = base["scores"][index]["toleranceFrames"]
    moved = dict(zip(before,after))
    origin = dict(zip(after,before))
    owner = {d:r for r,d in new.items()}
    repeats = set(row["repeats"])
    entries = []
    for ref in row["reference"]:
        a,b = old.get(ref),new.get(ref)
        projected = moved.get(a)
        if a is None:
            status = "missed" if b is None else "gained"
        elif b is None:
            status = "lost"
        else:
            status = "kept" if projected == b else "reassigned"
        entries.append(dict(reference=ref, repeated=ref in repeats, status=status,
                            original=a, shiftedOriginal=projected, matchedAfter=b,
                            originalOfMatch=origin.get(b), newReference=owner.get(projected),
                            outside=abs(projected-ref)>tol if a is not None else None))
    return dict(toleranceFrames=tol, starts=entries)


def summarize(rows, index):
    entries = [e for row in rows for e in row["shiftAudit"][index]["starts"]]
    def counts(items):
        states = Counter(e["status"] for e in items)
        return dict(total=len(items), kept=states["kept"], reassigned=states["reassigned"],
                    gained=states["gained"], lost=states["lost"], missed=states["missed"],
                    outside=sum(e["outside"] is True for e in items),
                    lostWithinTolerance=sum(e["status"]=="lost" and not e["outside"] for e in items))
    return dict(allStarts=counts(entries), repeatedStarts=counts([e for e in entries if e["repeated"]]))


def study(folder):
    rows = _measure(folder,passages(folder))
    for row in rows:
        row["shiftAudit"] = [audit(row,i) for i in range(2)]
    overall = aggregate(rows,METHODS)
    for i,score in enumerate(overall):
        score["shiftAudit"] = summarize(rows,i)
    return dict(contract="onset-shift/1", detector="onset-phase/1:guarded", sampleRateHz=RATE,
                shiftFrames=HOP, recordings=rows, overall=overall, fixed50=fixed(rows))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
