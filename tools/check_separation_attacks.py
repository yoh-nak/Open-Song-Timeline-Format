"""Measure the beginnings of four pinned singing takes through installed pitch-comb."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import hashlib
import json
import math
import os
from pathlib import Path
import struct
import sys
import wave

TESTS = Path(__file__).resolve().parents[1] / "sdk/source-separation/tests"
sys.path.insert(0, str(TESTS))
from check_competing import estimate
from check_pitch import probe, process, ratio_db


def transient(lib, signal, rate, hz):
    # Render the voice alone with the guide chosen on the mixture.
    words = [round(x * 32768) for x in signal]
    guide = [dict(start_frame=0, frames=len(words), frequency_hz=hz)]
    _, tracks = process(lib, words, 1, rate, 17, guide)
    end = rate * 40 // 1000
    dry = [x / 32768 for x in words[:end]]
    wet = tracks["pitched-target"][:end]
    if len(wet) != end:
        raise ValueError("Incomplete attack")
    return ratio_db(wet, dry), 20 * math.log10(max(map(abs, wet)) / max(map(abs, dry)))


def excerpts(folder):
    manifest = json.loads((TESTS / "other-voices.json").read_text(encoding="utf8"))
    for item in manifest["takes"]:
        path = folder / item["file"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sourceSha256"]:
            raise ValueError(f"Unexpected recording: {path.name}")
        rate = item["sampleRateHz"]
        n = rate // 5
        with wave.open(str(path), "rb") as src:
            if src.getparams()[:3] != (1, 2, rate):
                raise ValueError("Expected mono PCM16")
            data = struct.unpack(f"<{n}h", src.readframes(n))
        scale = 0.35 / max(map(abs, data))
        for ms in (80, 120, 200):
            signal = [x * scale for x in data[:rate * ms // 1000]]
            mix = [round(32768 * (x + 0.2 * math.cos(math.tau * 277 * i / rate)))
                   for i, x in enumerate(signal)]
            for cents in (0, -25, 25):
                # A fixed nominal guide. The sustained excerpt's measured F0
                # is not a ground-truth annotation for the start of the file.
                requested = 110 * 2**(cents / 1200)
                hz = estimate(mix, rate, requested)
                yield path.name, rate, signal, ms, cents, requested, hz


def measure(lib, folder):
    rows = []
    for name, rate, signal, ms, cents, requested, hz in excerpts(folder):
        result = probe(lib, signal, rate, hz, 277)
        level, peak = transient(lib, signal, rate, hz)
        baseline = result if hz == requested else probe(lib, signal, rate, requested, 277)
        dry_level, dry_peak = ((level, peak) if hz == requested else
                               transient(lib, signal, rate, requested))
        rows.append(dict(file=name, ms=ms, cents=cents,
                         applied_hz=round(hz, 5), attack_rms_db=round(level, 3),
                         attack_peak_db=round(peak, 3),
                         voice_into_residual_db=round(result["target_into_residual_db"], 3),
                         backing_into_target_db=round(result["backing_into_target_db"], 3),
                         target_error_db=round(result["target_error_db"], 3),
                         reconstruction=max(result["peak_error"], baseline["peak_error"]),
                         delta_rms_db=round(level - dry_level, 3),
                         delta_peak_db=round(peak - dry_peak, 3),
                         delta_target_error_db=round(result["target_error_db"] -
                                                     baseline["target_error_db"], 3),
                         delta_backing_db=round(result["backing_into_target_db"] -
                                                baseline["backing_into_target_db"], 3)))
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("takes", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    parser.add_argument("--check", action="store_true", help="compare with the rc.3 measurements")
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    rows = measure(ctypes.CDLL(str(args.library.resolve())), args.takes)
    if args.check:
        reference = Path(__file__).with_name("separation_attacks.json")
        expected = json.loads(reference.read_text(encoding="utf8"))
        if len(rows) != 36 or len(expected) != len(rows):
            raise ValueError("Expected four takes, three lengths and three guides")
        for row, ref in zip(rows, expected):
            for key, value in row.items():
                if key == "reconstruction":
                    continue  # probe() checks both renders against 1e-6
                tolerance = 0.01 if key.endswith("_db") else 0.001
                if isinstance(value, float):
                    if math.isclose(value, ref[key], abs_tol=tolerance, rel_tol=0):
                        continue
                elif value == ref[key]:
                    continue
                raise ValueError((row["file"], row["ms"], row["cents"], key, value, ref[key]))
    print(json.dumps(rows, indent=2, allow_nan=False))
