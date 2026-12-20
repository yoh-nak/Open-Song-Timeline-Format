# SPDX-License-Identifier: MIT
"""Compare a transient exception to spectral persistence on separate solo recordings."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import median

from onset_compare import END, FIRST, HOP, LAST, RATE, bounded, read_take, sha
from onset_persistence import GATE, measure
from onset_timing import SHIFT, timing

SHORT = 15*HOP
RATIO = 1.08
CELL = HOP//2


def transient(samples, peak):
    """Peak first-difference RMS relative to the flanking medians."""
    if peak-6*CELL < 1 or peak+6*CELL > len(samples):
        raise ValueError("Incomplete transient context")
    levels = []
    for pos in range(peak-6*CELL, peak+6*CELL, CELL):
        levels.append(math.sqrt(sum((samples[i]-samples[i-1])**2
                                    for i in range(pos, pos+CELL))/CELL))
    before, after = median(levels[:4]), median(levels[8:])
    attack = max(levels[4:8])
    return dict(before=before, attack=attack, after=after,
                ratio=attack/max(before, after, 1e-6))


def durations(folder, take, labels):
    """Shortest annotated note at each distinct start, including simultaneous notes."""
    data = bounded(folder/(take["id"]+".csv"), 32 << 20)
    if sha(data) != take["csvSha256"]:
        raise ValueError("Changed annotations")
    lengths = dict.fromkeys(labels)
    for note in csv.DictReader(data.decode("utf8").splitlines()):
        frame = int(note["start_time"])
        if frame in lengths:
            duration = int(note["end_time"])-frame
            if duration <= 0:
                raise ValueError("Invalid note duration")
            lengths[frame] = min(duration, lengths[frame] or duration)
    if None in lengths.values():
        raise ValueError("Missing annotated duration")
    return lengths


def rescue(samples, events, start):
    """Keep persistent events and test rejected ones without consulting labels."""
    decisions = []
    for e in events:
        evidence = transient(samples, e["peak"]-start)
        reason = ("persistent" if e["persistence"] >= GATE else
                  "transient" if evidence["ratio"] >= RATIO else "rejected")
        decisions.append(dict(**e, differenceRms=evidence, decision=reason))
    return decisions


def compare(events, lengths, start):
    labels = sorted(lengths)
    short = {frame for frame in labels if lengths[frame] <= SHORT}
    methods = {}
    for name, allowed in (("ranked", {"persistent", "transient", "rejected"}),
                          ("persistent", {"persistent"}), ("combined", {"persistent", "transient"})):
        peaks = [e["peak"] for e in events if e["decision"] in allowed]
        result = timing(labels, peaks, SHIFT, start=start)
        for score in result["scores"]:
            score["shortMatched"] = sorted(short & {r for r, _ in score["pairs"]})
        methods[name] = result
    changes = []
    for i in range(2):
        ranked, kept, combined = ({r for r, _ in methods[key]["scores"][i]["pairs"]}
                                  for key in ("ranked", "persistent", "combined"))
        lost = ranked-kept
        changes.append(dict(lost=sorted(lost), shortLost=sorted(lost & short),
                            recovered=sorted(lost & combined), shortRecovered=sorted(lost & combined & short),
                            displaced=sorted(kept-combined), otherGains=sorted(combined-kept-ranked)))
    return dict(events=events, reference=[dict(frame=f, shortestFrames=lengths[f]) for f in labels],
                shortStarts=len(short), methods=methods, changes=changes)


def aggregate(rows):
    totals = []
    for i, tolerance in enumerate((2*HOP, 5*HOP)):
        entry = dict(toleranceFrames=tolerance, shortStarts=sum(r["shortStarts"] for r in rows))
        for name in ("ranked", "persistent", "combined"):
            scores = [r["methods"][name]["scores"][i] for r in rows]
            tp, fp, fn = (sum(s[k] for s in scores) for k in ("tp", "fp", "fn"))
            n = 2*tp+fp+fn
            entry[name] = dict(tp=tp, fp=fp, fn=fn, f1=2*tp/n if n else None,
                               shortMatched=sum(len(s["shortMatched"]) for s in scores))
        for key in ("lost", "shortLost", "recovered", "shortRecovered", "displaced", "otherGains"):
            entry[key] = sum(len(r["changes"][i][key]) for r in rows)
        totals.append(entry)
    return totals


def study(folder, *, calibration=False):
    start = 3*END if calibration else 0
    def takes(file):
        return json.loads(Path(__file__).with_name(file).read_text(encoding="utf8"))["takes"]
    previous = takes("musicnet.json")+takes("strings.json")
    new = takes("transients.json")
    for key in ("id", "wavSha256", "csvSha256"):
        if len({t[key] for t in previous+new}) != len(previous)+len(new):
            raise ValueError("Overlapping recordings or annotations")
    rows, groups = [], {}
    for take in previous if calibration else new:
        samples, labels = read_take(folder, take, start=start)
        events = rescue(samples, measure(samples, start), start)
        row = dict(take=take, **compare(events, durations(folder, take, labels), start))
        rows.append(row)
        groups.setdefault(take["instrument"], []).append(row)
    return dict(contract="onset-transient/1", detector="onset-persistence/1", sampleRateHz=RATE,
                role="calibration" if calibration else "evaluation", processed=[start, start+END],
                scored=[start+FIRST, start+LAST], shortFrames=SHORT, cellFrames=CELL,
                persistenceGate=GATE, ratioGate=RATIO, recordings=rows, overall=aggregate(rows),
                byInstrument={key: aggregate(group) for key, group in groups.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--calibration", action="store_true")
    args = parser.parse_args()
    report = study(args.folder, calibration=args.calibration)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
