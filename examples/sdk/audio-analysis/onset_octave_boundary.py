# SPDX-License-Identifier: MIT
"""Paired peak-search limits on steady 294 Hz controls."""
import argparse
from collections import Counter
import json
import math
from pathlib import Path

from onset_noise_covariance import FIRST
from onset_noise_grid import score, signal
from onset_noise_joint import analyze
from onset_noise_multi import BIN
from onset_noise_phase import add_pair
from onset_noise_shapes import SHAPES, background
from onset_octave_context import contrast, neighbor, support
from onset_octave_probe import probe, symmetric
from onset_tone_controls import LONG, RATE

LIMITS = {"default": FIRST, "extended": math.ceil(4500/BIN)}


def windows(seed, shape, carrier, gap, phase):
    params = dict(expectedHz=147, gapBins=gap, ratio=0.25, phaseDeg=phase, shape=shape)
    center = signal(147, 0, background(seed, -20, shape))
    if carrier is not None:
        center, _ = add_pair(center, carrier/32, gap, 0.25, phase)
    return [neighbor(params, seed, -1, 1, 0, carrier=carrier), center,
            neighbor(params, seed, 1, 1, 0, carrier=carrier)]


def measure(blocks, start):
    left, center, right = [analyze(x, search_bin=start) for x in blocks]
    pair = probe(blocks[1])
    choice = None
    if pair:
        vote = support(pair, left["estimate"], right["estimate"])
        choice = symmetric(vote, contrast(blocks[1], pair))
    return dict(native=score(294, center["estimate"]), removedHz=center["removedHz"],
                left=left["estimate"], right=right["estimate"],
                steady=score(294, pair[choice] if choice else None))


def study():
    groups = []
    for carrier in (4704, None, 4950, 5000, 5020, 5050, 5292):
        rows = []
        for seed in (37, 59, 113):
            for shape in SHAPES:
                for gap in ((1, 2) if carrier else (1,)):
                    for phase in ((0, 90, 180, 270) if carrier else (0,)):
                        blocks = windows(seed, shape, carrier, gap, phase)
                        results = {k: measure(blocks, start) for k, start in LIMITS.items()}
                        rows.append(dict(seed=seed, shape=shape, gapBins=gap if carrier else None,
                                         phaseDeg=phase if carrier else None, **results))
        counts = {k: {metric: dict(Counter(r[k][metric]["outcome"] for r in rows))
                      for metric in ("native", "steady")} for k in LIMITS}
        print(carrier, counts, flush=True)
        groups.append(dict(carrierHz=carrier, counts=counts, rows=rows))
    return dict(contract="onset-octave-boundary/1", expectedHz=294, sampleRateHz=RATE,
                channels=1, frames=[[0,LONG],[LONG,2*LONG],[2*LONG,3*LONG]],
                noiseDb=-20, ratio=0.25, searchBins=LIMITS, fitStartBin=FIRST,
                confidence=None, groups=groups)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    report = study()
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
