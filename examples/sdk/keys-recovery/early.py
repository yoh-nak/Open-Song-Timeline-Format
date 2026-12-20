"""Validate complete --early runs and report the first release after the decision."""
import csv
from pathlib import Path
from statistics import median
import sys

FIELDS = ("capacity frequency resume hold_ms policy start_ns check_ns padding ticks "
          "early_frames before_wait after_wait wait_ns first_padding first_count "
          "release_ns refills empty end_ticks").split()


def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != FIELDS:
            raise ValueError("unexpected early-refill header")
        lines = list(reader)
    if len(lines) != 32 or any(len(line) != len(FIELDS) for line in lines):
        raise ValueError("expected sixteen complete pairs")
    rows = [{k: v if k == "policy" else int(v) for k, v in zip(FIELDS, line)} for line in lines]
    return validate(rows)


def validate(rows, *, frame_pairs=False):
    if len(rows) != 32:
        raise ValueError("expected sixteen complete pairs")
    sizes = sorted({r["capacity"] for r in rows})
    if len(sizes) != 2 or not 0 < sizes[0] < sizes[1] <= 22000:
        raise ValueError("expected two queue sizes")
    for i, r in enumerate(rows):
        round_id = i//8
        cap, freq, resume = r["capacity"], r["frequency"], r["resume"]
        if (any(v < 0 for k, v in r.items() if k != "policy")
                or cap != sizes[(round_id+i//4) % 2]
                or r["hold_ms"] != (0 if frame_pairs else 15*((round_id+i//2) % 2))
                or r["policy"] != ("wait", "fill")[(round_id+i) % 2]
                or not freq or freq % 48000 or freq != rows[0]["frequency"]
                or not 22000 < resume <= 30192):
            raise ValueError(f"invalid trial order or configuration at {i+1}")
        scale = freq//48000
        early = cap-r["padding"] if r["policy"] == "fill" else 0
        if (r["padding"] > cap or r["ticks"] > cap*scale or r["early_frames"] != early
                or not r["after_wait"] <= r["before_wait"] <= r["padding"]+early):
            raise ValueError(f"invalid initial fill or wake at {i+1}")
        first = r["first_padding"]
        if (first >= cap or first+r["first_count"] != cap
                or (early and first != r["padding"])
                or (not early and (r["release_ns"] < r["wait_ns"]
                                   or (r["after_wait"] < cap and first != r["after_wait"])))):
            raise ValueError(f"invalid first release at {i+1}")
        remaining = 72000-resume-cap-r["first_count"]
        if (not 0 <= r["empty"]-int(first == 0) <= r["refills"]-1
                or not r["refills"]-1 <= remaining <= (r["refills"]-1)*cap
                or r["end_ticks"] != (72000-resume)*scale):
            raise ValueError(f"invalid refill totals or stream end at {i+1}")
    return rows


def report(rows):
    print("stereo suffix frames", sum(72000-r["resume"] for r in rows))
    for cap in sorted({r["capacity"] for r in rows}):
        for hold in (0, 15):
            group = [r for r in rows if r["capacity"] == cap and r["hold_ms"] == hold]
            for policy in ("wait", "fill"):
                trials = [r for r in group if r["policy"] == policy]
                times = [r["release_ns"] for r in trials]
                print(cap, hold, policy, "early", sum(bool(r["early_frames"]) for r in trials),
                      "empty at check", sum(not r["padding"] for r in trials),
                      "first empty", sum(not r["first_padding"] for r in trials),
                      "empty/refills", sum(r["empty"] for r in trials), sum(r["refills"] for r in trials),
                      "release median/max us", median(times)/1000, max(times)/1000)


if __name__ == "__main__":
    report(load(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("early.tsv")))
