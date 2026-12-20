"""Check and summarize clock_recovery --startup (48 kHz stereo)."""
import csv
from pathlib import Path
from statistics import median
import sys

POINTS = ("pre", "post", "before", "after")
FIELDS = ("capacity frequency resume hold_ms start_ns to_wait_ns wait_ns".split()
          + [f"{p}_{k}" for p in POINTS for k in ("device", "ticks", "padding")]
          + ["refills", "end_ticks"])


def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != FIELDS:
            raise ValueError("unexpected startup header")
        lines = list(reader)
    if len(lines) != 24 or any(len(line) != len(FIELDS) for line in lines):
        raise ValueError("expected six complete four-trial rounds")
    rows = [dict(zip(FIELDS, map(int, line))) for line in lines]
    sizes = sorted({r["capacity"] for r in rows})
    if len(sizes) != 2 or not 0 < sizes[0] < sizes[1] <= 22000:
        raise ValueError("two distinct queue sizes required")
    for i, r in enumerate(rows):
        cap, freq, resume = r["capacity"], r["frequency"], r["resume"]
        if (min(r.values()) < 0 or not freq or freq % 48000 or freq != rows[0]["frequency"]
                or cap != sizes[(i//4+i//2) % 2] or r["hold_ms"] != 45*((i//4+i) % 2)
                or not 22000 < resume <= 30192 or not r["start_ns"]
                or (r["hold_ms"] and not r["to_wait_ns"])):
            raise ValueError(f"invalid configuration at trial {i+1}")
        scale = freq//48000
        if (r["pre_ticks"] or r["pre_padding"] != cap
                or r["end_ticks"] != (72000-resume)*scale
                or not (72000-resume-cap <= r["refills"]*cap and r["refills"] <= 72000-resume-cap)):
            raise ValueError(f"invalid prefill or drain at trial {i+1}")
        previous = (0, 0, cap)
        r["first_empty"] = "none"
        for point in POINTS:
            device, ticks, padding = (r[f"{point}_{k}"] for k in ("device", "ticks", "padding"))
            if (device < previous[0] or not previous[1] <= ticks <= cap*scale
                    or padding > previous[2]):
                raise ValueError(f"inconsistent {point} sample at trial {i+1}")
            if not padding and r["first_empty"] == "none":
                r["first_empty"] = point
            previous = device, ticks, padding
        r["finished_before_wait"] = r["before_ticks"] == cap*scale
    return rows


def report(rows):
    print("stereo frames", sum(72000-r["resume"] for r in rows))
    for cap in sorted({r["capacity"] for r in rows}):
        for hold in (0, 45):
            group = [r for r in rows if r["capacity"] == cap and r["hold_ms"] == hold]
            times = [r["start_ns"] for r in group]
            print(cap, hold, "Start median/max ms", median(times)/1e6, max(times)/1e6,
                  "first empty post/before/after",
                  *(sum(r["first_empty"] == p for r in group) for p in POINTS[1:]),
                  "finished before wait", sum(r["finished_before_wait"] for r in group))
    for i, r in enumerate(rows, 1):
        if r["first_empty"] != "none":
            p = r["first_empty"]
            print(i, p, r[p+"_ticks"]*48000/r["frequency"], "of", r["capacity"])


if __name__ == "__main__":
    report(load(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("startup.tsv")))
