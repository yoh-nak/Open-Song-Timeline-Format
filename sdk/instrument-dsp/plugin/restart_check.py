"""Verify the final automated CLAP setup and its stopped routing change."""
import argparse
import csv
from pathlib import Path

import recall
import reroute
import wasapi


def verify(captured, moved, recovered=False, shift=0):
    if recall.inspect_record(captured) != "ok" or recall.inspect_record(moved) != "ok":
        raise ValueError("invalid setup record")
    for channel in range(16):
        start = 32 + 6 * ((channel + shift) % 16)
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


def verify_transitions(data, final):
    size = 132
    if len(data) != 200 * 2 * size:
        raise ValueError("expected 200 pairs of setup records")
    previous = None
    for i in range(200):
        pos = 2 * size * i
        before = data[pos:pos+size]
        after = data[pos+size:pos+2*size]
        if previous is not None and before != previous:
            raise ValueError(f"discontinuous state at transition {i+1}")
        verify(before, after, i % 2 == 1, ((i+1)//2 * 5) % 16)
        previous = after
    if previous != final:
        raise ValueError("final snapshot differs from transition history")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--recovered", action="store_true")
    mode.add_argument("--loop", action="store_true")
    mode.add_argument("--retained", action="store_true")
    mode.add_argument("--parallel", action="store_true")
    parser.add_argument("--timed", action="store_true", help="require restart and thread timing data")
    args = parser.parse_args()
    retained = args.retained or args.parallel
    loop = args.loop or retained
    recovered = args.recovered or loop
    result = "recovered.bin" if recovered else "moved.bin"
    trace = "wasapi-recovered.csv" if recovered else "wasapi-automation-restart.csv"
    if loop:
        trace = "wasapi-restart-retained.csv" if args.retained else "wasapi-restart-loop.csv"
        if args.parallel:
            trace = "wasapi-parallel.csv"
        if Path("moved.bin").read_bytes() != Path("captured.bin").read_bytes():
            raise ValueError("last rotation did not persist")
    verify(Path("captured.bin").read_bytes(), Path(result).read_bytes(), recovered,
           (100 * 5) % 16 if loop else 0)
    with open(trace, newline="", encoding="ascii") as stream:
        rows = list(csv.DictReader(stream))
    if not rows or "param_events" not in rows[0] or ("recovered" in rows[0]) != recovered:
        raise ValueError("missing automation trace")
    if ("restart_loop" in rows[0]) != loop:
        raise ValueError("wrong restart mode")
    if ("peer_a_cycles" in rows[0]) != args.parallel:
        raise ValueError("wrong parallel mode")
    if retained or "retained" in rows[0]:
        if rows[0].get("retained") != str(int(retained)):
            raise ValueError("wrong MMCSS mode")
        verify_transitions(Path("transitions.bin").read_bytes(), Path(result).read_bytes())
        print("200 state transitions verified")
    if args.timed and "restart_us" not in rows[0]:
        raise ValueError("missing restart timings")
    wasapi.analyze(rows)
    print("96 final targets verified", result)
