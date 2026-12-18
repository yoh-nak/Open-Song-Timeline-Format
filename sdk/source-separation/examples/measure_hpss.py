"""Measure the installed HPSS DLL on original synthetic sources (MIT).

All audio is synthesized here. No recordings, samples, scores or model weights.
"""
# SPDX-License-Identifier: MIT
import argparse
import ctypes as c
import json
import math
import os
from pathlib import Path

RATE = 48000
SIZE = RATE * 4 + 17
HITS = [12000 + 24000 * i for i in range(8)]
PCM = c.c_float * SIZE


def sources():
    sustained, attacks = PCM(), PCM()
    for i in range(SIZE):
        phase = math.tau * i / RATE
        sustained[i] = sum(0.09 * math.sin(f * phase) for f in (220, 330, 554.37))
    for start in HITS:
        for j in range(3600):
            t = j / RATE
            attacks[start+j] = math.exp(-90*t) * (
                0.38 * math.cos(math.tau * (170 - 300*t) * t)
                + 0.20 * math.cos(math.tau * 3523 * t))
    return sustained, attacks


def ratio_db(actual, reference):
    return 10 * math.log10(sum(x*x for x in actual) / sum(x*x for x in reference))


def measure(lib):
    fn = lib.ostf_hpss_v1
    ptr = c.POINTER(c.c_float)
    fn.argtypes = [ptr, c.c_size_t, c.c_uint, c.c_uint, ptr, ptr]
    fn.restype = c.c_int

    def split(x):
        h, p = PCM(), PCM()
        status = fn(x, SIZE, 1, RATE, h, p)
        if status:
            raise RuntimeError(status)
        return h, p

    tone, hits = sources()
    mix = PCM(*(a+b for a, b in zip(tone, hits)))
    h, p = split(mix)
    # Solo leakage is distinct from error in a nonlinear mixture.
    leak_p = split(tone)[1]
    leak_h = split(hits)[0]
    peak_delta, shift, attack_energy = [], [], []
    for start in HITS:
        window = range(start-240, start+960)
        ref = max(window, key=lambda i: abs(hits[i]))
        got = max(window, key=lambda i: abs(p[i]))
        shift.append(got-ref)
        peak_delta.append(20 * math.log10(abs(p[got]/hits[ref])))
        attack_energy.append(ratio_db(p[start:start+480], hits[start:start+480]))
    return {
        "rate_hz": RATE, "frames": SIZE, "transients": len(HITS),
        "peak_reconstruction_error": max(abs(a+b-x) for a,b,x in zip(h,p,mix)),
        "solo_harmonic_into_percussive_db": ratio_db(leak_p, tone),
        "solo_percussive_into_harmonic_db": ratio_db(leak_h, hits),
        "mix_harmonic_error_db": ratio_db((a-b for a,b in zip(h,tone)), tone),
        "mix_percussive_error_db": ratio_db((a-b for a,b in zip(p,hits)), hits),
        "peak_shift_frames": shift, "peak_change_db": peak_delta,
        "first_10ms_energy_change_db": attack_energy,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    result = measure(c.CDLL(str(args.library.resolve())))
    print(json.dumps(result, indent=2, allow_nan=False))
