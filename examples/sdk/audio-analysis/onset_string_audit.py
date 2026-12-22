# SPDX-License-Identifier: MIT
"""Post-hoc attribution of false positives after optional string onset additions."""
import argparse
from collections import Counter
import json
from pathlib import Path

from onset_compare import HOP, RATE
from onset_envelope import level_context
from onset_harmonics import annotations, read_notes
from onset_repeat import decide
from onset_string_gate import METHODS, evaluate, passages


def context(frame, labels, notes, level):
    """Keep scoring labels separate from active notes spanning an excerpt boundary."""
    nearest = min(labels, key=lambda f: (abs(frame-f), f), default=None)
    delta = frame-nearest if nearest is not None else None
    active = [(first,end,pitch) for first,end,pitch in notes if first <= frame < end]
    return dict(frame=frame, nearestStart=nearest, errorFrames=delta, activeNotes=active,
                level=level)


def audit(row, name, index, contexts):
    """Reconcile net false positives without counting displaced detections twice."""
    base, variant = (row["methods"][k] for k in ("none", name))
    old, new = (m["scores"][index] for m in (base, variant))
    a,b = ({d:r for r,d in s["pairs"]} for s in (old,new))
    original = set(base["detected"])
    extra = set(variant["added"])
    if extra & original or original | extra != set(variant["detected"]):
        raise ValueError("Expected an additive comparison")
    displaced = sorted(a.keys()-b.keys())
    recovered = sorted((b.keys()-a.keys()) & original)
    reassigned = sorted(f for f in a.keys() & b.keys() if a[f]!=b[f])
    entries = []
    for f in sorted(extra | set(displaced) | set(recovered) | set(reassigned)):
        info = contexts[f]
        delta = info["errorFrames"]
        if f in b:
            reason = "matched"
        elif delta is not None and abs(delta) <= new["toleranceFrames"]:
            reason = "competing-start"
        elif delta is not None and abs(delta) <= 5*HOP:
            reason = "within-50ms"
        elif info["activeNotes"]:
            reason = "inside-note"
        else:
            reason = "outside-note"
        origin = ("added" if f in extra else "displaced" if f in a and f not in b
                  else "recovered" if f not in a else "reassigned")
        entries.append(dict(frame=f, origin=origin, reason=reason,
                            before=a.get(f), after=b.get(f), state=info["level"]["state"]))
    net = len(extra-b.keys())+len(displaced)-len(recovered)
    if net != new["fp"]-old["fp"]:
        raise ValueError("False positive counts do not reconcile")
    return dict(netFp=net, entries=entries)


def inspect(row, samples, notes):
    start = row["processed"][0]
    frames = set(row["methods"]["fixed"]["detected"])
    # Only retain evidence for additions and original detections whose matches change.
    affected = set(row["methods"]["fixed"]["added"])
    for i in range(2):
        baseline = dict(row["methods"]["none"]["scores"][i]["pairs"])
        for name in METHODS[1:]:
            pairs = dict(row["methods"][name]["scores"][i]["pairs"])
            for label,det in baseline.items() ^ pairs.items():
                affected.add(det)
    if not affected <= frames:
        raise ValueError("Unknown candidate")
    contexts = {f:context(f,row["reference"],notes,level_context(samples,f,RATE,start=start))
                for f in sorted(affected)}
    scores = []
    for i,tol in enumerate((2*HOP,5*HOP)):
        methods = {name:audit(row,name,i,contexts) for name in METHODS[1:]}
        scores.append(dict(toleranceFrames=tol, methods=methods))
    return dict(take=row["take"], processed=row["processed"], scored=row["scored"],
                group=row["group"], contexts=list(contexts.values()), scores=scores)


def summarize(rows):
    scores = []
    for i,tol in enumerate((2*HOP,5*HOP)):
        methods = {}
        for name in METHODS[1:]:
            parts = [r["scores"][i]["methods"][name] for r in rows]
            entries = [e for part in parts for e in part["entries"]]
            added = [e for e in entries if e["origin"]=="added"]
            missed = [e for e in added if e["after"] is None]
            methods[name] = dict(netFp=sum(p["netFp"] for p in parts),
                                 origins=dict(Counter(e["origin"] for e in entries)),
                                 unmatchedAdded=len(missed),
                                 reasons=dict(Counter(e["reason"] for e in missed)),
                                 missedStates=dict(Counter(e["state"] for e in missed)),
                                 matchedStates=dict(Counter(e["state"] for e in added
                                                            if e["after"] is not None)))
        scores.append(dict(toleranceFrames=tol, methods=methods))
    return scores


def study(folder):
    rows = []
    for take,start,samples,labels in passages(folder):
        peaks = decide(samples,start)
        result = evaluate(take,start,labels,peaks,annotations(folder,take,start))
        rows.append(inspect(result,samples,read_notes(folder,take)))
    return dict(contract="onset-string-audit/1", detector="onset-string-gate/1",
                sampleRateHz=RATE, channels=1, recordings=rows, overall=summarize(rows),
                groups={g:summarize([r for r in rows if r["group"]==g])
                        for g in ("balanced","tail")})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x",encoding="utf8") as out:
        json.dump(report,out,allow_nan=False,indent=2)
        out.write("\n")
