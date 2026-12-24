"""Exercise overlapping saved sessions against independent per-clip reads."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes as c
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from check_track_session import reject
from check_wav_host import fixture, FRAMES, GUIDE, ORIGIN
from track_import import Timeline, prepare, require
from track_session import save_session
import track_set as host
from wav_host import export


def make_pair(lib, root, channels, guided, origin):
    root.mkdir()
    source, pair = root / "in.wav", root / "tracks"
    fixture(source, channels)
    guide = None
    if guided:
        guide = root / "notes.json"
        guide.write_text(json.dumps(GUIDE))
    export(lib, source, pair, origin=origin, guide_path=guide, block=4093)
    original = Timeline(source, origin, guide)
    try:
        with prepare(original.begin(), pair) as pending:
            original.commit(pending)
        save_session(original, root / "session")
        return {t.role: t.read(origin, FRAMES) for t in original.tracks}
    finally:
        original.close()


def compare(timeline, clips):
    # Independent oracle slices the original tracks at host window boundaries.
    for start in range(ORIGIN-17, ORIGIN+2*FRAMES+50, 4093):
        expected = []
        for name, at, channels, tracks in clips:
            first, last = max(0, start-at), min(FRAMES, start+4093-at)
            if last > first:
                for role, data in tracks.items():
                    expected.append(host.Block(name, role, max(0, at-start), channels,
                                               data[first*channels:last*channels]))
        require(timeline.read(start, 4093) == tuple(expected), "Window mismatch")


def check(lib, root):
    sources = root / "originals"
    sources.mkdir()
    mono = make_pair(lib, sources / "a", 1, False, 37)
    stereo = make_pair(lib, sources / "b", 2, True, ORIGIN)
    a, b = sources / "a/session", sources / "b/session"
    timeline = host.TrackSet(48000)
    timeline.add("A", a, ORIGIN)
    timeline.add("B", b, ORIGIN+FRAMES)
    timeline.add("A-copy", a, ORIGIN+FRAMES+9)
    require(not timeline.read(ORIGIN-1, 1), "Unexpected early audio")
    require(len(timeline.read(ORIGIN+FRAMES, 1)) == 2, "Adjacent boundary")
    require(len(timeline.read(ORIGIN+2*FRAMES, 10)[0].pcm) == 9, "Unexpected tail")
    timeline.move("B", ORIGIN+10000)
    clips = [("A", ORIGIN, 1, mono), ("B", ORIGIN+10000, 2, stereo),
             ("A-copy", ORIGIN+FRAMES+9, 1, mono)]
    before = timeline.placements
    reject(lambda: timeline.add("A", a, 0))
    reject(lambda: timeline.move("B", 2**64-FRAMES))
    reject(lambda: timeline.move("A", True))
    reject(lambda: host.TrackSet(44100).add("wrong-clock", a, 0))
    require(timeline.placements == before, "Invalid edit changed placement")
    compare(timeline, clips)
    require(len(timeline.read(ORIGIN+10000, 1)) == 4, "Missing overlap")
    require(not timeline.read(ORIGIN+2*FRAMES+9, 1), "End must be exclusive")

    cli = [sys.executable, "-B", host.__file__]
    subprocess.run(cli + ["save", str(root/"cli"), "--rate", "48000",
                          "--clip", "A", str(ORIGIN), str(a),
                          "--clip", "B", str(ORIGIN+10000), str(b)], check=True)
    sources.rename(root / "away")
    folder = root / "set"

    def fail(pair, dest, **kwargs):
        if dest.name == "pair-1":
            raise OSError("Second pair failed")
        save_session(pair, dest, **kwargs)

    with patch.object(host, "save_session", fail):
        reject(lambda: timeline.save(folder), OSError)
    require(not folder.exists() and not list(root.glob(".track-set-*")), "Partial set escaped")
    timeline.save(folder)
    reject(lambda: timeline.save(folder), FileExistsError)
    timeline.close()
    moved = root / "移動"
    folder.rename(moved)
    subprocess.run(cli + ["open", str(moved)], check=True)
    live = host.TrackSet.open(moved)
    try:
        require(live.placements == before, "Saved order or metadata changed")
        compare(live, clips)
        index = moved / "set.json"
        raw = index.read_bytes()
        for key, value in (("id", "A"), ("start", -1), ("result_sha256", "0"*64)):
            doc = json.loads(raw)
            doc["clips"][1][key] = value
            index.write_text(json.dumps(doc))
            reject(lambda: host.TrackSet.open(moved))
        index.write_bytes(raw)
        second = moved / "pair-1/residual.wav"
        second.write_bytes(b"damaged")
        reject(lambda: host.TrackSet.open(moved))
        compare(live, clips)
        live.save(root / "recovered")
        recovered = host.TrackSet.open(root / "recovered")
        try:
            compare(recovered, clips)
        finally:
            recovered.close()
    finally:
        live.close()
    print("3 placements, 6 tracks, exact windows, relocation and rollback OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(c.CDLL(str(args.library.resolve())), Path(folder))
