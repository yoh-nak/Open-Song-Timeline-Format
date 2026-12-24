"""Check standalone stereo pair import using real mode exports and invalid copies."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import hashlib
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
from unittest.mock import Mock

from check_track_session import reject
from check_wav_host import fixture, FRAMES, ORIGIN
from export_modes import export_hpss_mode
from hpss_modes import prepare_hpss_modes
import import_modes
from import_modes import StereoPair
from track_set import TrackSet, require

START = ORIGIN + 101


def verify(folder, mode):
    sha = hashlib.sha256((folder/"pair.json").read_bytes()).hexdigest()
    summary = json.loads(subprocess.check_output(
        [sys.executable, "-I", "-S", "import_modes.py", folder.name, "--expected-sha256", sha],
        cwd=folder.parent))
    require(summary == dict(input_start=str(ORIGIN), timeline_start=str(START), rate=48000,
                            frames=FRAMES, mode=mode, manifest_sha256=sha), "CLI clocks")
    wav = {role: (folder/(role+".wav")).read_bytes()[58:] for role in ("harmonic", "percussive")}
    with StereoPair.open(folder, expected_sha256=sha) as pair:
        # All subsequent reads must come from the verified snapshots.
        moved = folder.rename(folder.with_name(mode+"-away"))
        try:
            for size in (4093, 65536):
                total = FRAMES+103
                received = {k: bytearray() for k in wav}
                for pos in range(0, total, size):
                    n = min(size, total-pos)
                    w = pair.read(START-13+pos, n)
                    require(w.start == START-13+pos and w.frames == n, "Wrong window")
                    for k in wav:
                        received[k].extend(struct.pack(f"<{2*n}f", *getattr(w, k)))
                for k in wav:
                    require(received[k] == bytes(13*8)+wav[k]+bytes(90*8), "Window drift")
            require(pair.read(0, 3).harmonic == (0.0,)*6, "Missing leading silence")
            require(pair.read(START+FRAMES, 1).percussive == (0.0,)*2, "Missing end silence")
            for args in ((0, 0), (0, 65537), (-1, 1), (2**64-1, 1), (True, 1)):
                reject(lambda: pair.read(*args))
        finally:
            moved.rename(folder)
    reject(lambda: pair.read(0, 1))


def failures(folder):
    path = folder/"pair.json"
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    for changes in (dict(timeline_start=START), dict(timeline_start="01"),
                    dict(input_start=str(2**64-FRAMES)), dict(mode="unknown"),
                    dict(method_version="3"), dict(channels=["R", "L"]), dict(pre_fader=1)):
        path.write_text(json.dumps(dict(json.loads(raw), **changes)))
        reject(lambda: StereoPair.open(folder))
    path.write_text(json.dumps(dict(json.loads(raw), timeline_start="0")))
    reject(lambda: StereoPair.open(folder, expected_sha256=sha))
    path.write_bytes(b'{"frames": 7,'+raw[1:])
    reject(lambda: StereoPair.open(folder))
    for changes in (dict(role="harmonic"), dict(file="../percussive.wav"), dict(peak=-1)):
        doc = json.loads(raw)
        doc["outputs"][1].update(changes)
        path.write_text(json.dumps(doc))
        reject(lambda: StereoPair.open(folder))
    path.write_bytes(raw)
    track = folder/"percussive.wav"
    hidden = track.rename(folder/"missing")
    reject(lambda: StereoPair.open(folder))
    hidden.rename(track)
    original = track.read_bytes()
    track.write_bytes(original[:-1]+bytes([original[-1]^1]))
    reject(lambda: StereoPair.open(folder))
    for corrupted in (original[:-8], original+b"x", b"FAIL"+original[4:],
                      original[:58]+struct.pack("<f", float("nan"))+original[62:]):
        track.write_bytes(corrupted)
        doc = json.loads(raw)
        doc["outputs"][1]["sha256"] = hashlib.sha256(corrupted).hexdigest()
        path.write_text(json.dumps(doc))
        reject(lambda: StereoPair.open(folder))
    track.write_bytes(original)
    path.write_bytes(raw)
    cancel = Mock(side_effect=[None, None, None, InterruptedError])
    reject(lambda: StereoPair.open(folder, checkpoint=cancel), InterruptedError)
    with StereoPair.open(folder, expected_sha256=sha) as pair:
        require(pair.frames == FRAMES, "Retry failed")


def check(lib, root):
    src, folder = root/"input.wav", root/"set"
    fixture(src, 2)
    prepare_hpss_modes(lib, src, folder, origin=ORIGIN, block=4093)
    song = TrackSet.open(folder)
    try:
        song.move("S", START)
        for mode in ("linked", "independent"):
            export_hpss_mode(song, root/mode, mode, block=4093)
    finally:
        song.close()
    standalone = root/"isolated"
    standalone.mkdir()
    shutil.copyfile(import_modes.__file__, standalone/"import_modes.py")
    for mode in ("linked", "independent"):
        verify((root/mode).rename(standalone/mode), mode)
    failures(standalone/"independent")
    print("Isolated CLI, both pairs x 70140 aligned frames, rejection, cancellation and retry OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
