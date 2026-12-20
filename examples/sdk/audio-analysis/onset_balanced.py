# SPDX-License-Identifier: MIT
"""Replay frozen phase rules with equal repeat counts per independent piano take."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
from statistics import mean

from onset_coincidence import GATES, METHODS, evaluate_take, summarize
from onset_compare import RATE
from onset_harmonics import read_notes, reference


def manifest(name):
    return json.loads(Path(__file__).with_name(name).read_text(encoding="utf8"))["takes"]


def check_takes(takes, previous):
    if sorted(Counter(t["source"] for t in takes).values()) != [3, 3]:
        raise ValueError("Expected three takes per performer for two performers")
    for key in ("id", "wavSha256", "csvSha256"):
        values = {t[key] for t in takes}
        if len(values) != len(takes) or values.intersection(t[key] for t in previous):
            raise ValueError("Repeated or previously used "+key)
    for t in takes:
        if (t["instrument"] != "Solo Piano" or t["program"] != 1 or
                type(t["startSeconds"]) is not int or t["startSeconds"] < 0):
            raise ValueError("Expected solo piano and whole nonnegative seconds")


def check_window(folder, take):
    seconds = take["startSeconds"]
    notes = read_notes(folder, take)
    for earlier in range(seconds+1):
        if len(reference(notes, earlier*RATE)) == 4:
            if earlier != seconds:
                raise ValueError("An earlier window already has four repeats")
            return
    raise ValueError("Expected exactly four repeat starts")


def paired(rows):
    """Compare repeat identities within takes, and average F1 with equal take weights."""
    totals = summarize(rows)
    for i, entry in enumerate(totals):
        for name in METHODS:
            scores = [row["methods"][name]["scores"][i] for row in rows]
            if any(s["f1"] is None for s in scores):
                raise ValueError("Undefined take F1")
            entry[name]["meanTakeF1"] = mean(s["f1"] for s in scores)
            entry[name]["repeatRecall"] = entry[name]["matches"]/entry["repeats"]
    return totals


def study(folder):
    takes = manifest("balanced.json")
    previous = [t for name in ("musicnet.json", "strings.json", "transients.json", "harmonics.json")
                for t in manifest(name)]
    check_takes(takes, previous)
    for take in takes:
        check_window(folder, take)

    rows = []
    groups = defaultdict(list)
    for take in takes:
        row = evaluate_take(folder, take, take["startSeconds"]*RATE)
        if len(row["repeats"]) != 4:
            raise ValueError("Repeat quota changed")
        rows.append(row)
        groups[take["source"]].append(row)
    # Remove a complete take at a time, never individual annotations.
    omitted = {row["take"]["id"]: paired(rows[:i]+rows[i+1:]) for i, row in enumerate(rows)}
    return dict(contract="onset-balanced/1", detector="onset-coincidence/1", sampleRateHz=RATE,
                thresholdsRadians=GATES, repeatsPerTake=4, overall=paired(rows),
                byPerformer={key: paired(group) for key, group in groups.items()},
                leaveOneOut=omitted, recordings=rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
