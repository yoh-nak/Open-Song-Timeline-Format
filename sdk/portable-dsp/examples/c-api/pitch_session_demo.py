# SPDX-License-Identifier: MIT
"""Write a repeatable Python session and audition material, without requiring a DAW."""

import argparse
import hashlib
import json
import math
from pathlib import Path
import random
import struct
import wave

from portable_dsp_analysis import analyze_pcm_window
from pitch_session import _session


def _save(path, obj):
    with path.open("x", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2)
        f.write("\n")


def _fixture(path):
    rate = 16000
    rng = random.Random(42)
    phase = 0.0
    values = []
    for i in range(32000):
        t = (i - 1600) / rate
        cents = 30 * math.sin(math.tau * 5 * t)
        hz = 220 * 2 ** (cents / 1200) if i < 17600 else 330
        phase += math.tau * hz / rate
        value = round(8500 * math.sin(phase) + 1600 * math.sin(2 * phase))
        if 17600 <= i < 20800:
            value = rng.randint(-1800, 1800)
        if 20800 <= i < 24000:
            value = 0
        values.append(value)
    with wave.open(str(path), "wb") as out:
        out.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        out.writeframes(struct.pack("<32000h", *values))
    return [[1600, 17600, "mono"], [17600, 20800, "unvoiced"], [20800, 24000, "mono"],
            [24000, 30400, "mono"]]


def _read(path):
    with wave.open(str(path)) as f:
        count = f.getnframes()
        return f.getframerate(), struct.unpack(f"<{count}h", f.readframes(count))


def _verify(source, output, result, synthetic):
    rate, x = _read(source)
    new_rate, y = _read(output)
    a, b = result["startFrame"], result["endFrameExclusive"]
    if (new_rate != rate or len(x) != len(y) or x[:a] != y[:a] or x[b:] != y[b:]):
        raise ValueError("time base or exterior mismatch")
    edges = []
    for start, stop, state in result["spans"]:
        if state != "voiced" and x[start:stop] != y[start:stop]:
            raise ValueError("dry interval changed")
        for j in (start, stop):
            if 0 < j < len(x):
                edges.append(abs((y[j]-y[j-1]) - (x[j]-x[j-1])))
    if any(edges):
        raise ValueError("seam changed")
    metrics = dict(frames=len(y), exteriorEqual=True, seamDeltaPCM16=edges)
    if synthetic:
        if x[17600:24000] != y[17600:24000]:
            raise ValueError("noise or gap changed")
        metrics.update(unvoicedEqual=True, silentGapEqual=True)
    return metrics


def _pitch(x, i, width, rate):
    row = analyze_pcm_window([s/32768 for s in x[i:i+width]], start_frame=i, sample_rate_hz=rate)
    if row["pitchHz"] is None:
        raise ValueError("measurement unavailable")
    return row["pitchHz"]


def _metrics(source, output, synthetic, shift):
    rate, x = _read(source)
    _, y = _read(output)
    width = 4 * math.ceil(rate / 80)
    # Four complete modulation cycles. Compare the same interior frame positions.
    starts = range(2800, 15600, 400) if synthetic else range(67254, 71670, 1104)
    before, after = [[1200 * math.log2(_pitch(data, i, width, rate) / 220) for i in starts]
                     for data in (x, y)]
    residuals = [abs(v - u - shift) for u, v in zip(before, after)]
    result = dict(meanAbsCents=sum(residuals)/len(residuals), maxAbsCents=max(residuals))
    if synthetic:
        for label, values in (("input", before), ("output", after)):
            # The 5 Hz component and best integer Fourier bin over 0.8 s.
            def amplitude(k):
                terms = [math.tau*k*i/len(values) for i in range(len(values))]
                return 2 * math.hypot(sum(v*math.sin(t) for v, t in zip(values, terms)),
                                      sum(v*math.cos(t) for v, t in zip(values, terms))) / len(values)
            result[label] = dict(depthCents=amplitude(4), rateHz=max(range(1, 9), key=amplitude)/0.8)
    return result


def create(directory, vocal=None):
    directory.mkdir()
    source = directory / "source.wav"
    synthetic = vocal is None
    if synthetic:
        regions = _fixture(source)
    else:
        pinned = json.loads(Path(__file__).with_name("pitch_listen.json").read_text("utf8"))
        take = next(r for r in pinned["results"] if r["file"] == "f1_long_straight_a.wav")
        raw = vocal.read_bytes()
        if hashlib.sha256(raw).hexdigest() != take["sourceSha256"]:
            raise ValueError("wrong VocalSet recording")
        source.write_bytes(raw)
        (directory / "CREDITS.txt").write_text(pinned["credits"], encoding="utf-8")
        regions = [[66150, 73878, "mono"]]
    analysis = directory / "analysis.json"
    info = _session(source, analysis, regions=regions)
    a, b = regions[0][0], regions[-1][1]
    metrics = {}
    for name, points in (("up", [[a, 200], [b, 200]]), ("down", [[a, -200], [b, -200]]),
                         ("ramp", [[a, -100], [(a+b)//2, 100], [b, 0]])):
        curve = directory / (name + ".curve.json")
        output = directory / (name + ".wav")
        _save(curve, dict(format="pitch-curve-v1", analysisSha256=info["analysisSha256"], points=points))
        result = _session(source, analysis, curve=curve, destination=output)
        if result["wavSha256"] != hashlib.sha256(output.read_bytes()).hexdigest():
            raise ValueError("output identity mismatch")
        _save(directory / (name + ".receipt.json"), result)
        metrics[name] = _verify(source, output, result, synthetic)
        if name != "ramp":
            metrics[name].update(_metrics(source, output, synthetic, points[0][1]))
    _save(directory / "measurements.json", metrics)
    return metrics


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--vocal", type=Path)
    args = parser.parse_args()
    print(json.dumps(create(args.directory, args.vocal)))
