"""Check and summarize Instrument probe 1 --wasapi output. Python 3.10+."""
import csv
import math
import statistics
from collections import defaultdict


def summarize(rows, key):
    values = sorted(float(row[key]) for row in rows)
    return "/".join(f"{x:.3f}" for x in (
        statistics.median(values), values[(99 * len(values) - 1) // 100], values[-1]))


def analyze(rows):
    if len(rows) != 1024:
        raise ValueError("expected two 512-block passes")
    groups = defaultdict(list)
    capacity = int(rows[0]["frames"]) + int(rows[0]["padding"])
    for i, row in enumerate(rows):
        frames, pad = int(row["frames"]), int(row["padding"])
        interval, process, submit, peak = (float(row[k]) for k in
                                         ("interval_us", "process_us", "submit_us", "peak"))
        if (divmod(i, 512) != (int(row["pass"]), int(row["block"]))
                or not 0 < frames <= capacity <= 8192 or frames + pad != capacity
                or not all(math.isfinite(x) and x >= 0 for x in (interval, process, submit, peak))
                or process > submit or (i % 512 == 0 and (interval != 0 or peak == 0))):
            raise ValueError(f"invalid block {i}")
        groups[frames].append(row)
    print("frames count zero_padding process_us submit_us process_over submit_over")
    for width, group in [*sorted(groups.items()), ("all", rows)]:
        print(width, len(group), sum(int(x["padding"]) == 0 for x in group),
              *(summarize(group, k) for k in ("process_us", "submit_us")),
              *(sum(float(x[k]) > int(x["frames"]) * 1e6 / 48000 for x in group)
                for k in ("process_us", "submit_us")))
    print("interval_us", summarize([x for x in rows if int(x["block"])], "interval_us"))


if __name__ == "__main__":
    with open("wasapi.csv", newline="", encoding="ascii") as source:
        analyze(list(csv.DictReader(source)))
