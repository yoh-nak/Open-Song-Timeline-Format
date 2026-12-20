"""Check complete event-driven runs and summarize refill wall time by queue size."""
import csv
from itertools import groupby
from pathlib import Path
from statistics import median
import sys

HEADER = "wait_ms mode capacity packet at queued count delay_ms submit_ns".split()


def read_log(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != HEADER:
            raise ValueError("unexpected refill header")
        return validate_rows(list(reader))


def validate_rows(rows):
    if any(len(row) != len(HEADER) for row in rows):
        raise ValueError("invalid packet fields")
    runs = [(key, list(group)) for key, group in groupby(rows, lambda r: r[:2])]
    if [key for key, _ in runs] != [[w, m] for w in ("30", "60", "90")
                                    for m in ("normal", "delayed")]:
        raise ValueError("expected six ordered runs")
    capacity = int(rows[0][2])
    for (_, mode), packets in runs:
        resume = pos = int(packets[0][4])
        if not 22000 < resume <= 22000+8192 or len(packets) < 2:
            raise ValueError("invalid recovery position or missing refill")
        injected = False
        for i, row in enumerate(packets):
            size, index, at, queued, count, delay, ns = map(int, row[2:])
            if (size != capacity or not 0 <= queued < size <= 22000 or (not i and queued)
                    or index != i or pos != at or count <= 0 or ns < 0
                    or count != min(size-queued, 72000-at)):
                raise ValueError(f"bad refill packet {i}")
            due = mode == "delayed" and not injected and at-resume >= 9600
            if delay != (90 if due else 0):
                raise ValueError("unexpected stall schedule")
            injected |= due
            pos += count
        if pos != 72000 or injected != (mode == "delayed"):
            raise ValueError("incomplete stream")
    return rows


def report(paths):
    rows = [row for path in paths for row in read_log(path)]
    for capacity in sorted({int(r[2]) for r in rows}):
        for mode in ("normal", "delayed"):
            group = [r for r in rows if int(r[2]) == capacity and r[1] == mode]
            active = [r for r in group if int(r[3])]
            times = sorted(int(r[8]) for r in active)
            print(capacity, mode, "runs", len(group)-len(active),
                  "frames", sum(int(r[6]) for r in group), "refills", len(active),
                  "empty", sum(int(r[5]) == 0 for r in active),
                  "empty_at_stall", sum(int(r[5]) == 0 and int(r[7]) > 0 for r in active),
                  "median/p99/max_us", median(times)/1000,
                  times[(99*len(times)-1)//100]/1000, times[-1]/1000)


if __name__ == "__main__":
    report(sys.argv[1:] or sorted(Path(__file__).parent.glob("refill-*.tsv")))
