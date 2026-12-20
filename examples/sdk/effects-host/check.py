# SPDX-License-Identifier: MIT
"""Validate a complete host trace and keep queue observations separate from DSP time."""
import csv
import math
from pathlib import Path
import sys


def summarize(path, delayed=False):
    with Path(path).open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("No packets")
    hz, capacity, period = (int(rows[0][key]) for key in ("hz", "capacity", "period_100ns"))
    if hz not in (44100, 48000) or min(capacity, period) <= 0:
        raise ValueError("Invalid stream")
    pos = cursor = empty = late = service_late = low = 0
    times, gaps, forced = [], [], 0
    widths = (1, 7, 64, 127, 257, 512)
    for r in rows:
        if tuple(int(r[k]) for k in ("hz", "capacity", "period_100ns")) != (hz, capacity, period):
            raise ValueError("Stream changed")
        n, queued = int(r["frames"]), int(r["queued"])
        if int(r["start"]) != pos or not 0 <= queued < capacity or n != min(capacity-queued, 5*hz-pos) or n <= 0:
            raise ValueError("Invalid packet or gap")
        remaining = n
        first = cursor
        while remaining:
            remaining -= min(remaining, widths[cursor % len(widths)])
            cursor += 1
        if cursor-first != int(r["parts"]):
            raise ValueError("Partition mismatch")
        pos += n
        dsp, service = float(r["dsp_us"]), float(r["service_us"])
        if not 0 <= dsp <= service or not math.isfinite(service):
            raise ValueError("Invalid timing")
        gap, flag = float(r["gap_us"]), int(r["forced"])
        if not math.isfinite(gap) or gap < 0 or flag not in (0, 1):
            raise ValueError("Invalid service gap")
        if flag:
            if pos-n < hz or queued or gap <= capacity*1e6/hz:
                raise ValueError("Delayed packet did not expose starvation")
            forced += 1
        if not queued:
            gaps.append(round(gap, 1))
        times.append(dsp)
        empty += queued == 0
        late += dsp > n * 1e6 / hz
        service_late += service > period / 10
        low += queued > 0 and service > queued * 1e6 / hz
    if forced != int(delayed):
        raise ValueError("Unexpected delay marker count")
    if pos != 5*hz:
        raise ValueError("Truncated trace")
    print(f"{path}: {hz} Hz, {pos} frames, {len(rows)} packets, {cursor} DSP blocks, "
          f"p99={sorted(times)[math.ceil(.99*len(times))-1]:.3f} us, max={max(times):.3f} us, "
          f"DSP>packet={late}, service>period={service_late}, service>positive padding={low}, empty={empty}, gaps_us={gaps}, forced={forced}")
    return empty


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("Usage: python check.py normal.csv [delayed.csv]")
    summarize(sys.argv[1])
    if len(sys.argv) == 3 and not summarize(sys.argv[2], True):
        raise SystemExit("Delayed run failed to expose an empty queue")
