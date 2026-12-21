"""Independent rectangular-window DFT on exported monitor WAVs."""
import cmath
import json
import math
from pathlib import Path
import sys

from connected_si import read


def relative(part):
    n = len(part)
    energy = sum(v*v for v in part)
    power = 0.0
    for k in range(math.ceil(n*5000/48000), math.floor(n*9000/48000)+1):
        power += abs(sum(v*cmath.exp(-2j*math.pi*k*i/n) for i,v in enumerate(part)))**2
    return 10*math.log10(2*power/(n*energy))


def measure(root):
    values = []
    reports = sorted(root.glob("*/*/*/*/band.json"))
    assert len(reports) == 24
    for path in reports:
        report = json.loads(path.read_bytes())
        for row in report["rows"]:
            if row["requiredDb"] <= 0:
                continue
            start = row["startFrame"]-report["startFrame"]
            end = row["endFrame"]-report["startFrame"]
            assert end-start == 300
            ref, old, new = [relative(read(path.with_name(name+".wav"))[start:end])
                             for name in ("joined", "inside", "band")]
            values.append((abs(old-ref), abs(new-ref)))
    print("smaller, larger", sum(y<x for x,y in values), sum(y>x for x,y in values))
    for col in zip(*values):
        print(sum(col)/len(col), max(col))


if __name__ == "__main__":
    measure(Path(sys.argv[1]))
