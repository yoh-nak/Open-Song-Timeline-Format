# SPDX-License-Identifier: MIT
"""Compare harmonic evidence for weak string peaks after one-to-one scoring."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path
from statistics import median

from onset_compare import END, FIRST, HOP, LAST, RATE
from onset_harmonics import OFFSETS, continuity
from onset_string_gate import passages


def measure(samples, frame, start):
    """Report dominance changes even when the four windows lack a common partial."""
    local = frame-start
    if not FIRST <= local < LAST or len(samples) != END:
        raise ValueError("Expected a scored frame in a complete passage")
    evidence = continuity(samples, local)
    windows = evidence["windows"]
    shift = None
    if all(windows):
        hz = [w["dominantHz"] for w in windows]
        shift = 1200*math.log2(math.sqrt((hz[2]*hz[3])/(hz[0]*hz[1])))
    missing = ("missing-dominant" if shift is None else
               "no-common-multiple" if not evidence["common"] else None)
    return dict(**evidence, unavailable=missing, centers=[frame+h*HOP for h in OFFSETS],
                shiftCents=shift, confidence=None)


def summarize(rows):
    result = {}
    for reason in ("matched", "inside-note", "within-50ms", "competing-start", "outside-note"):
        items = [c["harmonic"] for r in rows for c in r["candidates"] if c["reason"] == reason]
        shifts = [abs(h["shiftCents"]) for h in items if h["shiftCents"] is not None]
        result[reason] = dict(count=len(items), states=dict(Counter(h["state"] for h in items)),
                              unavailable=dict(Counter(h["unavailable"] for h in items if h["unavailable"])),
                              complete=len(shifts), medianAbsCents=median(shifts) if shifts else None)
    return result


def study(folder, report):
    if (report["contract"], report["sampleRateHz"], report["channels"]) != ("onset-string-audit/1",RATE,1):
        raise ValueError("Expected mono 44100 Hz audit")
    rows = []
    for (take,start,samples,labels), row in zip(passages(folder), report["recordings"], strict=True):
        score = row["scores"][0]
        if (row["take"] != take or row["processed"] != [start,start+END]
                or row["scored"] != [start+FIRST,start+LAST] or score["toleranceFrames"] != 2*HOP):
            raise ValueError("Audit passage mismatch")
        if row["group"] not in ("balanced", "tail"):
            raise ValueError("Unknown passage group")
        candidates = []
        seen = set()
        for entry in score["methods"]["height"]["entries"]:
            if entry["origin"] != "added":
                continue
            f = entry["frame"]
            ref = entry["after"]
            if entry["reason"] not in ("matched","inside-note","within-50ms","competing-start","outside-note"):
                raise ValueError("Unknown audit category")
            if (f in seen or (ref is not None) != (entry["reason"] == "matched")
                    or (ref is not None and (ref not in labels or abs(ref-f) > 2*HOP))):
                raise ValueError("Invalid audit match")
            seen.add(f)
            candidates.append(dict(frame=f, reason=entry["reason"], reference=ref,
                                   harmonic=measure(samples,f,start)))
        rows.append(dict(take=take, processed=row["processed"], scored=row["scored"],
                         group=row["group"], candidates=candidates))
    return dict(contract="onset-string-harmonics/1", source=report["contract"], method="height",
                sampleRateHz=RATE, channels=1, toleranceFrames=2*HOP, recordings=rows,
                overall=summarize(rows), groups={g:summarize([r for r in rows if r["group"] == g])
                                               for g in ("balanced","tail")})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("audit",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    result = study(args.folder,json.loads(args.audit.read_text(encoding="utf8")))
    with args.output.open("x",encoding="utf8") as out:
        json.dump(result,out,allow_nan=False,indent=2)
        out.write("\n")
