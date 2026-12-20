"""Timed Keys refill model. Re-anchor to actual padding at each packet."""
from collections import Counter
import csv
from pathlib import Path
import sys

from refill import HEADER
from refill_cpu import load as load_cpu, stats

ROOT = Path(__file__).parent
FIELDS = HEADER + ["remaining", "probe_ns"]
RATE = 48000
NS = 10**9


def budget(queued, duration_ns):
    """Compare in frame-nanoseconds, without rounding the time to whole frames."""
    if queued < 0 or duration_ns < 0:
        raise ValueError("negative queue or duration")
    margin = queued*NS-duration_ns*RATE
    if not queued:
        return "already_empty", margin
    if not margin:
        return "exact", margin
    return ("late" if margin < 0 else "covered"), margin


def load(path, fields=FIELDS, *, sustained=False):
    length = 11*72000 if sustained else 72000
    rounds = 2 if sustained else 3
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != fields:
            raise ValueError("unexpected release-probe header")
        rows = []
        for line in reader:
            if len(line) != len(fields):
                raise ValueError("invalid field count")
            rows.append({k: v if k == "mode" else int(v) for k, v in zip(fields, line)})
    runs = []
    for p in rows:
        if not p["packet"]:
            runs.append([])
        if not runs:
            raise ValueError("missing prefill")
        runs[-1].append(p)
    sizes = sorted({r["capacity"] for r in rows})
    if len(runs) != 4*rounds or len(sizes) != 2 or not 0 < sizes[0] < sizes[1] <= 22000:
        raise ValueError(f"expected {rounds} rounds with two capacities and two modes")
    for i, run in enumerate(runs):
        cap = sizes[(i//4+i//2) % 2]
        mode = ("normal", "blocked")[(i//4+i) % 2]
        pos = resume = run[0]["at"]
        if not 22000 < resume <= 30192:
            raise ValueError("invalid recovery position")
        blocked = False
        available = 0
        for j, p in enumerate(run):
            q, left, n = p["queued"], p["remaining"], p["count"]
            due = mode == "blocked" and not blocked and pos-resume >= 9600 and q > 0
            if (p["capacity"] != cap or p["mode"] != mode or p["wait_ms"] != 30
                    or p["packet"] != j or pos != p["at"] or not 0 <= left <= q <= available
                    or not 0 < n == min(cap-q, length-pos)
                    or p["delay_ms"] != (35 if due else 0)
                    or not 0 <= p["probe_ns"] <= p["submit_ns"]
                    or (j == 0 and p["probe_ns"])):
                raise ValueError(f"inconsistent run {i+1}, packet {j}")
            blocked |= due
            # The remaining queue and the new packet bound the next queue reading.
            available = left+n
            pos += n
        if pos != length or blocked != (mode == "blocked"):
            raise ValueError("missing tail or control")
    return rows


def summary(rows, duration):
    live = [p for p in rows if p["packet"]]
    states = [budget(p["queued"], p[duration]) for p in live]
    counts = Counter(s for s, _ in states)
    headroom = min(m for s, m in states if s != "already_empty")
    print("frames", sum(p["count"] for p in rows), "refills", len(live),
          "elapsed us median/p99/max", stats((p[duration] for p in live), 1000),
          "minimum margin ms", round(headroom/(RATE*10**6), 6), dict(counts))
    if duration == "probe_ns":
        observed = [p["queued"] > 0 and not p["remaining"] for p in live]
        print("positive to zero", sum(observed), "boundary disagreements",
              sum(actual != (s in ("exact", "late")) for actual, (s, _) in zip(observed, states)))


def report(path):
    archive = [p for tag in "abcdef" for p in load_cpu(ROOT / f"cpu-{tag}.tsv")]
    probe = load(path)
    for cap in sorted({p["capacity"] for p in probe}):
        print(cap, "archived through release")
        historic = [p for p in archive if p["capacity"] == cap]
        if historic:
            summary(historic, "submit_ns")
        for mode in ("normal", "blocked"):
            print(cap, mode, "through second padding read")
            summary([p for p in probe if p["capacity"] == cap and p["mode"] == mode], "probe_ns")


if __name__ == "__main__":
    report(sys.argv[1] if len(sys.argv) > 1 else ROOT / "release.tsv")
