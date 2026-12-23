"""Compare float32 captures produced by the four Keys probes."""
from pathlib import Path

# Case count, frames per case, recorded signals per frame.
shapes = {
    "jump": (400, 128, 1),
    "motion": (24, 8192, 3),
    "sweep": (6, 2048, 3),
    "crossing": (120, 6*127 + 2*7, 1),
}

for mode in ("normal", "fast"):
    for name, (cases, frames, channels) in shapes.items():
        before, after = (Path(f"keys_{name}-{v}-{mode}.bin").read_bytes()
                         for v in ("before", "after"))
        expected = cases*frames*channels*4
        if len(before) != expected or len(after) != expected:
            raise ValueError((mode, name, "expected bytes", expected, len(before), len(after)))
        if before != after:
            offset = next(i for i, (a, b) in enumerate(zip(before, after)) if a != b)
            raise ValueError((mode, name, "first differing sample", offset//4))
        print(mode, name, cases, "cases matched")
