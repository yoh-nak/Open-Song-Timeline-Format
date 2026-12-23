"""Compare Keys sweep recordings made by keys_sweep.cpp (little-endian float32)."""
import math
from pathlib import Path
import struct
import sys


def read(path):
    raw = Path(path).read_bytes()
    if len(raw) != 6 * 2048 * 12:
        raise ValueError("Expected six 2048-frame sweeps")
    frames = list(struct.iter_unpack("<fff", raw))
    if not all(math.isfinite(x) for row in frames for x in row):
        raise ValueError("Nonfinite output")
    return frames


def leakage(rows):
    # Remove the fundamental, then reject the upper partial with an 8th-order
    # binomial low-pass. Discard both endpoints, including the attack.
    v = [full - base for full, base, _ in rows]
    for _ in range(8):
        v = [(a+b)*.5 for a, b in zip(v, v[1:])]
    return max(map(abs, v[256:-256]))


def compare(before, after):
    old, new = read(before), read(after)
    if any(a[1:] != b[1:] for a, b in zip(old, new)):
        raise ValueError("Fundamental or A4 control changed")
    for i, rate in enumerate((32000, 44100, 48000)):
        for d, name in enumerate(("up", "down")):
            start = (2*i+d)*2048
            a, b = (rows[start:start+2048] for rows in (old, new))
            if d:
                a, b = a[::-1], b[::-1]
            if a[:440] != b[:440] or a[-440:] != b[-440:]:
                raise ValueError("Unexpected change outside transition")
            if max(abs(x-y) for x, y, _ in b[:440]) < .01:
                raise ValueError("Missing in-band harmonic")
            if any(x != y for x, y, _ in b[-440:]):
                raise ValueError("Above-cutoff harmonic")
            x, y = leakage(a), leakage(b)
            if not 0 <= y < x * .1:
                raise ValueError("Less than 20 dB reduction")
            print(rate, name, f"{x:.8g} {y:.8g} {20*math.log10(x/y):.2f} dB")


if __name__ == "__main__":
    compare(*sys.argv[1:])
