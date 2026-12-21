"""Interval and phrase dependent transitions for the Blue Morning example."""
import math
from pathlib import Path
import sys

from morning_pitch import compare_scores, glide, synthesize


def quarter(data, clip, boundary, delta, bpm):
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
    return max(1, round(half_ms*ppq*bpm/240000))


def timed():
    return glide(timing=quarter)


def generate(root):
    root.mkdir(parents=True)
    source = timed()
    (root/"fixed.ostf").write_bytes(glide())
    (root/"timed.ostf").write_bytes(source)
    for label in ("original","reverse"):
        synthesize(root/label,reverse=label=="reverse",source=source)


if __name__ == "__main__":
    root = Path(sys.argv[2])
    generate(root)
    compare_scores(Path(sys.argv[1]), root, ("fixed",glide()), ("timed",timed()), "timing.json")
