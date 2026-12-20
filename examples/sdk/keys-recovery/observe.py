"""Validate WASAPI wait observations, including wakes that did not trigger a write."""
import csv
from itertools import groupby
from pathlib import Path
import sys

from refill_cpu import stats

FIELDS = ("wait_ms mode capacity frequency resume index at kind ns device0 ticks0 padding0 "
          "device1 ticks1 padding1").split()


def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != FIELDS:
            raise ValueError("unexpected observation header")
        data = []
        for row in reader:
            if len(row) != len(FIELDS):
                raise ValueError("wrong field count")
            data.append({k: v if k in ("mode", "kind") else int(v) for k, v in zip(FIELDS, row)})
    runs = [(key, list(g)) for key, g in groupby(data, lambda r: (r["wait_ms"], r["mode"]))]
    if [key for key, _ in runs] != [(w, m) for w in (30, 60, 90) for m in ("normal", "delayed")]:
        raise ValueError("expected six ordered runs")
    capacity, frequency = data[0]["capacity"], data[0]["frequency"]
    if not 0 < capacity <= 22000 or frequency <= 0 or frequency % 48000:
        raise ValueError("invalid clock or capacity")
    scale = frequency // 48000
    for (_, mode), run in runs:
        resume = run[0]["resume"]
        if not 22000 < resume <= 30192:
            raise ValueError("invalid resume target")
        at = resume + capacity
        device = ticks = 0
        pending = injected = False
        for index, r in enumerate(run):
            if (r["resume"] != resume or r["capacity"] != capacity or r["frequency"] != frequency
                    or r["index"] != index or r["at"] != at or r["ns"] < 0
                    or r["kind"] != ("sleep" if pending else "wait")):
                raise ValueError(f"unexpected interval {index}")
            sent = (at-resume)*scale
            if not (device <= r["device0"] <= r["device1"]
                    and ticks <= r["ticks0"] <= r["ticks1"] <= sent
                    and 0 <= r["padding1"] <= r["padding0"] <= capacity):
                raise ValueError(f"invalid position at {index}")
            if pending and (device, ticks, padding) != (r["device0"], r["ticks0"], r["padding0"]):
                raise ValueError("unconnected stall")
            device, ticks, padding = r["device1"], r["ticks1"], r["padding1"]
            injected |= pending
            pending = mode == "delayed" and not injected and at-resume >= 9600 and at < 72000
            r["write"] = 0 if pending else min(capacity-padding, 72000-at)
            r["device_frames"] = device-r["device0"]
            r["stream_frames"] = (ticks-r["ticks0"])/scale
            r["dequeued"] = r["padding0"]-padding
            r["played_all"] = ticks == sent
            at += r["write"]
        if (at != 72000 or run[-1]["at"] != 72000 or padding or ticks != (72000-resume)*scale
                or injected != (mode == "delayed")):
            raise ValueError("incomplete drain or missing control")
    return data


def report(paths):
    rows = [r for path in paths for r in load(path)]
    if not rows:
        raise ValueError("no observations")
    for cap in sorted({r["capacity"] for r in rows}):
        for mode in ("normal", "delayed"):
            group = [r for r in rows if r["capacity"] == cap and r["mode"] == mode]
            waits = [r for r in group if r["kind"] == "wait" and r["at"] < 72000]
            writes = [r for r in group if r["write"]]
            empty = [r for r in writes if not r["padding1"]]
            print(cap, mode, "frames", sum(72000-r["resume"] for r in group if not r["index"]),
                  "waits", len(waits), "refills", len(writes), "empty", len(empty),
                  "played_all", sum(r["played_all"] for r in empty))
            for field in ("ns", "device_frames", "stream_frames", "dequeued"):
                print(field, stats((r[field] for r in waits), 1e6 if field == "ns" else 1))
            for r in empty:
                print(r["kind"], r["at"], r["ns"]/1e6, r["padding0"],
                      r["device_frames"], r["stream_frames"], r["played_all"])


if __name__ == "__main__":
    report(sys.argv[1:] or sorted(Path(__file__).parent.glob("wake-?.tsv")))
