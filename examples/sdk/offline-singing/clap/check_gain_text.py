"""Compare gain strings used in offline-gain-transition/1 plan hashes."""
import json
import math
from pathlib import Path
import random
import struct
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from receive_transition import gain_text


def check():
    rng = random.Random(209)
    values = [0.0, -0.0, 1e-6, 1e-7, 1e21, 1e-40, 0.1, 0.001, 1.0]
    for _ in range(8192):
        value, = struct.unpack("<f", rng.randbytes(4))
        if math.isfinite(value):
            values.append(value)
    script = """const v=JSON.parse(require("fs").readFileSync(0,"utf8"));
console.log(JSON.stringify(v.map(x=>String(Math.fround(x)))));"""
    actual = json.loads(subprocess.check_output(["node", "-e", script], input=json.dumps(values).encode()))
    assert len(actual) == len(values)
    for value, text in zip(values, actual):
        assert gain_text(value) == text, (value, gain_text(value), text)
    print("PASS float32 gain strings", len(values))


if __name__ == "__main__":
    check()
