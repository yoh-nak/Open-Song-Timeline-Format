# SPDX-License-Identifier: MIT
"""Recompute event counts and queue estimates for --wasapi-dense."""
import csv
from pathlib import Path
import sys


def changes(end):
    cycles, rest = divmod(end, 32)
    return 18*cycles + (rest > 0) + (rest > 8) + max(0, rest-16)


def read(path, *, short=False):
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        header = "hz capacity pos frames events padding gap_ns dsp_ns service_ns".split()
        if short:
            header.extend("requested block_pos block_n block_ns".split())
        if next(reader, []) != header:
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


def check_short(rows):
    """Validate packet and DSP budgets separately for the limiter release run."""
    if not rows:
        raise ValueError("empty trace")
    packets = []
    if len(rows[0]) != 13:
        raise ValueError("invalid block header width")
    requested = rows[0][9]
    at = elapsed = over = 0
    sizes, costs, replay = [], [], []
    for row in rows:
        hz, cap, pos, frames, _, _, _, dsp, _, period, start, n, cost = row
        if not packets or pos != packets[-1][2]:
            packets.append(row[:9])
            elapsed = 0
        elapsed += cost
        if (row[:9] != packets[-1] or not 0 < requested == period <= cap or
                not pos <= start == at < pos+frames or n != min(64, pos+frames-start)
                or cost < 0 or elapsed > dsp):
            raise ValueError(f"invalid block at {at}")
        boundary = max(1, (start+8191)//8192)*8192
        if boundary < min(start+n, 30*hz-65):
            replay.append(cost)
        sizes.append(n)
        costs.append(cost)
        over += cost*hz > n*10**9
        at += n
    result = check(packets, peak_tail=True)
    if at != result["frames"] or len(replay) != (at-66)//8192:
        raise ValueError("incomplete blocks or replay coverage")
    return dict(result, requested=requested, blocks=len(rows), min_block=min(sizes),
                max_block=max(sizes), block_peak_us=max(costs)/1000, block_over=over,
                replay_blocks=len(replay), replay_block_peak_us=max(replay)/1000)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--peak-release-64-min"]:
        for path in sys.argv[2:] or [Path(__file__).with_name("peak-release-64-min.csv")]:
            print(check_short(read(path, short=True)))
        sys.exit(0)
    tail=sys.argv[1:2]==["--peak-tail"]
    for path in sys.argv[2 if tail else 1:] or [Path(__file__).with_name("peak-tail.csv" if tail else "ping-dense.csv")]:
        print(check(read(path),peak_tail=tail))
