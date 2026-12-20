# SPDX-License-Identifier: MIT
"""Replay the packet boundaries of a validated 30-second CPU trace offline."""
import csv
import math
from pathlib import Path
from statistics import median
import subprocess
import sys

from check import read_trace, validate_trace

STAGES = ("gain", "delay", "meter", "chain", "packet_meter")


def schedule(trace):
    rows = read_trace(trace)
    validate_trace(trace, rows, continuous=True, profile=True, report=lambda *_: None)
    return int(rows[0]["hz"]), [int(r["frames"]) for r in rows], sum(int(r["parts"]) for r in rows)


def summarize_stages(rows, hz, sizes, blocks):
    if len(rows) != len(STAGES)*5:
        raise ValueError("Expected five complete rotations")
    for i, row in enumerate(rows):
        trial, order = divmod(i, len(STAGES))
        if int(row["trial"]) != trial+1 or row["stage"] != STAGES[(trial+1+order) % len(STAGES)]:
            raise ValueError("Unexpected stage order")
        if tuple(int(row[k]) for k in ("hz", "frames", "packets", "blocks")) != (
                hz, sum(sizes), len(sizes), blocks):
            raise ValueError("Different replay schedule")
        elapsed = float(row["elapsed_us"])
        if not math.isfinite(elapsed) or elapsed <= 0 or not 0 < int(row["cycles"]) < 2**64:
            raise ValueError("Invalid stage timing")
    return {stage: (median(float(r["elapsed_us"]) for r in rows if r["stage"] == stage),
                    median(int(r["cycles"]) for r in rows if r["stage"] == stage))
            for stage in STAGES}


def replay(host, trace, target):
    hz, sizes, blocks = schedule(trace)
    data = "\n".join(map(str, [hz, *sizes])) + "\n"
    output = subprocess.check_output([str(host.resolve()), "--stages"], input=data, text=True)
    summary = summarize_stages(list(csv.DictReader(output.splitlines())), hz, sizes, blocks)
    with target.open("x", encoding="ascii", newline="") as f:
        f.write(output)
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("Usage: python stages.py HOST_EXE|--check CPU_TRACE STAGE_CSV")
    trace, target = map(Path, sys.argv[2:])
    if sys.argv[1] == "--check":
        summary = summarize_stages(read_trace(target), *schedule(trace))
    else:
        summary = replay(Path(sys.argv[1]), trace, target)
    for stage, (us, cycles) in summary.items():
        print(f"{stage:14} median {us/1000:.4f} ms, {cycles} cycles")
