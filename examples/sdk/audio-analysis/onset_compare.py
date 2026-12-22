# SPDX-License-Identifier: MIT
"""Compare onset detectors on pinned MusicNet solo passages without exporting audio."""
import argparse
from array import array
import cmath
import csv
import json
import math
from pathlib import Path
from statistics import median
import struct
import sys

from analysis import CONFIG, _RmsOnsets, bounded, sha

RATE = 44100
HOP = 441
SIZE = 1024
END = 12 * RATE
# Common interval with 100 ms of context on both sides.
FIRST, LAST = 10*HOP, END-10*HOP
WINDOW = [0.5 - 0.5*math.cos(2*math.pi*i/SIZE) for i in range(SIZE)]
REVERSE = [int(f"{i:010b}"[::-1], 2) for i in range(SIZE)]
ROOTS = [cmath.exp(-2j*math.pi*i/SIZE) for i in range(SIZE//2)]


def complex_spectrum(samples, start):
    """Bit-reversed input followed by radix-2 FFT, excluding DC and Nyquist."""
    return windowed_fft(samples, start, WINDOW, REVERSE, ROOTS)


def windowed_fft(samples, start, window, reverse, roots):
    size = len(window)
    bins = [samples[start+i]*window[i] for i in reverse]
    half = 1
    while half < size:
        stride = size//(2*half)
        for base in range(0, size, 2*half):
            for k in range(half):
                i = base+k
                a, b = bins[i], bins[i+half]*roots[k*stride]
                bins[i], bins[i+half] = a+b, a-b
        half *= 2
    return bins[1:size//2]


def spectrum(samples, start):
    return [math.log1p(abs(z)) for z in complex_spectrum(samples, start)]


def flux_peaks(samples):
    previous = spectrum(samples, 0)
    scores = []
    for pos in range(HOP, len(samples)-SIZE+1, HOP):
        current = spectrum(samples, pos)
        scores.append(sum(max(0.0, x-y) for x, y in zip(current, previous)))
        previous = current
    hits = []
    for i in range(8, len(scores)-8):
        threshold = 1.5*median(scores[i-8:i+9])+1
        value = scores[i]
        if value > threshold and value > max(scores[i-2:i]) and value >= max(scores[i+1:i+3]):
            frame = (i+1)*HOP+SIZE//2
            if not hits or frame-hits[-1] >= 6*HOP:
                hits.append(frame)
    return hits, scores


def flux_onsets(samples):
    return flux_peaks(samples)[0]


def match(reference, detected, tolerance):
    """Maximize pair count, then minimize total absolute error in source frames."""
    ref = sorted(set(reference))
    det = sorted(detected)
    # A state holds (-matches, error, ordered pairs). Keep one previous row.
    row = [(0, 0, ())]*(len(det)+1)
    for r in ref:
        prev, row = row, [(0, 0, ())]
        for j, d in enumerate(det):
            best = min(prev[j+1], row[-1])
            if abs(d-r) <= tolerance:
                n, cost, pairs = prev[j]
                best = min(best, (n-1, cost+abs(d-r), pairs+((r, d),)))
            row.append(best)
    pairs = row[-1][2]
    tp = len(pairs)
    total = len(ref)+len(det)
    return dict(toleranceFrames=tolerance, tp=tp, fp=len(det)-tp, fn=len(ref)-tp,
                precision=tp/len(det) if det else None, recall=tp/len(ref) if ref else None,
                f1=2*tp/total if total else None,
                medianAbsFrames=median(abs(d-r) for r,d in pairs) if tp else None,
                pairs=pairs)


def read_take(folder, take, *, start=0):
    """Return 12 seconds of PCM and absolute labels in the inner scoring interval."""
    if type(start) is not int or start < 0:
        raise ValueError("Expected a nonnegative source frame")
    def checked(ext):
        data = bounded(folder/(take["id"]+"."+ext), 32 << 20)
        if sha(data) != take[ext+"Sha256"]:
            raise ValueError("Unexpected MusicNet bytes for "+take["id"]+"."+ext)
        return data

    wav = checked("wav")
    # Only the pinned little-endian mono float WAVs with an 18-byte fmt and fact.
    frames = (len(wav)-58)//4
    header = struct.pack("<4sI8sIHHIIHHH4sII4sI", b"RIFF", len(wav)-8, b"WAVEfmt ",
                         18, 3, 1, RATE, RATE*4, 4, 32, 0, b"fact", 4, frames, b"data", frames*4)
    if wav[:58] != header or frames < start+END or len(wav) != 58+4*frames:
        raise ValueError("Unexpected MusicNet WAV layout")
    samples = array("f", wav[58+4*start:58+4*(start+END)])
    if sys.byteorder == "big":
        samples.byteswap()
    if not all(map(math.isfinite, samples)):
        raise ValueError("Non-finite PCM")
    labels = set()
    for note in csv.DictReader(checked("csv").decode("utf-8").splitlines()):
        frame = int(note["start_time"])
        if int(note["instrument"]) != take["program"] or not 0 <= frame < frames:
            raise ValueError("Expected one solo instrument and source-frame annotations")
        if start+FIRST <= frame < start+LAST:
            labels.add(frame)
    if not labels:
        raise ValueError("No annotations in evaluation interval")
    return samples, sorted(labels)


def evaluate(folder, take):
    samples, labels = read_take(folder, take)
    baseline = _RmsOnsets(0, RATE)
    baseline.feed(samples)
    methods = {}
    for name, hits in [(CONFIG["onset"]["method"], [x["value"] for x in baseline.hits]),
                       ("log-flux/1", flux_onsets(samples))]:
        detected = [x for x in hits if FIRST <= x < LAST]
        methods[name] = dict(detected=detected, scores=[
            match(labels, detected, ms*RATE//1000) for ms in (20, 50)])
    return dict(take=take, reference=labels, methods=methods)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    manifest = json.loads(Path(__file__).with_name("musicnet.json").read_text(encoding="utf8"))
    report = dict(contract="onset-comparison/1", sampleRateHz=RATE, processed=[0, END],
                  scored=[FIRST, LAST], baseline=CONFIG["onset"],
                  recordings=[evaluate(args.folder, take) for take in manifest["takes"]])
    with args.output.open("x", encoding="utf8") as out:
        json.dump(report, out, allow_nan=False, indent=2)
        out.write("\n")
