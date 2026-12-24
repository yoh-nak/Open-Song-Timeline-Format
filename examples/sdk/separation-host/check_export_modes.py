"""Check pre-fader mode exports against WAVs and previews, including rollback."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import hashlib
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
from unittest.mock import patch
import wave

import export_modes
from check_track_session import reject
from check_wav_host import fixture, FRAMES, ORIGIN
from export_modes import export_hpss_mode
from hpss_modes import prepare_hpss_modes, preview_hpss_modes
from track_set import TrackSet, require


def read_saved(folder, index, role):
    pair = folder/f"pair-{index}"
    scale = json.loads((pair/"result.json").read_text())["pcm16_scale"]
    with wave.open(str(pair/(role+".wav")), "rb") as wav:
        raw = wav.readframes(FRAMES)
    return [v/scale for v, in struct.iter_unpack("<h", raw)]


def verify(song, folder, out, mode, source_hash, start):
    doc = json.loads((out/"pair.json").read_text())
    require(doc["mode"] == mode and doc["frames"] == FRAMES and
            doc["input_start"] == str(ORIGIN) and doc["timeline_start"] == str(start)
            and doc["input_sha256"] == source_hash and doc["frame_mapping"] == "identity"
            and doc["method"] == "hpss" and doc["model"] is None and
            doc["channels"] == ["L", "R"], "Wrong metadata")
    require([r["role"] for r in doc["outputs"]] == ["harmonic", "percussive"], "Wrong roles")
    for item in doc["outputs"]:
        role = item["role"]
        data = (out/item["file"]).read_bytes()
        require(hashlib.sha256(data).hexdigest() == item["sha256"], "Wrong digest")
        require(data[:4] == b"RIFF" and data[8:16] == b"WAVEfmt " and
                struct.unpack_from("<HHIIHH", data, 20) == (3, 2, 48000, 384000, 8, 32) and
                data[50:54] == b"data" and len(data) == 58+8*FRAMES, "Wrong WAV")
        if mode == "linked":
            samples = read_saved(folder, 0, role)
        else:
            samples = [x for pair in zip(read_saved(folder, 1, role),
                                         read_saved(folder, 2, role), strict=True) for x in pair]
        require(data[58:] == struct.pack(f"<{2*FRAMES}f", *samples), "Routing or gain error")
        peak = 0
        for pos in range(0, FRAMES, 65536):
            n = min(65536, FRAMES-pos)
            ab = preview_hpss_modes(song, "S", "L", "R", role, pos, n)
            preview = getattr(ab, mode)
            peak = max(peak, preview.peak)
            require(preview.start == start+pos and data[58+pos*8:58+(pos+n)*8] ==
                    struct.pack(f"<{2*n}f", *preview.pcm), "A/B drift")
        require(peak == item["peak"], "Wrong peak")


def check(lib, root, args):
    src, folder = root/"input.wav", root/"set"
    fixture(src, 2)
    source_hash = hashlib.sha256(src.read_bytes()).hexdigest()
    prepare_hpss_modes(lib, src, folder, origin=ORIGIN, block=4093)
    src.rename(root/"away.wav")
    song = TrackSet.open(folder)
    try:
        song.move("S", ORIGIN+101)
        song.move("L", 0)
        song.set_control("S", "harmonic", muted=True)
        song.set_control("R", "percussive", gain=3)
        out = root/"out"

        def run(**kw):
            return export_hpss_mode(song, out, "independent", block=4093, **kw)

        def clean():
            require(not out.exists() and not list(root.glob(".mode-*")), "Partial pair")

        reject(lambda: export_hpss_mode(song, out, "invalid"))
        reject(lambda: export_hpss_mode(song, out, "linked", block=0))
        for limit in (4093, FRAMES):
            reject(lambda: run(progress=lambda n, total: n >= limit), InterruptedError)
            clean()
        reject(lambda: run(progress=lambda n, total: song.move("R", 21)))
        clean()
        read = export_modes._mode_window

        def fail(host, clips, mode, role, offset, frames):
            if role == "percussive" and offset == 4093:
                raise OSError("Second track failure")
            return read(host, clips, mode, role, offset, frames)

        with patch.object(export_modes, "_mode_window", fail):
            reject(run, OSError)
        clean()
        for mode in ("linked", "independent"):
            dest = root/mode
            progress = []
            export_hpss_mode(song, dest, mode, block=4093,
                             progress=lambda n, total: progress.append((n, total)))
            require(progress == [(min(i+4093, FRAMES), FRAMES)
                                 for i in range(0, FRAMES, 4093)], "Progress drift")
            verify(song, folder, dest, mode, source_hash, ORIGIN+101)
            reject(lambda: export_hpss_mode(song, dest, mode), FileExistsError)
        subprocess.run([sys.executable, "-B", str(Path(export_modes.__file__)),
                        str(folder), str(out), "independent"], check=True, capture_output=True)
        song.move("S", ORIGIN)
        verify(song, folder, out, "independent", source_hash, ORIGIN)
    finally:
        song.close()
    print("Both modes x two roles x", FRAMES, "frames exact, clocks, CLI and rollback OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder), args)
