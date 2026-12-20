"""Measure pitch-guided extraction. No instrument classification is implied."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes as c
import json
import math
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from result import process
from compare_hpss import voice_sources
from measure_hpss import ratio_db

# Measured on the exact excerpts in voice-sources.json before mixing.
# This is a supplied guide, not a pitch estimate made from the mixture.
GUIDES = {"f1_long_straight_a.wav": 262.392, "f2_long_straight_a.wav": 524.932,
          "m1_long_straight_a.wav": 127.739, "m2_long_straight_a.wav": 124.576}


def probe(lib, signal, rate, hz, backing_hz):
    n = len(signal)
    guide = [{"start_frame": 0, "frames": n, "frequency_hz": hz}]
    other = [0.2 * math.cos(math.tau * backing_hz * i / rate) for i in range(n)]

    def split(pcm):
        words = [round(s * 32768) for s in pcm]
        meta, tracks = process(lib, words, 1, rate, 17, guide)
        if (meta["guide"] != guide or meta["capability"] != "pitch-guided" or
                meta["input_start"] != 17 or meta["method"] != "pitch-comb" or
                meta["method_version"] != "1" or meta["accepted_frames"] != n):
            raise ValueError(meta)
        return tracks["pitched-target"], tracks["residual"], words

    target, rest, words = split(a+b for a,b in zip(signal, other))
    peak = max(abs(x/32768-a-b) for x,a,b in zip(words, target, rest))
    if peak > 1e-6:
        raise ValueError("Reconstruction error")
    return {
        "guide_hz": hz, "backing_hz": backing_hz, "frames": n, "sample_rate_hz": rate,
        "peak_error": peak,
        "target_error_db": ratio_db((a-b for a,b in zip(target, signal)), signal),
        "residual_error_db": ratio_db((a-b for a,b in zip(rest, other)), other),
        "target_into_residual_db": ratio_db(split(signal)[1], signal),
        "backing_into_target_db": ratio_db(split(other)[0], other),
    }


def check(lib, voices):
    rate = 48000
    tone = [0.3 * math.sin(math.tau * 220 * i / rate) for i in range(rate)]
    results = {name: probe(lib, tone, rate, 220, hz) for name, hz in
               [("separate", 277), ("unison", 220), ("octave", 440)]}
    if results["separate"]["target_error_db"] > -15:
        raise ValueError("Distinct tone fixture regressed")
    for name in ("unison", "octave"):
        if results[name]["backing_into_target_db"] < -1:
            raise ValueError("Expected the coincident partial to pass through")
    for bad in ([], [{"start_frame": 0, "frames": 100, "frequency_hz": 220}],
                [{"start_frame": -1, "frames": rate, "frequency_hz": 220}]):
        try:
            process(lib, [0] * rate, 1, rate, 0, bad)
        except (ValueError, RuntimeError):
            continue
        raise ValueError("Invalid guide accepted")
    if voices:
        for name, rate, samples in voice_sources(voices):
            results[name] = probe(lib, samples, rate, GUIDES[name], 277)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    parser.add_argument("--voices", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    print(json.dumps(check(c.CDLL(str(args.library.resolve())), args.voices), indent=2, allow_nan=False))
