"""Correlate one Windows Keys host run with its own raw CSwitch edges."""
import csv
from pathlib import Path
import sys

from handoff import load, stats


def windows(path):
    rows = load(path, sustained=True, scheduler=True)
    previous = 0
    for p in rows:
        hz = p["qpc_hz"]
        span = p["end_qpc"] - p["begin_qpc"]
        if (not hz or not p["tid"] or hz != rows[0]["qpc_hz"] or p["tid"] != rows[0]["tid"]
                or p["begin_qpc"] < previous or span <= 0
                or (span + 1)*10**9 < p["dsp_ns"]*hz):
            raise ValueError("invalid render window")
        previous = p["end_qpc"]
    return rows


def correlate(rows, path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != ["tid", "qpc_hz", "qpc", "edge"]:
            raise ValueError("unexpected switch header")
        edges = []
        for tid, hz, tick, edge in reader:
            tick = int(tick)
            if (int(tid) != rows[0]["tid"] or int(hz) != rows[0]["qpc_hz"]
                    or edge not in ("in", "out") or tick < 0
                    or edges and (edges[-1][0] > tick or edges[-1][1] == edge)):
                raise ValueError("unmatched thread, clock or switch")
            edges.append((tick, edge))
    if not edges or edges[0][0] >= rows[0]["begin_qpc"] or edges[-1][0] <= rows[-1]["end_qpc"]:
        raise ValueError("switch trace does not bracket capture")
    # Both counters were read by the running thread. An off-CPU interval
    # crossing either endpoint indicates incompatible clocks or missing data.
    i = 0
    for p in rows:
        start, end = p["begin_qpc"], p["end_qpc"]
        while i < len(edges) and edges[i][0] < start:
            i += 1
        if not i or edges[i-1][1] != "in":
            raise ValueError("thread off CPU at start")
        off = 0
        while i < len(edges) and edges[i][0] < end:
            if i+1 >= len(edges) or edges[i+1][0] > end:
                raise ValueError("thread off CPU at end")
            off += edges[i+1][0] - edges[i][0]
            i += 2
        p["off_ticks"] = off
        p["scheduled_ticks"] = end-start-off


def report(rows):
    print("stereo frames", sum(p["count"] for p in rows))
    print("480 frames, us median/p99/max and count >10 ms")
    for cap in (1440, 2880):
        for mode in ("normal", "blocked"):
            group = [p for p in rows if p["capacity"] == cap and p["mode"] == mode
                     and p["packet"] and p["count"] == 480]
            if not group:
                raise ValueError("no comparable refills")
            print(cap, mode, len(group))
            hz = group[0]["qpc_hz"]
            for key in ("dsp_ns", "window_ticks", "scheduled_ticks", "off_ticks"):
                if key == "window_ticks":
                    values = [p["end_qpc"]-p["begin_qpc"] for p in group]
                elif key in group[0]:
                    values = [p[key] for p in group]
                else:
                    print(key, "unmeasured")
                    continue
                rate = 10**9 if key == "dsp_ns" else hz
                print(key, stats(values, rate/10**6), sum(v*100 > rate for v in values))


if __name__ == "__main__":
    if len(sys.argv) > 3:
        raise SystemExit("scheduler.py [scheduler.tsv [switches.tsv]]")
    data = windows(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_suffix(".tsv"))
    if len(sys.argv) == 3:
        correlate(data, sys.argv[2])
    report(data)
