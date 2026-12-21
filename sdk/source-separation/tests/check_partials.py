"""Upper harmonic controls and optional CC BY 4.0 VocalSet measurements."""
# SPDX-License-Identifier: MIT
import argparse
import array
import ctypes
import json
import math
import os
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

from check_pitch import GUIDES, probe, voice_sources
from result import refine_guide


def controls():
    rate = 48000
    n = 9600
    request = 220 * 2**(25/1200)

    def estimate(frequencies, length=n):
        mono = [round(3500 * sum(math.sin(math.tau * f * i / rate) for f in frequencies))
                for i in range(length)]
        # Clip-relative note surrounded by unrelated PCM, inverted stereo.
        pcm = [25000, -25000] * 31 + [v for x in mono for v in (x, -x)] + [12000, 0] * 23
        guide = [dict(start_frame=31, frames=length, frequency_hz=request)]
        note = refine_guide(pcm, 2, rate, guide, harmonics=True)[0]
        if note["start_frame"] != 31 or note["frames"] != length:
            raise ValueError("Note moved")
        return note["frequency_hz"]

    actual = estimate([440, 660, 880, 277])
    if abs(actual - 220) > 0.1:
        raise ValueError(actual)
    for freqs in ([], [220, 222], [440, 660], [440, 880, 1320],
                  [440, 660, 895], [425, 637.5, 850]):
        if estimate(freqs) != request:
            raise ValueError(freqs)
    if estimate([440, 660, 880], 1800) != request:
        raise ValueError("Short span changed")
    return actual


def check_cli(library, dll_dir):
    # A missing fundamental, opposite stereo polarity and a nonzero origin.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        pcm = array.array("h")
        for i in range(9600):
            x = round(3500 * sum(math.sin(math.tau * f * i / 48000)
                                 for f in (440, 660, 880, 277)))
            pcm.extend([x, -x])
        if sys.byteorder != "little":
            pcm.byteswap()
        with wave.open(str(root / "input.wav"), "wb") as out:
            out.setparams((2, 2, 48000, 0, "NONE", ""))
            out.writeframes(pcm.tobytes())
        guide = [dict(start_frame=0, frames=9600, frequency_hz=223.2)]
        (root / "guide.json").write_text(json.dumps(guide), encoding="utf8")
        cli = Path(__file__).resolve().parents[1] / "examples/result.py"
        cmd = [sys.executable, "-B", str(cli), str(library.resolve()), "out", "input.wav",
               "--origin", "9876543210", "--refine-harmonics"]
        if dll_dir:
            cmd.extend(["--dll-dir", str(dll_dir.resolve())])
        for extra in ([], ["--guide", "guide.json", "--refine-guide"]):
            bad = subprocess.run(cmd + extra, cwd=root, capture_output=True)
            if bad.returncode != 2 or (root / "out").exists():
                raise ValueError("Invalid CLI combination accepted")
        subprocess.run(cmd + ["--guide", "guide.json"], cwd=root, check=True)
        meta = json.loads((root / "out/result.json").read_text(encoding="utf8"))
        if (meta["guide_refinement"] != "partial-consensus/3" or
                meta["requested_guide"] != guide or meta["accepted_frames"] != 9600 or
                abs(meta["guide"][0]["frequency_hz"] - 220) > 0.1 or
                [x["role"] for x in meta["outputs"]] != ["pitched-target", "residual"]):
            raise ValueError(meta)
        for item in meta["outputs"]:
            with wave.open(str(root / "out" / item["file"]), "rb") as wav:
                if item["input_start"] != 9876543210 or wav.getparams()[:4] != (2, 2, 48000, 9600):
                    raise ValueError(item)


def check(lib, voices):
    report = dict(stereo_hz=controls(), voices=[])
    if voices:
        for name, rate, samples in voice_sources(voices):
            for db in (0, 9, 18):
                signal = [x * 10**(-db*i/rate/20) for i, x in enumerate(samples)]
                mix = [round(32768 * (x + 0.2 * math.cos(math.tau * 277 * i / rate)))
                       for i, x in enumerate(signal)]
                for cents in (0, -25, 25):
                    hz = GUIDES[name] * 2**(cents/1200)
                    guide = [dict(start_frame=0, frames=len(signal), frequency_hz=hz)]
                    old = refine_guide(mix, 1, rate, guide)[0]["frequency_hz"]
                    new = refine_guide(mix, 1, rate, guide, harmonics=True)[0]["frequency_hz"]
                    if not cents and new != hz:
                        raise ValueError((name, db, "Changed reference guide"))
                    before = probe(lib, signal, rate, old, 277)
                    after = probe(lib, signal, rate, new, 277)
                    if (after["target_error_db"] > before["target_error_db"] + 0.1 or
                            after["backing_into_target_db"] > before["backing_into_target_db"] + 3):
                        raise ValueError((name, db, cents, before, after))
                    report["voices"].append(dict(file=name, decay_db_s=db, offset_cents=cents,
                                                 steady=before, harmonics=after))
        improved = [v for v in report["voices"] if v["offset_cents"] and
                    v["harmonics"]["target_error_db"] < v["steady"]["target_error_db"] - 1]
        if len(improved) < 12:
            raise ValueError("Fewer than 12 cases improved by 1 dB")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    parser.add_argument("--voices", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    check_cli(args.library, args.dll_dir)
    print(json.dumps(check(ctypes.CDLL(str(args.library.resolve())), args.voices),
                     indent=2, allow_nan=False))
