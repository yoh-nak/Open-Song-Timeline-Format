"""Compare pitch-comb/1 with a short offline attack filter, without changing the SDK."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import math
import os
from pathlib import Path
from statistics import mean

from check_separation_attacks import excerpts, process, ratio_db
from separation_attack_filter import blend, eligible


def render(lib, samples, channels, rate, guide, decisions=None):
    words = [round(x * 32768) for x in samples]
    meta, tracks = process(lib, words, channels, rate, 2**33 + 17, guide)
    if meta["method_version"] != "1" or meta["input_start"] != 2**33 + 17:
        raise ValueError(meta)
    original = tuple(tracks[k][:] for k in ("pitched-target", "residual"))
    if decisions is None:
        decisions = [eligible(original[1], channels, rate, note) for note in guide]
    blend(words, tracks, channels, rate, [n for n, ok in zip(guide, decisions) if ok])
    updated = tracks["pitched-target"], tracks["residual"]
    for pair in (original, updated):
        if any(len(t) != len(words) for t in pair):
            raise ValueError("Changed length")
        if not all(abs(x/32768 - a - b) <= 1e-6 for x, a, b in zip(words, *pair)):
            raise ValueError("Reconstruction error")
    return original, updated


def boundaries(lib, rate):
    # Two neighboring notes with different left/right content, then a gap.
    n = rate // 10
    notes = [dict(start_frame=i*n, frames=n, frequency_hz=hz)
             for i, hz in enumerate((110, 246.94))]
    stereo = [x for i in range(2*n + 17)
              for x in (0.3*math.sin(i*0.17), 0.2*math.cos(i*0.03))]
    old, new = render(lib, stereo, 2, rate, notes, [True, True])
    for note in notes:
        start = note["start_frame"]
        for ch in range(2):
            mono = stereo[2*start+ch:2*(start+n):2]
            _, single = render(lib, mono, 1, rate, [dict(note, start_frame=0)], [True])
            for joint, isolated, ref in zip(new, single, old):
                part = joint[2*start+ch:2*(start+n):2]
                tail = round(rate * 0.040)
                if part != isolated or part[tail:] != ref[2*(start+tail)+ch:2*(start+n):2]:
                    raise ValueError("Channel, tail or note mismatch")
    if any(a[4*n:] != b[4*n:] for a, b in zip(old, new)):
        raise ValueError("Gap changed")


def compare(lib, folder):
    rows = []
    for name, rate, signal, ms, cents, _, hz in excerpts(folder):
        guide = [dict(start_frame=0, frames=len(signal), frequency_hz=hz)]
        backing = [0.2 * math.cos(math.tau * 277 * i / rate) for i in range(len(signal))]
        mix = [x+y for x, y in zip(signal, backing)]
        end = rate * 40 // 1000
        # Freeze the decision from the mix for both isolated sources.
        mixed = render(lib, mix, 1, rate, guide)
        decisions = [eligible(mixed[0][1], 1, rate, guide[0])]
        metrics = []
        for voice, other, combined in zip(render(lib, signal, 1, rate, guide, decisions),
                                          render(lib, backing, 1, rate, guide, decisions), mixed):
            attack = voice[0][:end]
            metrics.append(dict(rms=ratio_db(attack, signal[:end]),
                                peak=20*math.log10(max(map(abs, attack))/max(map(abs, signal[:end]))),
                                voice_leak=ratio_db(voice[1], signal),
                                backing_leak=ratio_db(other[0], backing),
                                error=ratio_db((x-y for x, y in zip(combined[0], signal)), signal)))
        before, after = metrics
        rows.append(dict(file=name, ms=ms, cents=cents, applied=decisions[0],
                         **{k: round(after[k]-before[k], 4) for k in before}))
    if len(rows) != 36 or any(r["error"] > 0 or r["voice_leak"] > 0 for r in rows):
        raise ValueError("Recorded attack error or leakage regression")
    if mean(r["rms"] for r in rows) <= 0 or max(r["backing_leak"] for r in rows) > 0:
        raise ValueError("Attack level or 277 Hz leakage regression")
    return rows


def sweep(lib):
    rate = 44100
    guide = [dict(start_frame=0, frames=8820, frequency_hz=110)]
    rows = []
    for hz in range(111, 331):
        pcm = [0.2*math.cos(math.tau*hz*i/rate) for i in range(8820)]
        old, new = render(lib, pcm, 1, rate, guide)
        _, forced = render(lib, pcm, 1, rate, guide, [True])
        rows.append(dict(hz=hz, forced_db=round(ratio_db(forced[0], pcm), 4),
                         original_db=round(ratio_db(old[0], pcm), 4),
                         filtered_db=round(ratio_db(new[0], pcm), 4)))
    if any(r["filtered_db"] > r["original_db"] for r in rows):
        raise ValueError("Tone leakage increased")
    if not any(r["filtered_db"] < r["original_db"] for r in rows):
        raise ValueError("Filter never engaged")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    lib = ctypes.CDLL(str(args.library.resolve()))
    for rate in (44100, 48000):
        boundaries(lib, rate)
    print(json.dumps(dict(recorded_delta_db=compare(lib, args.takes), tones=sweep(lib)),
                     indent=2, allow_nan=False))
