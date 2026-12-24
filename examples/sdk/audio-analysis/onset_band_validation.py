# SPDX-License-Identifier: MIT
"""Evaluate the fixed outer-window octave vote outside the original band study."""
import argparse
from collections import Counter
import json
from pathlib import Path

from onset_balanced import manifest
from onset_ceiling_context import EXTRA
from onset_compare import END, RATE, SIZE
from onset_instruments import select
from onset_octave_bands import STEP, inspect, summarize
from onset_pitch_ceiling import BLOCKS

GROUPS = {
    "flute36": (("2203", "2204"), (3, 4)),
    "flute72": (("2203", "2204"), (6, 7)),
    "violin": (("2191", "2659"), tuple(range(8))),
}


def schedule(takes, groups):
    """Reserve entire 12 s blocks by PCM file identity before any scoring."""
    sources = {t["id"]: t for t in takes}
    used = {(t["wavSha256"], i) for t in takes
            for i in (*BLOCKS.get(t["instrument"], ()), *EXTRA.get(t["id"], ()))}
    plan = {}
    for name, (ids, blocks) in groups.items():
        plan[name] = []
        for key in ids:
            take = sources[key]
            for i in blocks:
                pair = (take["wavSha256"], i)
                if type(i) is not int or i < 0 or pair in used:
                    raise ValueError(f"Invalid or overlapping block {key}/{i}")
                used.add(pair)
                plan[name].append((take, i))
    return plan


def evaluate(rows):
    stats = summarize(rows)
    votes = Counter()
    recoverable = at_risk = changed = 0
    for row in rows:
        if "trace" not in row:
            continue
        trace = row["trace"]
        cols = trace["columns"]
        if len(cols) != 21:
            raise ValueError("Expected 21 spectral columns")
        support = min(sum(c["odd"] > c["even"] for c in side)
                      for side in (cols[:7], cols[-7:]))
        if trace["chooseLow"]["flanks"] != (support >= 4):
            raise ValueError("Outer-window rule changed")
        votes[str(support)] += 1
        changed += support >= 4
        results = row["results"]
        low = results["700"]["outcome"] == "within25"
        wide = results["1400"]["outcome"] == "within25"
        recoverable += low and not wide
        at_risk += wide and not low
    stats.update(recoverable=recoverable, atRisk=at_risk, changed=changed,
                 weakerSideVotes=dict(votes))
    return stats


def study(folder):
    takes = select([t for name in ("musicnet", "strings", "transients", "balanced")
                    for t in manifest(name+".json")])
    groups = {}
    for name, plan in schedule(takes, GROUPS).items():
        clips = [inspect(folder, take, block) for take, block in plan]
        rows = [r for clip in clips for r in clip["rows"]]
        groups[name] = dict(excerpts=clips, overall=evaluate(rows),
                            high=evaluate([r for r in rows if r["expectedHz"] > 700]),
                            lower=evaluate([r for r in rows if r["expectedHz"] <= 700]))
        for key in ("overall", "high"):
            stats = groups[name][key]
            print(name, key, {k:v for k,v in stats.items() if k != "modes"},
                  stats["modes"]["flanks"], flush=True)
    return dict(contract="onset-band-validation/1", sampleRateHz=RATE, channels=1,
                blockFrames=END, fftFrames=SIZE, hopFrames=STEP, window="periodic Hann",
                orders=list(range(1, 9)), flankWindows=7, minimumVotes=4, flankPowerRatio=1.0,
                scoreToleranceCents=25, confidence=None, groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study(args.folder)
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
