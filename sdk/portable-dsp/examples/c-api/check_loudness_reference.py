# SPDX-License-Identifier: MIT
"""Offline EBU Tech 3341 and 3342 Table 1 checks. Supply your own licensed v05 ZIP.
No playback, network access, extraction or redistribution of reference audio.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import wave
import zipfile

from pcm16_wav import _read_pcm_blocks

# Exact archive measured here, including the double extensions of some members.
SHA256 = "9cc500b4df83f7c21855c74dce795ef5209a752bf884253ae57d0ce512efb062"


def measure(z, name, exe, trace):
    with z.open(name) as stream, wave.open(stream) as wav:
        frames = wav.getnframes()
        width = wav.getsampwidth()
        if (wav.getframerate(), wav.getnchannels()) != (48000, 2) or width not in (2, 3):
            raise ValueError(name)
        mode = "--trace" if trace else "--native-float"
        # Trace mode is restricted to the four short, bounded reference sequences.
        with subprocess.Popen([exe, mode, "2", str(frames)], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE) as worker:
            with worker.stdin:
                for block in _read_pcm_blocks(wav, frames, width, 2, 4096):
                    worker.stdin.write(block.tobytes())
            report = json.load(worker.stdout)
            if worker.wait() or report["frames"] != frames:
                raise ValueError(name)
            return report


def checks(case, report):
    if case in (1, 2):
        for key in ("momentaryLufs", "shortTermLufs", "integratedLufs"):
            yield report[key], -23 if case == 1 else -33
    elif case <= 8:
        yield report["integratedLufs"], -23
    elif case in (9, 11, 12, 14):
        first, stride = {9: (30, 1), 11: (60, 60), 12: (10, 1), 14: (8, 8)}[case]
        column = {9: 1, 11: 3, 12: 0, 14: 2}[case]
        rows = report["trace"][first-1::stride]
        if len(rows) != {9: 121, 12: 91}.get(case, 20):
            raise ValueError("Incomplete trace")
        for i, row in enumerate(rows):
            yield row[column], -23 if stride == 1 else -38+i
    elif case in (10, 13):
        yield report["maxShortTermLufs" if case == 10 else "maxMomentaryLufs"], -23
    else:
        yield report["truePeakDbtp"], -6 if case < 19 else 3 if case == 19 else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("worker", type=Path)
    parser.add_argument("--range-only", action="store_true", help="Check just the six Tech 3342 signals")
    args = parser.parse_args()
    with args.archive.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SHA256:
            parser.error("Expected the measured EBU Loudness test set v05 ZIP")
        with zipfile.ZipFile(src) as z:
            failures = files = 0
            ranges = {}
            for case in (() if args.range_only else range(1, 24)):
                if case == 6:  # Multichannel layouts outside this meter's scope.
                    continue
                prefix = {7: "7_", 8: "2011-8_"}.get(case, f"{case}-")
                names = [n for n in z.namelist() if n.startswith("seq-3341-" + prefix)]
                if len(names) != (20 if case in (10, 13) else 1):
                    raise ValueError(names)
                errors = []
                for name in names:
                    result = measure(z, name, args.worker.resolve(strict=True), case in (9, 11, 12, 14))
                    if case in (7, 8):
                        ranges[case-2] = result["loudnessRangeLu"]
                    files += 1
                    for actual, target in checks(case, result):
                        delta = actual - target
                        errors.append(delta)
                        if not (-0.1 <= delta <= 0.1 if case < 15 else -0.4 <= delta <= 0.2):
                            failures += 1
                            print(name, actual, target)
                print(f"#{case} n={len(errors)} error [{min(errors):+.5f}, {max(errors):+.5f}]", flush=True)
            # The two programmes are shared with Tech 3341 cases 7 and 8.
            for case, target in enumerate((10, 5, 20, 15, 5, 15), 1):
                if case not in ranges:
                    names = [n for n in z.namelist() if f"seq-3342-{case}-" in n]
                    if len(names) != 1:
                        raise ValueError(names)
                    result = measure(z, names[0], args.worker.resolve(strict=True), False)
                    ranges[case] = result["loudnessRangeLu"]
                    files += 1
                actual = ranges[case]
                if not abs(actual - target) <= 1:
                    failures += 1
                print(f"3342 #{case} LRA {actual:.5f} LU, target {target} ±1 LU", flush=True)
            print(f"{files} files, {failures} failed readings")
            return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
