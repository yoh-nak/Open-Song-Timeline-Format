# SPDX-License-Identifier: MIT
"""Check stopped transport positions and reconstruct the first stereo pair by tap summation."""
import csv
import math
from pathlib import Path
import sys

from check_dense import changes


def sample(hz, frame, channel):
    lag = (hz+4)//8
    phase = frame % 32
    wet = (.5+(phase+1)/32 if phase < 8 else
           .75-(phase-7)/16 if phase < 16 else (phase-15)/32)
    result = 0.
    for tap, i in enumerate(range(frame, -1, -lag)):
        if i >= 2*hz-lag:
            continue
        if (channel+tap) % 2:
            value = (i % 17-8)/128
        else:
            value = (i % 31-15)/256 if i else .5
        result += value*(wet*.5**(tap-1) if tap else 1-wet)
    return result


def read(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def check(rows):
    if len(rows) != 8:
        raise ValueError("incomplete restart sequence")
    hz = int(rows[0]["hz"])
    if hz not in (44100, 48000):
        raise ValueError("sample rate")
    lag = (hz+4)//8
    targets = [0, hz+5, hz+5, lag+7, hz+8, hz+5, 2*hz-lag, 0]
    pos = 0
    for k, (row, target) in enumerate(zip(rows, targets)):
        start = pos if k == 1 else target
        end = min(2*hz, start+hz//4+13)
        keys = ("hz", "from", "target", "rejected", "start", "frames", "events")
        expected = (hz, pos, target, int(k == 1), start, end-start, changes(end)-changes(start))
        if tuple(int(row[key]) for key in keys) != expected:
            raise ValueError(f"restart position or events at row {k+1}")
        for channel, key in enumerate(("left", "right")):
            if not math.isclose(float(row[key]), sample(hz, start, channel), rel_tol=0, abs_tol=1e-8):
                raise ValueError(f"wrong {key} at row {k+1}")
        calls = int(row["calls"])
        if not 0 < calls <= end-start or not 0 <= int(row["peak_dsp_ns"]) <= int(row["peak_service_ns"]):
            raise ValueError("invalid processing times")
        if int(row["seek_ns"]) < 0 or any(not 0 <= int(row[key]) <= calls for key in ("over", "empty", "late")):
            raise ValueError("invalid counters")
        pos = end
    totals = {key: sum(int(row[key]) for row in rows)
              for key in ("frames", "calls", "events", "over", "empty", "late")}
    for key in ("seek_ns", "peak_dsp_ns", "peak_service_ns"):
        totals[key] = max(int(row[key]) for row in rows)
    return totals


if __name__ == "__main__":
    print(check(read(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("ping-restart.csv"))))
