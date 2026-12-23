"""Check Instrument probe 1 --paced CSV files in the current directory."""
import csv
import math
import statistics


def classify(start, duration, period):
    if start + duration <= period:
        return "on_time"
    if start >= period:
        return "expired"
    if duration > period:
        return "long_call"
    return "combined"


def analyze(width):
    period = width * 1e6 / 48000
    with open(f"paced-{width}.csv", encoding="ascii", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if len(rows) != 4096:
        raise ValueError("expected 4096 blocks")
    counts = dict.fromkeys(("on_time", "expired", "long_call", "combined"), 0)
    columns = {"start_delay_us": [], "wall_us": [], "finish_us": []}
    for i, row in enumerate(rows):
        start, duration, finish = (float(row[key]) for key in columns)
        if (int(row["block"]) != i or int(row["thread_cycles"]) < 0
                or not all(math.isfinite(x) and x >= 0 for x in (start, duration, finish))
                or not math.isclose(start + duration, finish, rel_tol=0, abs_tol=1e-7)):
            raise ValueError(f"{width} frames, invalid block {i}")
        counts[classify(start, duration, period)] += 1
        for key in columns:
            columns[key].append(float(row[key]))
    print(width, counts, "wall over period", sum(x > period for x in columns["wall_us"]))
    for name, data in columns.items():
        print(name, "median/p99/max", *(round(x, 3) for x in
              (statistics.median(data), sorted(data)[4055], max(data))))


if __name__ == "__main__":
    for frames in (64, 128, 480):
        analyze(frames)
