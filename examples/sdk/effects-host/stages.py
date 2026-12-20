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


METER_STAGES = ("push", "read_live", "push_live")


def schedule(trace):
    if str(trace) == "fixed44100":
        # Widths 1,7,64,127,257,512 truncate to five then one block per pair.
        return 44100, [441]*3000, 9000
    rows = read_trace(trace)
    validate_trace(trace, rows, continuous=True, profile=True, report=lambda *_: None)
    return int(rows[0]["hz"]), [int(r["frames"]) for r in rows], sum(int(r["parts"]) for r in rows)


def summarize_stages(rows, hz, sizes, blocks, *, meter=False):
    stages, trials = (METER_STAGES, 6) if meter else (STAGES, 5)
    if len(rows) != len(stages)*trials:
        raise ValueError("Incomplete rotations")
    for i, row in enumerate(rows):
        trial, order = divmod(i, len(stages))
        if int(row["trial"]) != trial+1 or row["stage"] != stages[(trial+1+order) % len(stages)]:
            raise ValueError("Unexpected stage order")
        if tuple(int(row[k]) for k in ("hz", "frames", "packets", "blocks")) != (
                hz, sum(sizes), len(sizes), 0 if row["stage"] == "read_live" else blocks):
            raise ValueError("Different replay schedule")
        elapsed = float(row["elapsed_us"])
        if not math.isfinite(elapsed) or elapsed <= 0 or not 0 < int(row["cycles"]) < 2**64:
            raise ValueError("Invalid stage timing")
    return {stage: (median(float(r["elapsed_us"]) for r in rows if r["stage"] == stage),
                    median(int(r["cycles"]) for r in rows if r["stage"] == stage))
            for stage in stages}


def replay(host, trace, target, *, meter=False):
    hz, sizes, blocks = schedule(trace)
    data = "\n".join(map(str, [hz, *sizes])) + "\n"
    output = subprocess.check_output([str(host.resolve()), "--meter-cost" if meter else "--stages"], input=data, text=True)
    summary = summarize_stages(list(csv.DictReader(output.splitlines())), hz, sizes, blocks, meter=meter)
    with target.open("x", encoding="ascii", newline="") as f:
        f.write(output)
    return summary


if __name__ == "__main__":
    args = sys.argv[1:]
    meter = args[:1] == ["--meter"]
    if meter:
        args = args[1:]
    if len(args) != 3:
        raise SystemExit("Usage: python stages.py [--meter] HOST_EXE|--check CPU_TRACE|fixed44100 STAGE_CSV")
    host, trace, target = args
    if host == "--check":
        summary = summarize_stages(read_trace(target), *schedule(trace), meter=meter)
    else:
        summary = replay(Path(host), trace, Path(target), meter=meter)
    for stage, (us, cycles) in summary.items():
        print(f"{stage:14} median {us/1000:.4f} ms, {cycles} cycles")
