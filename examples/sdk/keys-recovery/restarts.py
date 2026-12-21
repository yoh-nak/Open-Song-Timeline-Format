"""Validate consecutive silent restarts against the two independent clocks."""
import csv
from pathlib import Path
import sys

from refill_cpu import stats

FIELDS = "round capacity gap at delay_ms first last resume end frequency ticks recover_ns restart_ns".split()


STAGES = ("recover_ns reset_ns clock_ns render_ns compare_ns get_ns copy_ns "
          "release_ns ready_ns start_ns").split()
EXTRA = STAGES[1:] + ["progress_ns", "first_ticks"]


def load(path, *, stages=False, long_gap=False):
    stages = stages or long_gap
    limit = 32768 if long_gap else 8192
    fields = FIELDS + EXTRA if stages else FIELDS
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != fields:
            raise ValueError("unexpected restart header")
        rows = []
        for i, raw in enumerate(reader):
            if len(raw) != len(fields):
                raise ValueError("incomplete restart row")
            p = dict(zip(fields, map(int, raw)))
            if long_gap:
                turn, j = divmod(i, 6)
                q, gap, delay = j % 2, 0, (200, 350, 550)[j//2]
            else:
                turn, j = divmod(i, 8)
                q, gap = divmod(j, 4)
                delay = 35 if gap % 2 else 55
            cap = (1440, 2880)[(turn+q) % 2]
            if (p["round"], p["capacity"], p["gap"], p["delay_ms"]) != (
                    turn, cap, gap, delay):
                raise ValueError("unexpected trial order")
            if p["at"] != (rows[-1]["end"] if gap else 22000):
                raise ValueError("song cursor discontinuity")
            delta = p["last"] - p["first"]
            if (p["first"] < 0 or not 0 < delta <= limit
                    or (gap and p["first"] < rows[-1]["last"])
                    or p["resume"] != p["at"] + delta):
                raise ValueError("invalid device interval")
            if p["end"] != p["resume"] + cap or p["end"] > 72000:
                raise ValueError("invalid rendered range")
            hz = p["frequency"]
            if (hz <= 0 or hz % 48000 or p["ticks"]*48000 != cap*hz
                    or (gap and hz != rows[-1]["frequency"])):
                raise ValueError("invalid stream clock")
            if not 0 <= p["recover_ns"] <= p["restart_ns"]:
                raise ValueError("invalid recovery timing")
            if stages:
                if any(p[k] < 0 for k in EXTRA) or sum(p[k] for k in STAGES) != p["restart_ns"]:
                    raise ValueError("inconsistent restart stages")
                if not 0 < p["first_ticks"] <= p["ticks"]:
                    raise ValueError("invalid first stream progress")
            rows.append(p)
    if len(rows) != (24 if long_gap else 32):
        raise ValueError("incomplete restart trials")
    return rows


def report(rows):
    for cap in (1440, 2880):
        group = [p for p in rows if p["capacity"] == cap]
        print(cap, "resumed stereo frames", len(group)*cap, "gap frames",
              stats(p["last"]-p["first"] for p in group))
        for key in ("recover_ns", "restart_ns"):
            print(key, "us median/p99/max", stats((p[key] for p in group), 1000),
                  "over 10 ms", sum(p[key] > 10_000_000 for p in group))
    for at in (22999, 24000, 24119, 30000, 36217, 42000, 52000, 53000):
        print(at, "inside gap", sum(p["at"] <= at < p["resume"] for p in rows),
              "inside refill", sum(p["resume"] <= at < p["end"] for p in rows))


if __name__ == "__main__":
    paths = sys.argv[1:] or [Path(__file__).with_name("restarts_first.tsv"),
                             Path(__file__).with_suffix(".tsv")]
    report([p for path in paths for p in load(path)])
