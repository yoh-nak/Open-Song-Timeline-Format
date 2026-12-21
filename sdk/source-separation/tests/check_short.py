"""Generated short-note controls for partial-consensus and the installed ABI."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import math
import os
from pathlib import Path

from check_pitch import process
from result import refine_guide


def synth(rate, n, hz, neighbor=None, phase=0, decay=0):
    for i in range(n):
        t = math.tau * i / rate
        value = sum(math.sin(k*hz*t) for k in (2, 3, 4, 5))
        if neighbor:
            value += 2 * sum(math.sin(k*neighbor*t+phase) for k in (2, 3, 4, 5))
        yield round(2400 * value * 10**(-decay*i/rate/20))


def competing():
    rows = []
    for ms in (80, 100, 120, 150, 159, 160, 175, 200):
        n = ms * 48
        guide = [dict(start_frame=0, frames=n, frequency_hz=220)]
        shifts = []
        for other in (216.8, 223.2):
            for phase in (0, math.pi/2, math.pi, 3*math.pi/2):
                pcm = list(synth(48000, n, 220, other, phase))
                note = refine_guide(pcm, 1, 48000, guide, harmonics=True)[0]
                shifts.append(round(1200*math.log2(note["frequency_hz"]/220), 3))
        rows.append(dict(duration_ms=ms, changes_cents=shifts))
    return rows


def solo():
    rows = []
    for ms in (80, 100, 120, 150, 159, 160, 175, 200):
        n = ms * 48
        pcm = list(synth(48000, n, 220, decay=12))
        corrected = []
        for cents in (-25, 25):
            guide = [dict(start_frame=0, frames=n, frequency_hz=220 * 2**(cents/1200))]
            hz = refine_guide(pcm, 1, 48000, guide, harmonics=True)[0]["frequency_hz"]
            if abs(hz - 220) > 0.1:
                raise ValueError((ms, cents, hz))
            corrected.append(hz)
        rows.append(dict(duration_ms=ms, applied_hz=corrected))
    return rows


def sequence(lib, rate):
    # Adjacent spans alternate between a clean detuned request and a correct
    # request with competition. Render each note separately as a boundary oracle.
    origin = 2**33 + 17
    pcm, guide, expected = [], [], [[], []]
    pitches = []
    for i, ms in enumerate((80, 100, 120, 150, 80, 120)):
        n = round(rate * ms / 1000)
        start = len(pcm) // 2
        hz = (220, 220, 330, 220, 440, 330)[i]
        other = 223.2 if i in (1, 3) else None
        cents = (25, 0, -25, 0, -25, 25)[i]
        samples = list(synth(rate, n, hz, other, math.pi if i == 1 else math.pi/2,
                             0 if other else 12))
        stereo = [v for x in samples for v in (x, -x)]
        requested = hz * 2**(cents/1200)
        item = dict(start_frame=0, frames=n, frequency_hz=requested)
        single = refine_guide(stereo, 2, rate, [item], harmonics=True)
        actual = single[0]["frequency_hz"]
        if abs(actual - hz) > 0.1:
            raise ValueError((rate, i, actual))
        pitches.append(actual)
        _, parts = process(lib, stereo, 2, rate, origin + start, single)
        for dest, name in zip(expected, ("pitched-target", "residual")):
            dest.extend(parts[name])
        guide.append(dict(item, start_frame=start))
        pcm.extend(stereo)
    applied = refine_guide(pcm, 2, rate, guide, harmonics=True)
    if applied != [dict(item, frequency_hz=hz) for item, hz in zip(guide, pitches)]:
        raise ValueError("Context crossed a note boundary")
    meta, tracks = process(lib, pcm, 2, rate, origin, applied)
    target, residual = tracks["pitched-target"], tracks["residual"]
    if (meta["input_start"] != origin or meta["accepted_frames"] != len(pcm)//2 or
            list(target) != expected[0] or list(residual) != expected[1]):
        raise ValueError("Joint and separate renders differ")
    peak = max(abs(x/32768-a-b) for x, a, b in zip(pcm, target, residual))
    if peak > 1e-6:
        raise ValueError(peak)
    return dict(rate=rate, frames=len(pcm)//2, peak_error=peak, applied_hz=pitches)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    lib = ctypes.CDLL(str(args.library.resolve()))
    report = dict(competing=competing(), solo=solo(), sequences=[sequence(lib, rate) for rate in (44100, 48000)])
    if any(any(row["changes_cents"]) for row in report["competing"]):
        raise ValueError("Competing tones shifted the requested pitch")
    print(json.dumps(report, indent=2, allow_nan=False))
