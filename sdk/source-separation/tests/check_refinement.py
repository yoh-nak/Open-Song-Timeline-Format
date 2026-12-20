"""Reproduce guide sensitivity and transient checks on generated PCM only."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import math
import os
from pathlib import Path

from check_pitch import GUIDES, probe, voice_sources
from result import process, refine_guide


def check(lib, voices):
    rate = 48000
    tone = [0.3 * math.sin(math.tau * 220 * i / rate) for i in range(rate)]
    words = [round(32768 * (x + 0.2 * math.cos(math.tau * 277 * i / rate)))
             for i, x in enumerate(tone)]
    guide = [dict(start_frame=0, frames=rate, frequency_hz=220)]
    results = []
    for cents in (0, -25, 25, -50, 50):
        hz = 220 * 2**(cents / 1200)
        requested = [dict(guide[0], frequency_hz=hz)]
        effective = refine_guide(words, 1, rate, requested)[0]["frequency_hz"]
        before = probe(lib, tone, rate, hz, 277)
        after = probe(lib, tone, rate, effective, 277)
        if (abs(1200 * math.log2(effective / hz)) > 50.000001 or
                after["target_error_db"] > -26 or after["backing_into_target_db"] > -20 or
                (not cents and effective != hz)):
            raise ValueError((cents, effective, after))
        results.append(dict(cents=cents, before=before, after=after))

    for signal in ([0] * rate, [0] * (rate // 2) + [30000] + [0] * (rate // 2 - 1),
                   [round(8000 * math.sin(math.tau * 277 * i / rate)) for i in range(rate)]):
        if refine_guide(signal, 1, rate, guide) != guide:
            raise ValueError("Changed an unsupported guide")
    short = [dict(guide[0], frames=2000)]
    if refine_guide(words, 1, rate, short) != short:
        raise ValueError("Short span changed")

    # Two consecutive notes in opposite-polarity stereo, with a left-only strike.
    pcm, spans = [], []
    for hz in (220, 330):
        spans.append(dict(start_frame=len(pcm)//2, frames=rate, frequency_hz=hz * 2**(25/1200)))
        for i in range(rate):
            x = round(8000 * math.sin(math.tau * hz * i / rate))
            pcm.extend((x, -x))
    strike = rate + rate // 2
    pcm[2 * strike] += 16000
    fixed = refine_guide(pcm, 2, rate, spans)
    if any(abs(s["frequency_hz"] - hz) > 0.1 for s, hz in zip(fixed, (220, 330))):
        raise ValueError(fixed)
    peaks = []
    for request in (spans, fixed):
        meta, tracks = process(lib, pcm, 2, rate, 2**33, request)
        target, rest = tracks["pitched-target"], tracks["residual"]
        if (meta["accepted_frames"] != 2 * rate or meta["input_start"] != 2**33 or
                max(abs(x / 32768 - a - b) for x, a, b in zip(pcm, target, rest)) > 1e-6):
            raise ValueError("Frame or reconstruction mismatch")
        # Summing cancels the opposite-polarity notes, exposing the isolated strike.
        hit = [abs(a+b) for a, b in zip(rest[::2], rest[1::2])]
        if hit.index(max(hit)) != strike or hit[strike] < 0.9 * 16000 / 32768:
            raise ValueError("Strike shifted or attenuated")
        peaks.append(hit[strike] * 32768 / 16000)
    report = dict(tones=results, strike_frame=strike, residual_peak_ratios=peaks)
    if voices:
        report["voices"] = {}
        for name, sr, samples in voice_sources(voices):
            hz = GUIDES[name] * 2**(25/1200)
            mix = [round(32768 * (x + 0.2 * math.cos(math.tau * 277 * i / sr)))
                   for i, x in enumerate(samples)]
            request = [dict(start_frame=0, frames=len(mix), frequency_hz=hz)]
            actual = refine_guide(mix, 1, sr, request)[0]["frequency_hz"]
            report["voices"][name] = dict(before=probe(lib, samples, sr, hz, 277),
                                           after=probe(lib, samples, sr, actual, 277))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    parser.add_argument("--voices", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    print(json.dumps(check(ctypes.CDLL(str(args.library.resolve())), args.voices), indent=2, allow_nan=False))
