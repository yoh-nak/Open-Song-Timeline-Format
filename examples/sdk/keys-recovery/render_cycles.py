"""Compare the archived slow block with its neighbours and live render intervals."""
import csv
from pathlib import Path
from statistics import median
import sys

from handoff import load, stats

ROOT = Path(__file__).parent
CENTER = 475120
WIDTH = 480
POSITIONS = range(CENTER-4*WIDTH, CENTER+5*WIDTH, WIDTH)


def original():
    rows = load(ROOT / "sustained.tsv", sustained=True)
    # All writes up to the target divide into consecutive full DSP blocks.
    if (rows[0]["at"] != 23440 or rows[934]["at"] != CENTER
            or rows[934]["dsp_ns"] != 28548100
            or any(p["packet"] != i or p["count"] % WIDTH for i, p in enumerate(rows[:938]))):
        raise ValueError("unexpected original render partition")
    return rows[934]


def focus(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != ["pass", "at", "cycles", "dsp_ns"]:
            raise ValueError("unexpected focus header")
        groups = {p: [] for p in POSITIONS}
        for i, row in enumerate(reader):
            repeat, at, cycles, ns = map(int, row)
            if (repeat != i//9 or at != POSITIONS[(repeat+i) % 9]
                    or cycles <= 0 or ns < 0):
                raise ValueError(f"invalid focus sample {i+1}")
            groups[at].append((cycles, ns))
    if any(len(g) != 225 for g in groups.values()):
        raise ValueError("incomplete focus passes")
    return groups


def describe(samples):
    cycles, ns = zip(*samples)
    return (stats(cycles), stats(ns, 1000), sum(t > 10_000_000 for t in ns))


def report(groups, rows):
    print("480 frames: cycles and elapsed us (median/p99/max), over 10 ms")
    for at, samples in groups.items():
        print(at, *describe(samples))
    ratios = [c / median(groups[at][i][0] for at in POSITIONS if at != CENTER)
              for i, (c, _) in enumerate(groups[CENTER])]
    print("median within-pass target/neighbor cycles", median(ratios))
    print("stereo frames", sum(p["count"] for p in rows))
    for cap in sorted({p["capacity"] for p in rows}):
        for mode in ("normal", "blocked"):
            live = [p for p in rows if p["capacity"] == cap and p["mode"] == mode and p["packet"]]
            full = [(p["dsp_cycles"], p["dsp_ns"]) for p in live if p["count"] == WIDTH]
            print(cap, mode, "full blocks", len(full), *describe(full),
                  "empty on entry", sum(not p["queued"] for p in live),
                  "drained", sum(p["queued"] > 0 and not p["remaining"] for p in live),
                  "all refills", len(live), "over packet length",
                  sum(p["dsp_ns"]*48000 > p["count"]*10**9 for p in live))
    for p in rows:
        if p["packet"] and (p["at"] <= CENTER < p["at"]+p["count"]
                            or p["dsp_ns"]*48000 > p["count"]*10**9):
            print(p["capacity"], p["mode"], "at, count, cycles, us, queue, remaining",
                  p["at"], p["count"], p["dsp_cycles"], p["dsp_ns"]/1000,
                  p["queued"], p["remaining"])


if __name__ == "__main__":
    original()
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    report(focus(folder / "focus.tsv"), load(folder / "cycles.tsv", sustained=True, cycles=True))
