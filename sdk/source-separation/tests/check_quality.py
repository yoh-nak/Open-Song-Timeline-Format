"""Regression bounds for the synthetic HPSS fixtures, not general quality claims."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes as c
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from compare_hpss import evaluate


def check(lib, voices):
    results = evaluate(lib, voices)
    chord = results.pop("chord")
    if not (chord["solo_harmonic_into_percussive_db"] < -19
            and chord["solo_percussive_into_harmonic_db"] < -9
            and chord["mix_percussive_error_db"] < -5
            and chord["peak_reconstruction_error"] < 1e-6
            and all(x == 0 for x in chord["peak_shift_frames"])
            and all(abs(x) < 1.2 for x in chord["peak_change_db"])
            and all(abs(x) < 2.2 for x in chord["first_10ms_energy_change_db"])):
        raise ValueError(chord)
    for name, value in results.items():
        if not (value["sustain_into_percussive_db"] < (-32 if name == "vibrato" else -16)
                and value["strike_into_harmonic_db"] < -18
                and value["mix_percussive_error_db"] < -5
                and value["peak_shift_frames"] == 0
                and abs(value["first_10ms_energy_change_db"]) < 1
                and value["peak_reconstruction_error"] < 1e-6):
            raise ValueError((name, value))
    print("HPSS regression checks passed:", "chord", *results)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--voices", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    check(args.library, args.voices)
