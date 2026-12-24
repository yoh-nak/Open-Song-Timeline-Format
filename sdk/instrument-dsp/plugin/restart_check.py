"""Verify the final automated CLAP setup and its stopped routing change."""
import argparse
import csv
from pathlib import Path

import recall
import reroute
import wasapi


def verify(captured, moved, recovered=False):
    if recall.inspect_record(captured) != "ok" or recall.inspect_record(moved) != "ok":
        raise ValueError("invalid setup record")
    for channel in range(16):
        start = 32 + 6 * channel
        final = bytes(((channel+2) % 4, 62+channel, 125-8*channel,
                       72+channel, 92-channel, 42+channel))
        if captured[start:start+6] != final:
            raise ValueError(f"stale automation on source channel {channel}")
    if recovered:
        if moved != captured:
            raise ValueError("rollback changed the setup")
        return
    before = {str(i): i for i in range(16)}
    after = {key: (i+5) % 16 for key, i in before.items()}
    reason, expected = reroute.prepare(captured, before, after)
    if reason != "ok" or expected != moved:
        raise ValueError("incorrect destination setup")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--recovered", action="store_true")
    parser.add_argument("--timed", action="store_true", help="require restart and thread timing data")
    args = parser.parse_args()
    recovered = args.recovered
    result = "recovered.bin" if recovered else "moved.bin"
    trace = "wasapi-recovered.csv" if recovered else "wasapi-automation-restart.csv"
    verify(Path("captured.bin").read_bytes(), Path(result).read_bytes(), recovered)
    with open(trace, newline="", encoding="ascii") as stream:
        rows = list(csv.DictReader(stream))
    if not rows or "param_events" not in rows[0] or ("recovered" in rows[0]) != recovered:
        raise ValueError("missing automation trace")
    if args.timed and "restart_us" not in rows[0]:
        raise ValueError("missing restart timings")
    wasapi.analyze(rows)
    print("96 final targets verified", result)
