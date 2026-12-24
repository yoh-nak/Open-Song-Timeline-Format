"""Independent WAV and result.json comparison using the installed library."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes as c
import json
import math
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
from unittest.mock import patch
import wave

import wav_host as host
from result import process, save
from separate import load

ORIGIN = 2**54 + 37
FRAMES = 70037
GUIDE = [dict(start_frame=101, frames=34000, frequency_hz=220),
         dict(start_frame=34101, frames=FRAMES-34200, frequency_hz=330)]


def fixture(path, channels):
    with wave.open(str(path), "wb") as out:
        out.setparams((channels, 2, 48000, FRAMES, "NONE", ""))
        for start in range(0, FRAMES, 997):
            words = []
            for i in range(start, min(start+997, FRAMES)):
                words.append(round(32767 * math.sin(math.tau * 220 * i / 48000)))
                if channels == 2:
                    words.append(-32768 if i % 4093 == 1 else 0)
            out.writeframesraw(struct.pack(f"<{len(words)}h", *words))


def compare(lib, args, root, channels, guided):
    source = root / "入力.wav"
    out, ref = root / "tracks", root / "reference"
    fixture(source, channels)
    cmd = [sys.executable, "-B", str(Path(host.__file__).resolve()), str(args.library.resolve()),
           str(source), str(out), "--origin", str(ORIGIN), "--block", "4093"]
    if args.dll_dir:
        cmd.extend(["--dll-dir", str(args.dll_dir.resolve())])
    if guided:
        notes = root / "notes.json"
        notes.write_text(json.dumps(GUIDE))
        cmd.extend(["--guide", str(notes)])
    before = host.digest(source)
    subprocess.run(cmd, check=True)
    meta = json.loads((out / "result.json").read_text())
    expected, tracks = process(lib, *load(source), ORIGIN, GUIDE if guided else None)
    save(ref, expected, tracks)
    if meta.pop("input_sha256") != before or host.digest(source) != before or meta != expected:
        raise ValueError("Source or metadata mismatch")
    samples = []
    for item in meta["outputs"]:
        path = out / item["file"]
        if path.read_bytes() != (ref / path.name).read_bytes() or host.digest(path) != item["sha256"]:
            raise ValueError("WAV mismatch")
        data, count, rate = load(path)
        if (count, rate, len(data)) != (channels, 48000, FRAMES * channels):
            raise ValueError("Unexpected output shape")
        samples.append(data)
    error = max(abs(x/32768 - (a+b)/meta["pcm16_scale"])
                for x, a, b in zip(load(source)[0], *samples))
    if error > 1.00001/meta["pcm16_scale"] + 1e-7:
        raise ValueError("PCM16 reconstruction")
    print(meta["method"], channels, "exact WAVs, scale", meta["pcm16_scale"], "peak", error)


def recorded(lib, folder):
    manifest = Path(__file__).resolve().parents[3] / "sdk/source-separation/tests/other-voices.json"
    for take in json.loads(manifest.read_text(encoding="utf8"))["takes"]:
        source = folder / take["file"]
        if host.digest(source) != take["sourceSha256"]:
            raise ValueError("Unexpected recording")
        pcm, channels, rate = load(source)
        for guided in (False, True):
            with tempfile.TemporaryDirectory() as temp:
                root = Path(temp)
                guide = path = None
                if guided:
                    guide = [dict(start_frame=0, frames=len(pcm)//channels,
                                  frequency_hz=take["sourceHz"])]
                    path = root / "notes.json"
                    path.write_text(json.dumps(guide))
                out = root / "tracks"
                actual = host.export(lib, source, out, origin=ORIGIN, guide_path=path, block=4093)
                expected, tracks = process(lib, pcm, channels, rate, ORIGIN, guide)
                save(root / "ref", expected, tracks)
                if actual.pop("input_sha256") != take["sourceSha256"] or actual != expected:
                    raise ValueError("Recorded handoff mismatch")
                for item in actual["outputs"]:
                    if host.digest(out / item["file"]) != item["sha256"]:
                        raise ValueError("Recorded track hash mismatch")
        print(source.name, len(pcm)//channels, rate, "both methods match")


def failures(lib, root):
    source, guide, out = root / "source.wav", root / "guide.json", root / "tracks"
    for case in ("cancel", "last", "changed", "guide", "truncated", "metadata", "second", "exists"):
        fixture(source, 2)
        guide.write_text(json.dumps(GUIDE))
        if case == "truncated":
            source.write_bytes(source.read_bytes()[:-10])
        if case == "exists":
            out.mkdir()
            (out / "keep").write_bytes(b"previous")

        def progress(n, total):
            if case == "changed" and n == 4093:
                stamp = source.stat()
                with source.open("r+b") as stream:
                    stream.seek(100)
                    stream.write(b"abc")
                os.utime(source, ns=(stamp.st_atime_ns, stamp.st_mtime_ns))
            if case == "guide" and n == 4093:
                guide.write_text("[]")
            return case == "cancel" or (case == "last" and n == total)

        encode = host.encode

        def save_track(track, path, meta, **kwargs):
            if case == "second" and meta["outputs"]:
                raise OSError("second track")
            encode(track, path, meta, **kwargs)

        expected = {"cancel": InterruptedError, "last": InterruptedError,
                    "changed": RuntimeError, "guide": RuntimeError, "truncated": ValueError,
                    "exists": FileExistsError}.get(case, OSError)
        try:
            with patch.object(host, "encode", save_track):
                if case == "metadata":
                    with patch.object(Path, "write_text", side_effect=OSError("metadata")):
                        host.export(lib, source, out, block=4093)
                else:
                    host.export(lib, source, out, guide_path=guide, block=4093, progress=progress)
        except expected as exc:
            if case in ("changed", "guide") and "changed" not in str(exc):
                raise
        else:
            raise ValueError(case)
        if list(root.glob(".separate-*")) or (case != "exists" and out.exists()):
            raise ValueError("Partial output: " + case)
    if (out / "keep").read_bytes() != b"previous":
        raise ValueError("Existing output replaced")
    print("8 failure cases, no partial output")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    parser.add_argument("--takes", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    lib = c.CDLL(str(args.library.resolve()))
    for channels in (1, 2):
        for guided in (False, True):
            with tempfile.TemporaryDirectory() as folder:
                compare(lib, args, Path(folder), channels, guided)
    with tempfile.TemporaryDirectory() as folder:
        failures(lib, Path(folder))
    if args.takes:
        recorded(lib, args.takes)
