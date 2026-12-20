"""Validate --profile logs. All times except cpu_100ns are integer nanoseconds."""
import csv
from itertools import groupby
from pathlib import Path
from statistics import median
import sys

from refill import HEADER, validate_rows

FIELDS = HEADER + "wait_ns sleep_ns gap_ns submit_cycles run_ns cpu_100ns".split()


def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != FIELDS:
            raise ValueError("unexpected profiling header")
        rows = list(reader)
    if any(len(r) != len(FIELDS) for r in rows):
        raise ValueError("invalid profiling fields")
    validate_rows([r[:len(HEADER)] for r in rows])
    data = []
    for r in rows:
        p = {k: (v if k == "mode" else int(v)) for k, v in zip(FIELDS, r)}
        wait, sleep, gap, cycles, wall, cpu = map(int, r[len(HEADER):])
        if (min(wait, sleep, gap, cycles, wall, cpu) < 0 or wait+sleep > gap
                or bool(sleep) != bool(p["delay_ms"])):
            raise ValueError("inconsistent wait or injected pause")
        if p["packet"] == 0:
            if not wall or gap:
                raise ValueError("invalid run summary")
            active = 0
            duration = wall
        else:
            if wall or cpu:
                raise ValueError("repeated summary")
            active += wait+sleep+p["submit_ns"]
            if active > duration:
                raise ValueError("intervals exceed playback duration")
            p["prior_ns"] = data[-1]["submit_ns"]
        data.append(p)
    return data


def stats(values, unit=1):
    v = sorted(values)
    return tuple(round(x/unit, 4) for x in (median(v), v[(99*len(v)-1)//100], v[-1]))


def report(paths):
    rows = [p for path in paths for p in load(path)]
    if not rows:
        raise ValueError("missing profile logs")
    def key(p):
        return p["capacity"], p["mode"]
    for (capacity, mode), group in groupby(sorted(rows, key=key), key):
        packets = list(group)
        runs = [p for p in packets if not p["packet"]]
        live = [p for p in packets if p["packet"]]
        empty = [p for p in live if not p["queued"]]
        print(capacity, mode, "runs", len(runs), "frames", sum(p["count"] for p in packets),
              "refills", len(live), "empty", len(empty),
              "at_stall", sum(bool(p["delay_ms"]) for p in empty))
        print("total wall/cpu ms", sum(p["run_ns"] for p in runs)/1e6,
              sum(p["cpu_100ns"] for p in runs)/1e4)
        for field in ("wait_ns", "gap_ns", "submit_ns", "submit_cycles"):
            print(field, "ms" if field != "submit_cycles" else "cycles",
                  stats((p[field] for p in live), 1e6 if field != "submit_cycles" else 1))
        print("submit > packet duration", sum(p["submit_ns"]*48000 > p["count"]*10**9 for p in live),
              "submit > positive padding duration",
              sum(p["submit_ns"]*48000 > p["queued"]*10**9 for p in live if p["queued"]))
        for p in empty:
            if not p["delay_ms"]:
                print("empty at", p["at"], "prior/wait/gap/submit ms",
                      *(p[k]/1e6 for k in ("prior_ns", "wait_ns", "gap_ns", "submit_ns")))


if __name__ == "__main__":
    report(sys.argv[1:] or sorted(Path(__file__).parent.glob("cpu-?.tsv")))
