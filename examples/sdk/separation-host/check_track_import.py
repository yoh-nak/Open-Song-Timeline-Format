"""Check atomic offline placement against real rc.4 WAV exports."""
# SPDX-License-Identifier: MIT
import argparse
from concurrent.futures import ThreadPoolExecutor
import ctypes as c
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import wave

from check_wav_host import fixture, FRAMES, GUIDE, ORIGIN
from track_import import Timeline, prepare, require, samples
from wav_host import digest, export


def rejected(action, message):
    try:
        action()
    except ValueError as exc:
        require(message in str(exc), f"Unexpected rejection: {exc}")
    else:
        raise AssertionError(f"Expected {message}")


def exercise(lib, root, channels, guided):
    source, folder = root / "音声.wav", root / "pair"
    fixture(source, channels)
    guide = None
    if guided:
        guide = root / "notes.json"
        guide.write_text(json.dumps(GUIDE))
    meta = export(lib, source, folder, origin=ORIGIN, guide_path=guide, block=4093)
    timeline = Timeline(source, ORIGIN, guide)
    roles = ("pitched-target", "residual") if guided else ("harmonic", "percussive")
    with ThreadPoolExecutor(max_workers=1) as pool:
        with pool.submit(prepare, timeline.begin(), folder).result() as pending:
            timeline.commit(pending)
            rejected(lambda: timeline.commit(pending), "Stale")
    prior = timeline.tracks
    require(tuple(t.role for t in prior) == roles, "Role mismatch")
    with wave.open(str(source), "rb") as original:
        for i in range(0, FRAMES, 4093):
            n = min(4093, FRAMES-i)
            dry = samples(original, n)
            a, b = (t.read(ORIGIN+i, n) for t in prior)
            require(len(a) == len(b) == n*channels, "Missing samples")
            require(all(abs(x/32768-y-z) <= 1/meta["pcm16_scale"]+1e-7
                        for x, y, z in zip(dry, a, b)), "Alignment mismatch")
    rejected(lambda: prior[0].read(ORIGIN-1, 1), "Outside")
    rejected(lambda: prior[1].read(ORIGIN+FRAMES, 1), "Outside")
    manifest = folder / "result.json"
    raw = manifest.read_bytes()

    def attempt():
        with prepare(timeline.begin(), folder) as pair:
            timeline.commit(pair)

    for key, value, error in [
            ("accepted_frames", FRAMES-1, "accepted_frames"), ("status", False, "status"),
            ("input_start", ORIGIN+1, "input_start"), ("input_sha256", "0"*64, "Wrong source"),
            ("capability", "instrument-stems", "Unsupported method"),
            ("pcm16_scale", 10000, "reconstruct"), ("channels", 3, "channels"),
            ("outputs", meta["outputs"][::-1], "role"),
            ("outputs", [meta["outputs"][0], dict(meta["outputs"][1], file="../file.wav")], "role")]:
        manifest.write_text(json.dumps(dict(meta, **{key: value})))
        rejected(attempt, error)
    manifest.write_bytes(b'{"status":0,' + raw[1:])
    rejected(attempt, "Duplicate")
    manifest.write_bytes(raw)
    second = folder / meta["outputs"][1]["file"]
    before = prior[1].read(ORIGIN, 100)
    wav = second.read_bytes()
    second.write_bytes(wav[:44] + bytes(len(wav)-44))
    rejected(attempt, "digest mismatch")
    require(before == prior[1].read(ORIGIN, 100), "Published audio changed")
    changed = json.loads(raw)
    changed["outputs"][1]["sha256"] = digest(second)
    manifest.write_text(json.dumps(changed))
    rejected(attempt, "reconstruct")
    wrong_rate = bytearray(wav)
    struct.pack_into("<II", wrong_rate, 24, 44100, 44100*2*channels)
    second.write_bytes(wrong_rate)
    changed["outputs"][1]["sha256"] = digest(second)
    manifest.write_text(json.dumps(changed))
    rejected(attempt, "Track clock mismatch")
    second.write_bytes(wav)
    manifest.write_bytes(raw)
    for change in (timeline.cancel, timeline.begin):
        with prepare(timeline.begin(), folder) as pending:
            change()
            rejected(lambda: timeline.commit(pending), "Stale")
    with prepare(timeline.begin(), folder) as pending:
        timeline.origin += 1
        rejected(lambda: timeline.commit(pending), "Selection changed")
        timeline.origin = ORIGIN
    if guided:
        guide.write_text(json.dumps([dict(GUIDE[0], frequency_hz=123)]))
        rejected(attempt, "Changed pitch guide")
        guide.write_text(json.dumps(GUIDE))
    with prepare(timeline.begin(), folder) as pending:
        with source.open("r+b") as file:
            file.seek(100)
            file.write(b"changed")
        rejected(lambda: timeline.commit(pending), "changed")
    require(timeline.tracks is prior, "Partial pair installed")
    timeline.close()
    require(all(t._file.closed for t in prior), "Leaked snapshot")
    print(roles, channels, FRAMES, "aligned and rollback OK")
    if guided and channels == 2:
        fixture(source, channels)
        subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("track_import.py")),
                        str(source), str(folder), "--origin", str(ORIGIN), "--guide", str(guide)],
                       check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    lib = c.CDLL(str(args.library.resolve()))
    for channels in (1, 2):
        for guided in (False, True):
            with tempfile.TemporaryDirectory() as folder:
                exercise(lib, Path(folder), channels, guided)
