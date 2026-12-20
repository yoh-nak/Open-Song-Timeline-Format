"""Replay observed queue removals. A zero queue reveals no further demand."""
from itertools import groupby
from pathlib import Path
import sys

import early
import frame_pairs
import observe

ROOT = Path(__file__).parent


def schedules(run):
    """Return both packet partitions, checking every recorded wait-policy write."""
    capacity, resume = run[0]["capacity"], run[0]["resume"]
    queue = [capacity, capacity]
    sent = [resume+capacity]*2
    packets = [[capacity], [capacity]]
    empty = [0, 0]
    for i, r in enumerate(run):
        if (r["at"] != sent[0] or not 0 <= r["padding1"] <= r["padding0"] <= queue[0]
                or r["capacity"] != capacity or r["resume"] != resume):
            raise ValueError("inconsistent queue between observations")
        # Account for removals both between snapshots and while waiting.
        between = queue[0]-r["padding0"]
        during = r["padding0"]-r["padding1"]
        pending = i+1 < len(run) and run[i+1]["kind"] == "sleep"
        for policy in (0, 1):
            queue[policy] -= between
            if i == 0 and policy == 1 and queue[policy] < capacity:
                empty[policy] += queue[policy] == 0
                n = capacity-queue[policy]
                packets[policy].append(n)
                queue[policy] += n
                sent[policy] += n
            queue[policy] -= during
            if not 0 <= queue[policy] <= capacity:
                raise ValueError("unavailable frames")
            n = 0 if pending else min(capacity-queue[policy], 72000-sent[policy])
            if policy == 0 and n != r["write"]:
                raise ValueError("recorded submission differs")
            if n:
                empty[policy] += queue[policy] == 0
                packets[policy].append(n)
                queue[policy] += n
                sent[policy] += n
    if sent != [72000, 72000] or queue != [0, 0]:
        raise ValueError("incomplete end of song")
    return packets, empty


def first_wait(r, extra=0):
    """Compare the first wait only. Extra demand is hypothetical, in frames."""
    cap, initial = r["capacity"], r["padding"]
    if (r["policy"] != "wait" or extra < 0 or
            not 0 <= r["after_wait"] <= r["before_wait"] <= initial <= cap):
        raise ValueError("need a wait-only observation")
    demand = initial-r["after_wait"]+extra
    # Unserved model demand and remaining padding are distinct at exact exhaustion.
    return tuple((max(0, q-demand), max(0, demand-q)) for q in (initial, cap))


def histories():
    for tag in ("a", "b", "c", "d", "regression"):
        rows = observe.load(ROOT / f"wake-{tag}.tsv")
        for _, group in groupby(rows, lambda r: (r["wait_ms"], r["mode"])):
            yield list(group)


def decisions():
    for name in ("early", "early-check", "paired-b", "paired-c"):
        parser = early if name.startswith("early") else frame_pairs
        for row in parser.load(ROOT / (name+".tsv")):
            if row["policy"] == "wait":
                yield row


def replay(output):
    lines = ["KeysQueue 1 48000 72000 30"]
    runs = list(histories())
    for run in runs:
        packets, _ = schedules(run)
        first = run[0]
        lines.append(f'{first["resume"]} {first["capacity"]}')
        for parts in packets:
            lines.append(" ".join(map(str, [len(parts), *parts])))
    if len(runs) != 30:
        raise ValueError("incomplete archive")
    Path(output).write_text("\n".join(lines)+"\n", encoding="ascii")
    checks = list(decisions())
    for cap in (1440, 2880):
        selected = [run for run in runs if run[0]["capacity"] == cap]
        full = [schedules(run) for run in selected]
        print(cap, "runs", len(full), "early writes", sum(r[0]["padding0"] < cap for r in selected),
              "changed partitions", sum(p[0] != p[1] for p, _ in full),
              "empty before writes", [sum(e[i] for _, e in full) for i in range(2)])
        rows = [r for r in checks if r["capacity"] == cap]
        print("first waits", len(rows), "already empty", sum(not r["padding"] for r in rows),
              "initially partial", sum(0 < r["padding"] < cap for r in rows))
        for extra in (0, 480, 960):
            results = [first_wait(r, extra) for r in rows]
            print("extra", extra, "zero after wait", [sum(p[i][0] == 0 for p in results)
                  for i in range(2)], "unserved frames", [sum(p[i][1] for p in results)
                  for i in range(2)])


if __name__ == "__main__":
    replay(sys.argv[1] if len(sys.argv) > 1 else "queue.txt")
