"""Validate silent WASAPI handoff traces and summarize per-packet wall times."""
from pathlib import Path
import sys

import timed_replay as timing
from refill_cpu import stats

STAGES = ["get_ns", "copy_ns", "release_ns"]
FIELDS = timing.FIELDS + ["dsp_ns", *STAGES, "frequency", "before_ticks",
                          "after_ticks", "after_padding"]


def load(path, *, sustained=False, cycles=False, scheduler=False):
    fields = FIELDS + ["dsp_cycles"] if cycles else FIELDS
    if scheduler:
        fields = FIELDS + ["dsp_cycles", "tid", "qpc_hz", "begin_qpc", "end_qpc"]
    rows = timing.load(path, fields, sustained=sustained)
    for i, p in enumerate(rows, 1):
        if any(p[k] < 0 for k in fields if k != "mode"):
            raise ValueError(f"negative reading at {i}")
        freq = p["frequency"]
        if not freq or freq % timing.RATE or freq != rows[0]["frequency"]:
            raise ValueError(f"invalid stream clock at {i}")
        if not p["packet"]:
            resume = p["at"]
            ticks = available = 0
            if p["after_ticks"] or p["after_padding"] != p["capacity"]:
                raise ValueError(f"invalid prefill at {i}")
        sent = (p["at"]-resume)*(freq//timing.RATE)
        if not (ticks <= p["before_ticks"] <= sent
                and p["before_ticks"] <= p["after_ticks"] <= sent+p["count"]*(freq//timing.RATE)):
            raise ValueError(f"invalid stream position at {i}")
        if p["queued"] > available or p["after_padding"] > p["remaining"]+p["count"]:
            raise ValueError(f"queue grew without a submission at {i}")
        ticks, available = p["after_ticks"], p["after_padding"]
        p["transfer_ns"] = sum(p[k] for k in STAGES)
        prefix = p["probe_ns"] if p["packet"] else p["dsp_ns"]
        if p["dsp_ns"] > prefix or prefix+p["transfer_ns"] > p["submit_ns"]:
            raise ValueError(f"stages exceed measured interval at {i}")
    return rows


def report(rows):
    print("stereo frames", sum(p["count"] for p in rows))
    for cap in sorted({p["capacity"] for p in rows}):
        for mode in ("normal", "blocked"):
            group = [p for p in rows if p["capacity"] == cap and p["mode"] == mode and p["packet"]]
            print(cap, mode, "refills", len(group), "median / p99 / max in us")
            for k in ["dsp_ns", *STAGES, "transfer_ns", "submit_ns"]:
                print(k, stats((p[k] for p in group), 1000))
            print("zero before/after", sum(not p["remaining"] for p in group),
                  sum(not p["after_padding"] for p in group),
                  "position advanced", sum(p["after_ticks"] > p["before_ticks"] for p in group),
                  "padding removed", sum(p["after_padding"] < p["remaining"]+p["count"] for p in group))
            for k in ("transfer_ns", "submit_ns"):
                print(k, "over packet duration",
                      sum(p[k]*timing.RATE > p["count"]*timing.NS for p in group))


if __name__ == "__main__":
    report(load(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("handoff.tsv")))
