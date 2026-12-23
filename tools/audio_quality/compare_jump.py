"""Measure the isolated re-entry transient and verify unchanged surrounding audio."""
import math
from pathlib import Path
import struct
import sys


def read(path):
    data = Path(path).read_bytes()
    if len(data) != 400 * 128 * 4:
        raise ValueError("Expected 400 pairs of 64 samples")
    return struct.iter_unpack("<128f", data)


def reference(rate, order, offset):
    # Each downward jump exposes exactly one more partial. Compute every
    # lower partial independently, including the quantized bend and decay.
    key = min(127, round(69 + 12*math.log2(.49*rate/(order*440))))
    f = 440 * 2**((key-69)/12)

    def frequency(r):
        b = math.log2(r*rate/(order*f))/4
        scale = 8192 if b < 0 else 8191
        return f * 2**(4*round(b*scale)/scale)

    up, down = frequency(.49), frequency(.45)
    warm = rate//200 + offset
    weights = (1, .48, .32, .16, .10, .07)
    for i in range(64):
        phase = math.tau*(warm*up+i*down)/rate
        tones = [.17*weights[k-1]*math.exp(-k*k*(warm+i)/(rate*1.65))*math.sin(k*phase)
                 for k in range(1, order+1)]
        yield sum(tones[:-1]), tones[-1]


def peak(values):
    # The measured overtone was silent before the event.
    v = [0.]*8 + values
    for _ in range(8):
        v = [(a+b)*.5 for a, b in zip(v, v[1:])]
    return max(map(abs, v))


def compare(before, after):
    pairs = zip(read(before), read(after))
    for rate in (32000, 44100, 48000, 96000, 192000):
        reductions = []
        for order in range(2, 7):
            for offset in range(16):
                a, b = next(pairs)
                if a[16:] != b[16:] or not all(map(math.isfinite, a+b)):
                    raise ValueError("Unexpected change after ramp or nonfinite sample")
                lower, tone = zip(*reference(rate, order, offset))
                for i, (base, harm) in enumerate(zip(lower, tone)):
                    x = min(1., i/16)
                    if (abs(a[i]-base-harm) > 5e-8 or
                            abs(b[i]-base-harm*x*x*(3-2*x)) > 5e-8):
                        raise ValueError((rate, order, offset, i, a[i], b[i], base, harm))
                old, new = (peak([v-l for v, l in zip(rows, lower)]) for rows in (a, b))
                reductions.append(20*math.log10(old/new))
        print(rate, len(reductions), f"{min(reductions):.2f} to {max(reductions):.2f} dB")
        if min(reductions) < 20:
            raise ValueError("Re-entry peak reduction below 20 dB")


if __name__ == "__main__":
    compare(*sys.argv[1:])
