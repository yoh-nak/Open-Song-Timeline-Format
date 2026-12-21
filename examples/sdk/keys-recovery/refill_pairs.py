"""Compare restarting a silent WASAPI stream with refilling it while running."""
import csv
from pathlib import Path
import sys

from refill_cpu import stats

FIELDS = ("round capacity gap at delay_ms first last resume end frequency ticks "
          "recover_ns ready_ns mode origin first_ticks before_ns submit_ns progress_ns").split()
MODES = ("restart", "running")
ROOT = Path(__file__).parent


def load(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as source:
        reader = csv.reader(source, delimiter="\t")
        if next(reader, None) != FIELDS:
            raise ValueError("unexpected pair header")
        rows = []
        for i, row in enumerate(reader):
            if len(row) != len(FIELDS):
                raise ValueError("incomplete pair row")
            p = {k: v if k == "mode" else int(v) for k, v in zip(FIELDS, row)}
            turn, j = divmod(i, 16)
            gap = j % 4
            cap = (1440, 2880)[(turn+j//8) % 2]
            mode = MODES[(turn+j//4) % 2]
            if (p["round"], p["capacity"], p["mode"], p["gap"], p["delay_ms"]) != (
                    turn, cap, mode, gap, 35 if gap % 2 else 55):
                raise ValueError("unexpected pair order")
            delta = p["last"]-p["first"]
            if (p["first"] < 0 or not 0 < delta <= 8192
                    or (gap and p["first"] < rows[-1]["last"])
                    or p["at"] != (rows[-1]["end"] if gap else 22000)
                    or p["resume"] != p["at"]+delta
                    or p["end"] != p["resume"]+cap or p["end"] > 72000):
                raise ValueError("invalid device interval or song cursor")
            hz = p["frequency"]
            step = cap*(hz//48000)
            origin = (gap+1)*step if mode == "running" else 0
            if (hz <= 0 or hz % 48000 or (gap and hz != rows[-1]["frequency"])
                    or p["origin"] != origin or p["ticks"] != origin+step
                    or not origin < p["first_ticks"] <= p["ticks"]):
                raise ValueError("invalid stream origin or progress")
            if (min(p["before_ns"], p["progress_ns"]) < 0
                    or not 0 <= p["recover_ns"] <= p["submit_ns"] <= p["ready_ns"]
                    or (mode == "running" and p["submit_ns"] != p["ready_ns"])):
                raise ValueError("invalid refill timing")
            p["total_ns"] = p["before_ns"] + p["ready_ns"]
            p["observed_ns"] = p["total_ns"] + p["progress_ns"]
            rows.append(p)
    if len(rows) != 64:
        raise ValueError("incomplete paired trials")
    return rows


def report(rows):
    print("resumed stereo frames", sum(p["capacity"] for p in rows))
    for cap in (1440, 2880):
        for mode in MODES:
            group = [p for p in rows if p["capacity"] == cap and p["mode"] == mode]
            print(cap, mode, len(group), "gap frames", stats(p["last"]-p["first"] for p in group))
            for key in ("total_ns", "observed_ns"):
                values = [p[key] for p in group]
                print(key, "us median/p99/max", stats(values, 1000),
                      "over 10 ms", sum(v > 10_000_000 for v in values))


if __name__ == "__main__":
    paths = sys.argv[1:] or sorted(ROOT.glob("pairs[0-9].tsv"))
    if not paths:
        raise SystemExit("no paired captures")
    report([p for path in paths for p in load(path)])
