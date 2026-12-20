"""Check an installed library's JSON and WAV handoff (Python standard library)."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes as c
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from result import process, save
from separate import demo, load


def verify(lib):
    data, channels, rate = demo()
    origin = 2**32 + 17
    meta, signals = process(lib, data, channels, rate, origin)
    with tempfile.TemporaryDirectory() as directory:
        dest = Path(directory) / "audio"
        # Simulate a disk failure after both WAV writes and before publication.
        with patch.object(Path, "write_text", side_effect=OSError("metadata rejected")):
            try:
                save(dest, dict(meta), signals)
            except OSError as error:
                if str(error) != "metadata rejected":
                    raise
            else:
                raise ValueError("Expected metadata failure")
        if dest.exists() or list(Path(directory).iterdir()):
            raise ValueError("Partial result escaped")
        save(dest, meta, signals)
        result = json.loads((dest / "result.json").read_text(encoding="utf8"))
        if (result["format"] != "separation-result/1" or result["status"] != 0 or
                result["capability"] != "harmonic-percussive" or result["method"] != "hpss" or
                result["method_version"] != "2" or result["model"] is not None or
                result["model_version"] is not None or result["model_license"] is not None or
                result["code_license"] != "MIT" or result["runtime"] != "offline-cpu" or
                result["frame_mapping"] != "identity" or result["input_start"] != origin or
                result["input_frames"] != len(data) or result["accepted_frames"] != len(data) or
                result["channels"] != channels or result["sample_rate_hz"] != rate):
            raise ValueError(result)
        if [item["role"] for item in result["outputs"]] != ["harmonic", "percussive"]:
            raise ValueError("Incorrect roles")
        pair = []
        for item in result["outputs"]:
            path = dest / item["file"]
            samples, count, hz = load(path)
            if (len(samples) != len(data) or count != channels or hz != rate or
                    item["input_start"] != origin or item["frames"] != len(data) or
                    item["sha256"] != hashlib.sha256(path.read_bytes()).hexdigest()):
                raise ValueError(item)
            pair.append(samples)
        scale = result["pcm16_scale"]
        peak = max(abs((a+b)/scale-x/32768) for a,b,x in zip(*pair, data))
        if peak > 1/scale + 1e-6:
            raise ValueError(peak)
        print("result.json, two aligned WAVs, rollback OK, decoded peak error", peak)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    verify(c.CDLL(str(args.library.resolve())))
