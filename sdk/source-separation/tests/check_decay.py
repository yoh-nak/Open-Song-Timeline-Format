"""Generated decay, beat and stereo probes for the optional pitch guide."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import math
import os
from pathlib import Path

from check_pitch import probe
from result import refine_guide


RATE = 48000


def apply(pcm, hz, channels=1):
    guide = [dict(start_frame=0, frames=len(pcm) // channels, frequency_hz=hz)]
    return refine_guide(pcm, channels, RATE, guide)[0]["frequency_hz"]


def check(lib):
    times = [i / RATE for i in range(RATE)]
    tone = [math.sin(math.tau * 220 * t) for t in times]
    requested = 220 * 2**(25/1200)
    levels = [6, 9, 12, 18]
    durations = [0.25, 0.5, 1]
    applied = []
    for duration in durations:
        row = []
        for db in levels:
            pcm = [round(12000 * 10**(-db*t/20) * x)
                   for t, x in zip(times, tone[:int(RATE * duration)])]
            hz = apply(pcm, requested)
            if abs(hz - 220) > 0.01:
                raise ValueError((duration, db, hz))
            row.append(round(hz, 4))
        applied.append(row)

    # Equal decay on both channels must tolerate polarity inversion.
    decay = [round(12000 * 10**(-18*t/20) * x) for t, x in zip(times, tone)]
    stereo = [v for x in decay for v in (x, -x)]
    if abs(apply(stereo, 220 * 2**(-25/1200), 2) - 220) > 0.01:
        raise ValueError("Stereo decay rejected")

    # Check that a falling level does not hide beats from the phase guard.
    tested = 0
    for other in (218, 222):
        for ratio in (0.5, 1, 2):
            for k in range(8):
                pcm = [round(9000 * 10**(-12*t/20) *
                             (x + ratio * math.cos(math.tau * (other*t + k/8))))
                       for t, x in zip(times, tone)]
                if apply(pcm, 220) != 220:
                    raise ValueError((other, ratio, k))
                tested += 1

    # Measure both stems through the installed C ABI on the same PCM mixture.
    signal = [12000/32768 * 10**(-9*t/20) * x for t, x in zip(times, tone)]
    mix = [round(32768 * (x + 0.2 * math.cos(math.tau * 277 * i / RATE)))
           for i, x in enumerate(signal)]
    effective = apply(mix, requested)
    before = probe(lib, signal, RATE, requested, 277)
    after = probe(lib, signal, RATE, effective, 277)
    if (abs(effective - 220) > 0.1 or after["target_error_db"] > -20 or
            after["backing_into_target_db"] > -30 or
            after["target_into_residual_db"] > -20):
        raise ValueError(after)
    return dict(duration_seconds=durations, decay_db_per_second=levels,
                applied_hz=applied, decaying_neighbor_cases=tested,
                mixture_9_db_per_second=dict(requested=before, refined=after))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    print(json.dumps(check(ctypes.CDLL(str(args.library.resolve()))), indent=2, allow_nan=False))
