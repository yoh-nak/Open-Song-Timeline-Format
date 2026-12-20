"""Compare two installed HPSS libraries with aligned clean references."""
# SPDX-License-Identifier: MIT
import argparse
import array
import ctypes as c
import hashlib
import json
import math
import os
from pathlib import Path
import random
import sys
import wave

from measure_hpss import measure, ratio_db


def voice_sources(folder):
    manifest = Path(__file__).resolve().parents[1] / "tests/voice-sources.json"
    for item in json.loads(manifest.read_text(encoding="utf8"))["voices"]:
        path = folder / item["file"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sourceSha256"]:
            raise ValueError(f"Unexpected recording: {path.name}")
        with wave.open(str(path)) as wav:
            if wav.getparams()[:3] != (1, 2, 44100):
                raise ValueError("Expected mono PCM16 at 44100 Hz")
            wav.setpos(item["startFrame"])
            data = array.array("h", wav.readframes(7728))
            if sys.byteorder != "little":
                data.byteswap()
            if len(data) != 7728:
                raise ValueError("Incomplete voice excerpt")
            scale = 0.35 / max(map(abs, data))
            yield path.name, 44100, [x * scale for x in data]


def probe(lib, rate, signal):
    # A reproducible broadband strike with a known first peak.
    length = len(signal)
    onset = length // 2
    rng = random.Random(42)
    hits = [0.0] * length
    hits[onset] = 0.55
    for i in range(1, rate // 20):
        hits[onset+i] = rng.uniform(-0.38, 0.38) * math.exp(-100*i/rate)
    buffer = c.c_float * length
    fn = lib.ostf_hpss_v1
    ptr = c.POINTER(c.c_float)
    fn.argtypes = [ptr, c.c_size_t, c.c_uint, c.c_uint, ptr, ptr]
    fn.restype = c.c_int

    def split(x):
        h, p = buffer(), buffer()
        status = fn(x, length, 1, rate, h, p)
        if status:
            raise RuntimeError(status)
        return h, p

    clean, strike = buffer(*signal), buffer(*hits)
    mix = buffer(*(x+y for x,y in zip(clean, strike)))
    h, p = split(mix)
    interval = slice(onset, onset + rate // 100)
    peak = max(range(onset-rate//200, onset+rate//50), key=lambda i: abs(p[i]))
    return {
        "frames": length, "rate_hz": rate,
        "sustain_into_percussive_db": ratio_db(split(clean)[1], clean),
        "strike_into_harmonic_db": ratio_db(split(strike)[0], strike),
        "mix_harmonic_error_db": ratio_db((a-b for a,b in zip(h, clean)), clean),
        "mix_percussive_error_db": ratio_db((a-b for a,b in zip(p, strike)), strike),
        "peak_shift_frames": peak - onset,
        "peak_change_db": 20 * math.log10(abs(p[peak]/strike[onset])),
        "first_10ms_energy_change_db": ratio_db(p[interval], strike[interval]),
        "peak_reconstruction_error": max(abs(a+b-x) for a,b,x in zip(h,p,mix)),
    }


def evaluate(path, folder):
    lib = c.CDLL(str(path.resolve()))
    signal = [0.24 * math.sin(math.tau*440*i/48000 + 1.6*math.sin(math.tau*5*i/48000))
              for i in range(48000)]
    result = {"chord": measure(lib), "vibrato": probe(lib, 48000, signal)}
    if folder:
        for name, rate, samples in voice_sources(folder):
            result[name] = probe(lib, rate, samples)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("candidate", type=Path)
    parser.add_argument("--voices", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    print(json.dumps({name: evaluate(path, args.voices) for name, path in
                      [("baseline", args.baseline), ("candidate", args.candidate)]},
                     indent=2, allow_nan=False))
