# SPDX-License-Identifier: MIT
"""Check chronological WASAPI packets and their internal DSP slices."""
import csv
from itertools import groupby
from pathlib import Path
import sys


def check(rows):
    if not rows:
        raise ValueError("empty trace")
    hz, requested, capacity = rows[0][:3]
    if hz not in (44100, 48000) or requested < 0 or capacity <= 0:
        raise ValueError("invalid device")
    starts = [0, hz, (hz+4)//8]
    packets = empty = late = over = 0
    gaps, margins, sizes, dsp = [], [], [], []
    runs = [(start, list(run)) for start, run in groupby(rows, lambda r: r[3])]
    if [start for start, _ in runs] != starts:
        raise ValueError("missing seek")
    for start, run in runs:
        pos = start
        for k, (_, group) in enumerate(groupby(run, lambda r: r[4])):
            blocks = list(group)
            header = blocks[0][:9]
            frames, padding, gap, service = header[5:]
            if (header[:5] != [hz, requested, capacity, start, k] or
                    not 0 <= padding < capacity or min(service, gap) < 0 or
                    frames != min(capacity-padding, 2*hz-pos) or frames <= 0):
                raise ValueError("invalid packet")
            end = pos+frames
            elapsed = 0
            for row in blocks:
                at, n, ns = row[9:]
                if row[:9] != header or at != pos or n != min(64, end-pos) or n <= 0 or ns < 0:
                    raise ValueError("invalid slice")
                pos += n
                elapsed += ns
                dsp.append(ns)
                over += ns*hz > n*10**9
            if pos != end or elapsed > service:
                raise ValueError("incomplete packet or inconsistent timing")
            packets += 1
            sizes.append(frames)
            if k:
                gaps.append(gap)
            if padding:
                margins.append(padding*10**9/hz-service)
                late += service*hz > padding*10**9
            else:
                empty += 1
        if pos != 2*hz:
            raise ValueError("truncated replay")
    return dict(hz=hz, requested=requested, capacity=capacity, packets=packets,
                min_packet=min(sizes), max_packet=max(sizes), slices=len(dsp),
                max_dsp_us=max(dsp)/1000, max_gap_us=max(gaps, default=0)/1000,
                min_margin_us=round(min(margins)/1000, 3) if margins else None,
                over=over, empty=empty, late=late)


def read(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)
        if next(reader, []) != "hz requested capacity start packet frames padding gap_ns service_ns pos n dsp_ns".split():
            raise ValueError("unexpected columns")
        return [list(map(int, row)) for row in reader]


if __name__ == "__main__":
    for path in sys.argv[1:] or [Path(__file__).with_name(f"ping-{mode}.csv") for mode in ("64", "64-min")]:
        print(Path(path).name, check(read(path)))
