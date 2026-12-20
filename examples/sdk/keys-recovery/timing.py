"""Validate a complete clock_recovery --timing run and summarize elapsed microseconds."""
import csv
from pathlib import Path
from statistics import median
import sys

HEADER = ("wait_ms capacity first last resume empty_us detect_us begin_us recovered_us "
          "start_us started_us progress_us complete_us").split()


def read_trials(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != HEADER:
            raise ValueError("unexpected clock log header")
        return validate_trials(list(reader))


def validate_trials(rows):
    if len(rows) != 30:
        raise ValueError("expected ten complete 30/60/90 ms cycles")
    trials = []
    for i, row in enumerate(rows):
        if len(row) != len(HEADER):
            raise ValueError(f"wrong field count at trial {i+1}")
        wait, capacity, first, last, resume, *times = map(int, row)
        if (wait != (30, 60, 90)[i % 3] or not 0 < capacity <= 22000
                or capacity != int(rows[0][1]) or not 0 <= first < last
                or last-first > 8192 or resume != 22000 + last-first):
            raise ValueError(f"invalid device interval at trial {i+1}")
        empty, detect, begin, recovered, start, started, progress, complete = times
        if times != sorted(times) or empty < 0 or detect <= empty or progress <= start:
            raise ValueError(f"invalid timestamp order at trial {i+1}")
        trials.append(dict(wait=wait, suffix=72000-resume, uncertainty=empty,
                           detect_min=detect-empty, detect_max=detect, stop_check=begin-detect,
                           recover=recovered-begin, reset_refill=start-recovered,
                           start_call=started-start, poll=progress-started,
                           restart=progress-start, after_detection=progress-detect,
                           from_confirmed_empty=progress-empty))
    return trials


if __name__ == "__main__":
    trials = read_trials(sys.argv[1] if len(sys.argv) > 1 else "timing.tsv")
    print("suffix frames", sum(t["suffix"] for t in trials))
    for wait in (30, 60, 90):
        group = [t for t in trials if t["wait"] == wait]
        print(wait, "ms, detection lower/upper median (us)",
              *(median(t[k] for t in group) for k in ("detect_min", "detect_max")))
    print("elapsed_us median nearest_rank_p99 max")
    for key in list(trials[0])[2:]:
        values = sorted(t[key] for t in trials)
        print(key, median(values), values[(99*len(values)-1)//100], values[-1])
