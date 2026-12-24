"""Verify the final automated CLAP setup and its stopped routing change."""
import csv
from pathlib import Path

import recall
import reroute
import wasapi


def verify(captured, moved):
    if recall.inspect_record(captured) != "ok" or recall.inspect_record(moved) != "ok":
        raise ValueError("invalid setup record")
    for channel in range(16):
        start = 32 + 6 * channel
        final = bytes(((channel+2) % 4, 62+channel, 125-8*channel,
                       72+channel, 92-channel, 42+channel))
        if captured[start:start+6] != final:
            raise ValueError(f"stale automation on source channel {channel}")
    before = {str(i): i for i in range(16)}
    after = {key: (i+5) % 16 for key, i in before.items()}
    reason, expected = reroute.prepare(captured, before, after)
    if reason != "ok" or expected != moved:
        raise ValueError("incorrect destination setup")


if __name__ == "__main__":
    verify(Path("captured.bin").read_bytes(), Path("moved.bin").read_bytes())
    with open("wasapi-automation-restart.csv", newline="", encoding="ascii") as stream:
        rows = list(csv.DictReader(stream))
    if not rows or "param_events" not in rows[0]:
        raise ValueError("missing automation trace")
    wasapi.analyze(rows)
    print("96 final targets and rotated setup verified")
