"""Check Keys motion probes against hard cutoff and cubic taper builds."""
from pathlib import Path
import math
import struct
import sys


def frames(path):
    data = Path(path).read_bytes()
    if len(data) != 24 * 8192 * 12:
        raise ValueError("Expected 24 captures of 8192 float32 triples")
    for start in range(0, len(data), 8192 * 12):
        rows = list(struct.iter_unpack("<fff", data[start:start + 8192 * 12]))
        if not all(math.isfinite(v) for row in rows for v in row):
            raise ValueError("Nonfinite sample")
        yield rows


def metrics(rows):
    residual = [full - base for full, base, _ in rows]
    for _ in range(8):
        residual = [(a + b) * .5 for a, b in zip(residual, residual[1:])]
    residual = residual[512:-512]
    return max(map(abs, residual)), math.sqrt(math.fsum(x*x for x in residual) / len(residual))


def reduction(ref, result):
    return tuple(20 * math.log10(a / b) for a, b in zip(ref, result))


def compare(original, cubic, candidate):
    cases = ("16+", "16-", "64+", "64-", "128+", "128-", "6Hz", "10Hz")
    print("rate case hard_peak_dB hard_rms_dB cubic_peak_dB cubic_rms_dB")
    for i, (a, b, c) in enumerate(zip(frames(original), frames(cubic), frames(candidate))):
        if any(x[1:] != y[1:] or y[1:] != z[1:] for x, y, z in zip(a, b, c)):
            raise ValueError("Fundamental or A4 changed")
        if max(abs(x-y) for x, y, _ in c) < .01:
            raise ValueError("Missing upper partial")
        current = metrics(c)
        hard = reduction(metrics(a), current)
        prior = reduction(metrics(b), current)
        print((32000, 44100, 48000)[i//8], cases[i%8],
              *(f"{x:.3f}" for x in (*hard, *prior)))
        if min(hard) < 9 or min(prior) < -.1 or (i%8 < 6 and prior[0] <= 0):
            raise ValueError("Unexpected motion residual")


if __name__ == "__main__":
    compare(*sys.argv[1:])
