"""Exercise one-source HPSS mode preparation with rollback and relocation."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from check_track_session import reject
from check_wav_host import fixture, FRAMES, ORIGIN
from hpss_modes import prepare_hpss_modes, preview_hpss_modes
from track_set import TrackSet, require
from track_session import save_session
from wav_host import digest


def check(lib, root, args):
    source, out = root/"input.wav", root/"set"
    fixture(source, 2)
    original = source.read_bytes()

    def run(**kwargs):
        return prepare_hpss_modes(lib, source, out, origin=ORIGIN, block=4093, **kwargs)

    def clean():
        require(not out.exists() and not list(root.glob(".hpss-*")), "Partial output escaped")

    def cancel():
        raise InterruptedError("Cancelled copy")

    reject(lambda: run(checkpoint=cancel), InterruptedError)
    clean()
    for phase in ("S", "L", "R"):
        reject(lambda: run(progress=lambda key, done, total: key == phase and done >= 8186),
               InterruptedError)
        clean()

    def fail(key, done, total):
        if key == "R" and done == total:
            raise OSError("Last block failed")

    reject(lambda: run(progress=fail), OSError)
    clean()

    def stop_save(timeline, path, *, checkpoint):
        save_session(timeline, path, checkpoint=cancel if path.name == "pair-2" else checkpoint)

    with patch("track_set.save_session", stop_save):
        reject(run, InterruptedError)
    clean()

    def replace(key, done, total):
        if key == "R" and done == total:
            source.write_bytes(original[:-1]+bytes([original[-1]^1]))

    reject(lambda: run(progress=replace))
    clean()
    fixture(source, 1)
    reject(run)
    clean()
    source.write_bytes(original)
    events = []

    def observe(key, done, total):
        require(not out.exists(), "Early publication")
        events.append((key, done, total))

    require(run(progress=observe) == out, "Wrong destination")
    require(events == [(key, min(pos+4093, FRAMES), FRAMES)
                       for key in ("S", "L", "R") for pos in range(0, FRAMES, 4093)],
            "Unexpected progress")
    before = digest(out/"set.json")
    reject(run, FileExistsError)
    require(digest(out/"set.json") == before and source.read_bytes() == original, "Overwrite")
    folder = out.rename(root/"moved")
    source.rename(root/"away.wav")
    song = TrackSet.open(folder)
    try:
        require([(p.clip_id, p.start, p.source_origin, p.channels, p.frames)
                 for p in song.placements] == [(key, ORIGIN, ORIGIN, ch, FRAMES)
                                              for key, ch in zip("SLR", (2, 1, 1))], "Clock drift")
        for role in ("harmonic", "percussive"):
            for key in "SLR":
                require(song.control(key, role).muted == (key != "S"), "Duplicate mix layer")
            for pos in range(0, FRAMES, 65536):
                n = min(65536, FRAMES-pos)
                ab = preview_hpss_modes(song, "S", "L", "R", role, pos, n)
                require(ab.linked.start == ab.independent.start == ORIGIN+pos and
                        ab.linked.frames == ab.independent.frames == n, "Preview drift")
        for key in "SLR":
            report = song.measure_reconstruction(key, ORIGIN, FRAMES)
            require(all(ch.over_limit == 0 for ch in report.channels), "Reconstruction exceeded limit")
    finally:
        song.close()
    cmd = [sys.executable, "-B", str(Path(__file__).with_name("hpss_modes.py")),
           str(args.library.resolve()), str(root/"away.wav"), str(out), "--origin", str(ORIGIN)]
    if args.dll_dir:
        cmd.extend(["--dll-dir", str(args.dll_dir.resolve())])
    subprocess.run(cmd, check=True, capture_output=True)
    cli = TrackSet.open(out)
    try:
        require(len(cli.placements) == 3, "CLI incomplete")
        preview_hpss_modes(cli, "S", "L", "R", "percussive", 65530, 17)
    finally:
        cli.close()
    print("S/L/R", FRAMES, "frames, progress, relocation, cancel, save failure and retry OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder), args)
