"""Compare alternating WASAPI waits, keeping each mode's actual device deltas."""
import csv
from pathlib import Path
from statistics import median
import sys

from timing import HEADER, validate_trials

COLUMNS = HEADER + "mode frequency first_ticks initial_wakes restart_wakes".split()


def read_pairs(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != COLUMNS:
            raise ValueError("unexpected comparison header")
        rows = list(reader)
    if len(rows) != 60:
        raise ValueError("expected 30 complete pairs")
    groups = {"poll": [], "event": []}
    for i, row in enumerate(rows):
        if len(row) != len(COLUMNS):
            raise ValueError(f"field count at row {i+1}")
        mode = row[len(HEADER)]
        if mode != ("poll", "event")[(i//6 + i) % 2]:
            raise ValueError(f"unexpected order at row {i+1}")
        frequency, ticks, initial, restart = map(int, row[-4:])
        if (frequency <= 0 or frequency % 48000 or frequency != int(rows[0][-4])
                or int(row[1]) != int(rows[0][1])
                or not 0 < ticks <= int(row[1]) * (frequency//48000)):
            raise ValueError(f"inconsistent clock or queue at row {i+1}")
        # A stream already drained at the first query cannot demonstrate event delivery.
        if ((mode == "poll" and (initial or restart))
                or (mode == "event" and min(initial, restart) <= 0)):
            raise ValueError(f"invalid wake count at row {i+1}")
        groups[mode].append(row)
    results = {}
    for mode, data in groups.items():
        trials = validate_trials([r[:len(HEADER)] for r in data])
        for t, row in zip(trials, data):
            frequency, ticks = map(int, row[-4:-2])
            t["first_frames"] = ticks * 48000 / frequency
            t["at_end"] = t["first_frames"] == int(row[1])
        results[mode] = trials
    return results


if __name__ == "__main__":
    groups = read_pairs(sys.argv[1] if len(sys.argv) > 1 else "compare.tsv")
    for mode, trials in groups.items():
        print(mode, "suffix", sum(t["suffix"] for t in trials),
              "first observation at end", sum(t["at_end"] for t in trials))
        print("metric median nearest_rank_p99 max (us except first_frames)")
        for key in ("uncertainty", "recover", "restart", "after_detection", "first_frames"):
            values = sorted(t[key] for t in trials)
            print(key, median(values), values[(99*len(values)-1)//100], values[-1])
    for key in ("restart", "first_frames"):
        differences = [e[key]-p[key] for p, e in zip(groups["poll"], groups["event"])]
        print(key, "event minus poll median", median(differences),
              "lower", sum(d < 0 for d in differences), "equal", differences.count(0))
