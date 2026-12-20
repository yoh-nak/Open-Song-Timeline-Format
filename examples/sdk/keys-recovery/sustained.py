"""Count long silent ReleaseBuffer calls in full-length Keys runs, excluding prefill."""
from pathlib import Path
import sys

from handoff import load, stats
from timed_replay import NS, RATE

PREVIOUS_MAX = 9_498_800  # ns, recorded in handoff.tsv


def summarize(rows):
    live = [p for p in rows if p["packet"]]
    if not live:
        raise ValueError("no refills")
    durations = [p["release_ns"] for p in live]
    return {
        "refills": len(live),
        "release_us": stats(durations, 1000),
        "at_least_1ms": sum(t >= 1_000_000 for t in durations),
        "at_least_5ms": sum(t >= 5_000_000 for t in durations),
        "at_least_previous": sum(t >= PREVIOUS_MAX for t in durations),
        "release_over_packet": sum(p["release_ns"]*RATE > p["count"]*NS for p in live),
        "transfer_over_packet": sum(p["transfer_ns"]*RATE > p["count"]*NS for p in live),
        "submit_over_packet": sum(p["submit_ns"]*RATE > p["count"]*NS for p in live),
        "zero_before": sum(not p["remaining"] for p in live),
        "empty_at_entry": sum(not p["queued"] for p in live),
        "depleted_during_render_or_hold": sum(bool(p["queued"]) and not p["remaining"] for p in live),
        "zero_after": sum(not p["after_padding"] for p in live),
        "injected": sum(bool(p["delay_ms"]) for p in live),
    }


def report(rows):
    print("stereo frames", sum(p["count"] for p in rows))
    for cap in sorted({p["capacity"] for p in rows}):
        for mode in ("normal", "blocked"):
            group = [p for p in rows if p["capacity"] == cap and p["mode"] == mode]
            print(cap, mode, summarize(group))
    run = 0
    for p in rows:
        if not p["packet"]:
            run += 1
            resume = p["at"]
            continue
        if not p["remaining"]:
            at_end = p["before_ticks"] == (p["at"]-resume)*(p["frequency"]//RATE)
            print("empty: run, packet, song frame, entry padding, DSP us, delay ms, at end",
                  run, p["packet"], p["at"], p["queued"], p["dsp_ns"]/1000, p["delay_ms"], at_end)
        if p["release_ns"] >= 1_000_000:
            print("run, packet, song frame, release ns, padding before/after, delay ms",
                  run, p["packet"], p["at"], p["release_ns"], p["remaining"],
                  p["after_padding"], p["delay_ms"])


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("sustained.tsv")
    report(load(path, sustained=True))
