"""Competing harmonic series and optional independent singing takes."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import hashlib
import json
import math
import os
from pathlib import Path
import struct
import wave

from check_pitch import probe
from result import refine_guide


def estimate(pcm, rate, hz):
    guide = [dict(start_frame=0, frames=len(pcm), frequency_hz=hz)]
    return refine_guide(pcm, 1, rate, guide, harmonics=True)[0]["frequency_hz"]


def competing():
    rows = []
    for neighbor in (216.8, 223.2):
        for ratio in (0.5, 1, 2, 3):
            shifts = []
            for phase in (0, math.pi/2, math.pi, 3*math.pi/2):
                # Match the rc.1 probe at ratio 2. Keep PCM16 in range at 3.
                scale = 2000 if ratio == 3 else 2400
                mix = [round(scale * sum(math.sin(k*220*t) + ratio*math.sin(k*neighbor*t+phase)
                                         for k in (2, 3, 4, 5)))
                       for t in (math.tau*i/48000 for i in range(9600))]
                hz = estimate(mix, 48000, 220)
                shifts.append(round(1200 * math.log2(hz/220), 3))
            rows.append(dict(neighbor_hz=neighbor, ratio=ratio, changes_cents=shifts))
    if any(any(row["changes_cents"]) for row in rows):
        raise ValueError("A competing harmonic series changed the requested guide")
    return rows


def recorded(lib, folder):
    manifest = json.loads(Path(__file__).with_name("other-voices.json").read_text(encoding="utf8"))
    rows = []
    for item in manifest["takes"]:
        path = folder / item["file"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sourceSha256"]:
            raise ValueError(f"Unexpected recording: {path.name}")
        rate, n = item["sampleRateHz"], item["frameCount"]
        with wave.open(str(path), "rb") as src:
            if src.getparams()[:3] != (1, 2, rate):
                raise ValueError("Expected mono PCM16")
            src.setpos(item["startFrame"])
            data = struct.unpack(f"<{n}h", src.readframes(n))
        scale = 0.35 / max(map(abs, data))
        signal = [x * scale for x in data]
        mix = [round(32768 * (x + 0.2 * math.cos(math.tau * 277 * i / rate)))
               for i, x in enumerate(signal)]
        for cents in (0, -25, 25):
            requested = item["sourceHz"] * 2**(cents/1200)
            actual = estimate(mix, rate, requested)
            rows.append(dict(file=path.name, offset_cents=cents,
                             requested=probe(lib, signal, rate, requested, 277),
                             applied=probe(lib, signal, rate, actual, 277)))
    improved = 0
    for row in rows:
        ref, out = row["requested"], row["applied"]
        if not row["offset_cents"] and ref["guide_hz"] != out["guide_hz"]:
            raise ValueError("Reference pitch changed")
        if (out["target_error_db"] > ref["target_error_db"] + 0.1 or
                out["backing_into_target_db"] > ref["backing_into_target_db"] + 1):
            raise ValueError(row)
        improved += out["target_error_db"] < ref["target_error_db"] - 1
    if improved < 7:
        raise ValueError("Too few detuned cases improved on the four pinned takes")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    parser.add_argument("--takes", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    result = dict(competing=competing())
    if args.takes:
        result["recordings"] = recorded(ctypes.CDLL(str(args.library.resolve())), args.takes)
    print(json.dumps(result, indent=2, allow_nan=False))
