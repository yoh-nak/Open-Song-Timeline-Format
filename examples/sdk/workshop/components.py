"""Audition one frequency component and repair a dropout in controlled signals."""
import argparse
import math
from pathlib import Path

from pcm import RATE, frequency, taper, write_wav


def basis(hz, frame):
    return math.tau * hz * frame / RATE


def measure(signal, hz):
    # Quadrature projections are orthogonal on this one-second integer-Hz fixture.
    scale = 2 / len(signal)
    sine = scale * sum(x * math.sin(basis(hz, i)) for i, x in enumerate(signal))
    cosine = scale * sum(x * math.cos(basis(hz, i)) for i, x in enumerate(signal))
    return sine, cosine


def component(hz, coefficients):
    a, b = coefficients
    return [a * math.sin(basis(hz, i)) + b * math.cos(basis(hz, i)) for i in range(RATE)]


def listen(destination, name, samples):
    write_wav(destination / (name + ".wav"),
              [x * taper(i, len(samples), 60) for i, x in enumerate(samples)])


def patch(signal):
    # Only this exercise's sustained tone and long digital silence are supported.
    holes = []
    start = None
    for i, sample in enumerate(signal):
        if sample == 0 and start is None:
            start = i
        elif sample != 0 and start is not None:
            if i - start >= RATE // 40:
                holes.append((start, i))
            start = None
    (first, end), = holes
    # Predict the period from undamaged context on both sides of the hole.
    context = [*range(first - 200, first), *range(end + 48, end + 248)]
    period = min(range(32, 49), key=lambda lag:
                 sum((signal[i] - signal[i - lag]) ** 2 for i in context))
    offset = period * math.ceil((end - first) / period)
    restored = signal.copy()
    for i in range(first, end):
        weight = (i - first + 0.5) / (end - first)
        restored[i] = round((1 - weight) * signal[i - offset] + weight * signal[i + offset])
    return restored, (first, end), period


def main(destination):
    destination.mkdir()
    mix = [round(6000 * math.sin(basis(262, i)) + 4800 * math.sin(basis(330, i) + 0.4)
                 + 4000 * math.sin(basis(392, i))) for i in range(RATE)]
    detected = {}
    for midi in range(60, 68):
        hz = round(frequency(midi))
        coefficients = measure(mix, hz)
        if math.hypot(*coefficients) > 1000:
            detected[hz] = coefficients
    print("Detected (Hz):", *detected)
    middle = component(330, detected[330])
    rest = [x - e for x, e in zip(mix, middle)]
    shifted = component(330 * 2 ** (1 / 12), detected[330])
    for name, data in [("mix", mix), ("middle", middle), ("remainder", rest),
                       ("retuned", [r + f for r, f in zip(rest, shifted)])]:
        listen(destination, name, data)

    clean = [round(4000 * math.cos(basis(300, i)) + 1500 * math.cos(basis(600, i)))
             for i in range(RATE)]
    damaged = clean.copy()
    damaged[5760:6240] = [0] * 480
    repaired, interval, period = patch(damaged)
    print("Repaired frames:", interval, "Period:", period, "Exact reference match:", repaired == clean)
    listen(destination, "damaged", damaged)
    listen(destination, "repaired", repaired)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new output directory")
    main(parser.parse_args().directory)
