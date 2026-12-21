"""Summarize elapsed stage times. Stream progress is outside the Start interval."""
from collections import Counter
from pathlib import Path
import sys

from restarts import STAGES, load, stats

ROOT = Path(__file__).parent
CAPTURES = [ROOT / f"stages{i}.tsv" for i in range(1, 9)]
BLOCK_NS = 10_000_000


def report(rows):
    print("stereo source frames", sum(p["capacity"] for p in rows))
    for cap in (1440, 2880):
        group = [p for p in rows if p["capacity"] == cap]
        print(cap, len(group), "restarts, us median/p99/max, over 10 ms")
        for key in STAGES + ["restart_ns", "progress_ns"]:
            values = [p[key] for p in group]
            print(key, stats(values, 1000), sum(v > BLOCK_NS for v in values))
        late = [p for p in group if p["restart_ns"] > BLOCK_NS]
        print("longest stage for late restarts",
              Counter(max(STAGES, key=p.get) for p in late))
        for p in late:
            key = max(STAGES, key=p.get)
            print("at", p["at"], "total us", p["restart_ns"]/1000, key, p[key]/1000)


if __name__ == "__main__":
    report([p for path in sys.argv[1:] or CAPTURES for p in load(path, stages=True)])
