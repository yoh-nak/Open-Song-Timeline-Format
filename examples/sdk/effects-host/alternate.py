# SPDX-License-Identifier: MIT
"""Capture three alternating pairs of silent WASAPI feedback runs."""
import csv
from pathlib import Path
import subprocess
import sys

from check import read_trace, validate_trace

MODES = ("continuous", "buffered") * 3


def captures(folder):
    for index, mode in enumerate(MODES, 1):
        yield mode, folder / f"{index:02d}-{mode}.csv"


def record(host, folder):
    folder.mkdir()
    for mode, path in captures(folder):
        print(path.name, file=sys.stderr, flush=True)
        result = subprocess.run([str(host.resolve()), "--"+mode], stdout=subprocess.PIPE,
                                check=True, timeout=90)
        path.write_bytes(result.stdout.replace(b"\r\n", b"\n"))


def compare(folder):
    results = []
    stream = None
    last_stamp = None
    for mode, path in captures(folder):
        rows = read_trace(path)
        metrics = validate_trace(path, rows, continuous=True, report=lambda *_: None)
        first = rows[0]
        spec = tuple(int(first[key]) for key in ("hz", "period_100ns", "clock_hz"))
        if stream is not None and stream != spec:
            raise ValueError(f"{path.name}: stream changed between runs")
        stream = spec
        hz, period, _ = spec
        capacity = int(first["capacity"])
        periods = 3 if mode == "continuous" else 6
        # Compare only if the device granted the requested duration within a frame.
        if abs(capacity*10_000_000 - periods*period*hz) > 10_000_000:
            raise ValueError(f"{path.name}: unexpected buffer capacity")
        if last_stamp is not None and int(first["qpc_100ns"]) <= last_stamp:
            raise ValueError(f"{path.name}: repeated or out-of-order capture")
        last_stamp = int(rows[-1]["qpc_100ns"])
        waits = [float(r["wait_us"]) for r in rows]
        long_wait_empty = sum(int(r["queued"]) == 0 and w*hz > capacity*1e6
                              for r, w in zip(rows, waits))
        results.append(dict(run=path.name, hz=hz, capacity_frames=capacity,
                            max_wait_us=f"{max(waits):.3f}", empty_after_long_wait=long_wait_empty,
                            **metrics))
    return results


def write_summary(results, out):
    writer = csv.DictWriter(out, fieldnames=results[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python alternate.py HOST_EXE|--check FOLDER")
    folder = Path(sys.argv[2])
    if sys.argv[1] != "--check":
        record(Path(sys.argv[1]), folder)
    write_summary(compare(folder), sys.stdout)
