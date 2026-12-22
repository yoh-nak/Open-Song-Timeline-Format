"""Interval and phrase dependent transitions for the Blue Morning example."""
import argparse
from functools import partial
import math
from pathlib import Path
import sys

from morning_pitch import compare_scores, glide, synthesize


def quarter(data, clip, boundary, delta, bpm, *, minimum=False):
    """Convert a quarter of each half-transition to whole score ticks."""
    tempos = data["timeline"]["tempoChanges"]
    ppq = data["ppq"]

    def seconds(pos):
        tick = pos+clip["start"]
        return sum((min(tick, tempos[i+1]["at"] if i+1 < len(tempos) else tick)-t["at"])
                   *60/(ppq*t["bpm"]) for i,t in enumerate(tempos) if tick > t["at"])

    # Follow the same 120 ms rest threshold and center accent as morning_arc.
    start, end = 0, clip["duration"]
    for left,right in zip(clip["notes"],clip["notes"][1:]):
        stop = left["start"]+left["duration"]
        if seconds(right["start"])-seconds(stop) >= .120:
            if right["start"] <= boundary:
                start = right["start"]
            elif stop >= boundary:
                end = stop
                break
    position = (seconds(boundary)-seconds(start))/(seconds(end)-seconds(start))
    accent = math.sin(math.pi*position)**2
    half_ms = 32 + 8*abs(delta)/100 - 6*accent
    if minimum:
        # Round upward so tick quantization cannot shorten the 44 ms floor.
        return max(math.ceil(44*ppq*bpm/240000), round(half_ms*ppq*bpm/240000))
    return max(1, round(half_ms*ppq*bpm/240000))


def timed(*, minimum=False):
    return glide(timing=partial(quarter, minimum=minimum))


def generate(root, *, minimum=False):
    root.mkdir(parents=True)
    before = ("timed",timed()) if minimum else ("fixed",glide())
    after = ("minimum" if minimum else "timed",timed(minimum=minimum))
    for name,source in (before,after):
        (root/(name+".ostf")).write_bytes(source)
    for label in ("original","reverse"):
        synthesize(root/label,reverse=label=="reverse",source=after[1])
    return before,after


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous",type=Path)
    parser.add_argument("output",type=Path)
    parser.add_argument("--minimum",action="store_true",help="compare against the timed take with a 44 ms floor per side")
    args = parser.parse_args()
    before,after = generate(args.output,minimum=args.minimum)
    compare_scores(args.previous,args.output,before,after,"timing.json")
