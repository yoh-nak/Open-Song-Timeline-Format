# SPDX-License-Identifier: MIT
"""Recompute event counts and queue estimates for --wasapi-dense."""
import csv
from pathlib import Path
import sys


def changes(end):
    cycles, rest = divmod(end, 32)
    return 18*cycles + (rest > 0) + (rest > 8) + max(0, rest-16)


def read(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        if next(reader, []) != "hz capacity pos frames events padding gap_ns dsp_ns service_ns".split():
            raise ValueError("unexpected dense trace header")
        return [tuple(map(int, row)) for row in reader]


def check(rows, *, peak_tail=False):
    if not rows:
        raise ValueError("empty trace")
    hz, capacity = rows[0][:2]
    if hz not in (44100, 48000) or capacity <= 0:
        raise ValueError("invalid stream")
    end=30*hz-(65 if peak_tail else 0)
    at = total = over = empty = late = 0
    margins, costs, gaps, sizes = [], [], [], []
    for rate, cap, pos, n, count, pad, gap, dsp, service in rows:
        if (rate != hz or cap != capacity or pos != at or n <= 0 or
                not 0 <= pad < cap or n != min(cap-pad, 30*hz-pos) or
                count != changes(min(end,pos+n))-changes(min(end,pos)) or gap < 0 or not 0 <= dsp <= service):
            raise ValueError(f"invalid packet at {at}")
        if at:
            gaps.append(gap)
        at += n
        total += count
        sizes.append(n)
        costs.append(dsp)
        over += dsp*hz > n*10**9
        if pad:
            margins.append(pad*10**9/hz-service)
            late += service*hz > pad*10**9
        else:
            empty += 1
    if at != 30*hz:
        raise ValueError("incomplete run")
    return dict(hz=hz, packets=len(rows), frames=at, events=total,
                min_n=min(sizes), max_n=max(sizes), peak_us=max(costs)/1000,
                max_gap_us=max(gaps, default=0)/1000,
                min_margin_us=round(min(margins)/1000, 3) if margins else None,
                over=over, empty=empty, late=late)


if __name__ == "__main__":
    tail=sys.argv[1:2]==["--peak-tail"]
    for path in sys.argv[2 if tail else 1:] or [Path(__file__).with_name("peak-tail.csv" if tail else "ping-dense.csv")]:
        print(check(read(path),peak_tail=tail))
