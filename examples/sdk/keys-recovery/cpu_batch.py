"""Check the original scheduler partitions and measure thread accounting granularity."""
import csv
from math import gcd
from pathlib import Path
import sys

from scheduler import windows, stats

ROOT = Path(__file__).parent
MODES = [(1, 0), (224, 0), (224, 35)]
FIELDS = "pass resume at blocks sleep_ms cpu_100ns wall_ns sleep_ns".split()


def targets():
    result = []
    for p in windows(ROOT / "scheduler.tsv"):
        if not p["packet"]:
            resume = p["at"]
            aligned = True
        aligned &= p["count"] % 480 == 0
        if p["packet"] and p["count"] == 480 and p["dsp_ns"] > 10_000_000:
            if not aligned or p["at"] + 224*480 > 11*72000:
                raise ValueError("cannot replay original partition")
            result.append((resume, p["at"]))
    if len(result) != 6:
        raise ValueError("unexpected scheduler fixture")
    return result


def load(path):
    positions = targets()
    groups = {key: [] for key in MODES}
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != FIELDS:
            raise ValueError("unexpected CPU batch header")
        for i, row in enumerate(reader):
            turn, resume, at, blocks, delay, cpu, wall, sleep = map(int, row)
            if (turn != i//18 or (resume, at) != positions[(turn+i//3) % 6]
                    or (blocks, delay) != MODES[(turn+i) % 3]
                    or cpu < 0 or not 0 <= sleep < wall or bool(delay) != bool(sleep)):
                raise ValueError(f"bad CPU batch row {i+1}")
            groups[blocks, delay].append((cpu*100, wall, sleep))
    if any(len(group) != 240 for group in groups.values()):
        raise ValueError("incomplete CPU replay")
    return groups


def report(groups):
    print("ms median / p99 / max. CPU is thread accounting, wall includes control sleep.")
    for mode, group in groups.items():
        cpu, wall, sleep = zip(*group)
        print(mode, "CPU", stats(cpu, 10**6), "wall", stats(wall, 10**6),
              "sleep", stats(sleep, 10**6))
        print("zero CPU", cpu.count(0), "CPU > wall", sum(c > w for c, w, _ in group),
              "CPU delta GCD ns", gcd(*cpu), "wall > audio duration",
              sum(w > mode[0]*10_000_000 for w in wall))


if __name__ == "__main__":
    report(load(sys.argv[1] if len(sys.argv) > 1 else ROOT / "cpu_batch.tsv"))
