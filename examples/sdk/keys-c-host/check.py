"""Check timing rows independently against the saved 20-event phrase."""
import csv
from pathlib import Path
from statistics import median
import sys

ROOT = Path(__file__).parent
FIELDS = "width capacity at events queued remaining hz wait dsp transfer cycles".split()
PHRASE = (0, 0, 63, 64, 126, 127, 511, 512, 12001, 12200, 18017, 22999,
          24000, 24000, 24119, 30000, 36217, 42000, 52000, 53000)


def load(path):
    groups = {}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter="\t")
        fields = next(reader, None)
        paired = fields == FIELDS + ["interval", "mmcss"]
        if not paired and fields != FIELDS:
            raise ValueError("bad header")
        for key in ((1440, 2880) if paired else (480, 960)):
            width = 480 if paired else key
            group = groups[key] = []
            available = 0
            for at in range(0, 864000, width):
                raw = next(reader, [])
                if len(raw) != len(fields):
                    raise ValueError("incomplete capture")
                p = dict(zip(fields, map(int, raw)))
                if p["at"] != at or p["width"] != width or min(p.values()) < 0:
                    raise ValueError("bad position or negative value")
                if not p["hz"] or (group and (p["hz"], p["capacity"]) !=
                                   (group[0]["hz"], group[0]["capacity"])):
                    raise ValueError("changed timing or capacity")
                local = at % 72000
                if p["events"] != sum(local <= t < local+width for t in PHRASE):
                    raise ValueError("wrong event count")
                cap = p["capacity"]
                if paired:
                    if p["mmcss"] not in (0, 1) or (at or key==2880) and p["mmcss"] != groups[1440][0]["mmcss"]:
                        raise ValueError("mixed scheduling modes")
                    if cap != key:
                        raise ValueError("unexpected capacity")
                    minimum = p["wait"] + p["dsp"] + p["transfer"]
                    if (not at and p["interval"]) or (at and p["interval"] < minimum):
                        raise ValueError("invalid submission interval")
                if not p["remaining"] <= p["queued"] <= min(available, cap-width):
                    raise ValueError("impossible queue")
                if at+width <= cap and (p["queued"] != at or p["remaining"] != at or p["wait"]):
                    raise ValueError("bad prefill")
                available = p["remaining"] + width
                group.append(p)
        if next(reader, None) is not None:
            raise ValueError("trailing data")
    return groups


def report(groups):
    for packets in groups.values():
        width = packets[0]["width"]
        rows = [p for p in packets if p["at"]+width > p["capacity"]]
        if not rows:
            raise ValueError("no live refills")
        hz = rows[0]["hz"]
        print(width, "capacity", rows[0]["capacity"], "live", len(rows), "empty at entry", sum(not p["queued"] for p in rows),
              "drained", sum(p["queued"] > 0 and not p["remaining"] for p in rows))
        metrics = ["dsp", "wait", "transfer", "cycles"]
        if "interval" in rows[0]:
            metrics.append("interval")
            print("entry empty positions", [p["at"] for p in rows if not p["queued"]])
            print("wait above block duration", sum(p["wait"]*48000 > hz*width for p in rows))
            print("submission gap above block duration",
                  sum(p["interval"]*48000 > hz*width for p in rows))
        for key in metrics:
            v = sorted(p[key] for p in rows)
            scale = 1 if key == "cycles" else 1e6/hz
            print(key, "median/p99/max", [round(x*scale, 3)
                  for x in (median(v), v[(99*len(v)-1)//100], v[-1])])
        print("above block duration", sum(p["dsp"]*48000 > hz*width for p in rows))


if __name__ == "__main__":
    report(load(sys.argv[1] if len(sys.argv) > 1 else ROOT / "sustained.tsv"))
