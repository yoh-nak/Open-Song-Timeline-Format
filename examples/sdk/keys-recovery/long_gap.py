"""Report suspended Keys recovery separately from real-time processing."""
from collections import Counter
from pathlib import Path
import sys

from restarts import load, stats


def report(rows):
    gaps = [p["last"]-p["first"] for p in rows]
    print("device frames", min(gaps), max(gaps), "chunks",
          sorted(Counter((n+8191)//8192 for n in gaps).items()))
    print("resumed stereo frames", sum(p["capacity"] for p in rows))
    print("offline suffix frames", sum(72000-p["end"] for p in rows))
    for cap in (1440, 2880):
        group = [p for p in rows if p["capacity"] == cap]
        print(cap, "us median/p99/max, over 10 ms")
        for key in ("recover_ns", "restart_ns", "progress_ns"):
            values = [p[key] for p in group]
            print(key, stats(values, 1000), sum(v > 10_000_000 for v in values))


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_suffix(".tsv")
    report(load(path, long_gap=True))
