"""Exercise persistence against real rc.4 exports and damaged session folders."""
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

from check_wav_host import fixture, FRAMES, GUIDE, ORIGIN
from track_import import Timeline, prepare, require
import track_session as session
from wav_host import digest, export


def reject(action, error=ValueError):
    try:
        action()
    except error:
        return
    raise AssertionError("Unexpected success")


def check(lib, root, channels, guided):
    external = root / "external"
    external.mkdir()
    source, folder = external / "入力.wav", external / "pair"
    fixture(source, channels)
    guide = None
    if guided:
        guide = external / "notes.json"
        guide.write_bytes(json.dumps(GUIDE, indent=3).encode() + b"\r\n")
    meta = export(lib, source, folder, origin=ORIGIN, guide_path=guide, block=4093)
    manifest = folder / "result.json"
    manifest.write_bytes(json.dumps(dict(meta, extra={"keep": True}), indent=3).encode())
    original = {"source.wav": digest(source), "result.json": digest(manifest)}
    if guided:
        original["guide.json"] = digest(guide)
    for output in meta["outputs"]:
        original[output["file"]] = output["sha256"]
    host = Timeline(source, ORIGIN, guide)
    saved = root / "保存"
    reject(lambda: session.save_session(host, saved))
    with prepare(host.begin(), folder) as pair:
        host.commit(pair)
    expected = [track.read(ORIGIN, FRAMES) for track in host.tracks]

    # Remove every external path before saving, including the selected source.
    external.rename(root / "away")
    copy = session.copy_verified

    def fail(stream, path, expected_hash, checkpoint):
        if path.name == meta["outputs"][1]["file"]:
            raise OSError("Simulated second track failure")
        copy(stream, path, expected_hash, checkpoint)

    with patch.object(session, "copy_verified", fail):
        reject(lambda: session.save_session(host, saved), OSError)
    require(not saved.exists() and not list(root.glob(".session-*")), "Partial save")
    session.save_session(host, saved)
    host.close()
    moved = root / "moved"
    saved.rename(moved)
    require({p.name for p in moved.iterdir()} == set(original) | {"session.json"}, "Members")
    for name, sha in original.items():
        require(digest(moved / name) == sha, "Changed " + name)

    restored = session.open_session(moved)
    try:
        reject(lambda: session.save_session(restored, moved), FileExistsError)
        for i, track in enumerate(restored.tracks):
            require((track.role, track.start, track.frames, track.channels, track.rate) ==
                    (meta["outputs"][i]["role"], ORIGIN, FRAMES, channels, 48000), "Placement")
            for offset in range(0, FRAMES, 4093):
                n = min(4093, FRAMES-offset)
                require(track.read(ORIGIN+offset, n) ==
                        expected[i][offset*channels:(offset+n)*channels], "PCM mismatch")
        for name in original:
            path = moved / name
            data = path.read_bytes()
            if name.endswith(".wav"):
                path.write_bytes(data[:-1] + bytes([data[-1] ^ 1]))
            else:
                path.write_bytes(data + b" ")
            reject(lambda: session.open_session(moved))
            path.write_bytes(data)
        idx = moved / "session.json"
        data = idx.read_bytes()
        for key, value in (("origin", ORIGIN+1), ("format", "future/2")):
            fields = json.loads(data)
            fields[key] = value
            idx.write_text(json.dumps(fields))
            reject(lambda: session.open_session(moved))
        idx.write_bytes(data)
        second = moved / meta["outputs"][1]["file"]
        second.rename(root / "missing.wav")
        reject(lambda: session.open_session(moved))
        require(restored.tracks[1].read(ORIGIN, FRAMES) == expected[1], "Live pair changed")
        again = root / "again"
        session.save_session(restored, again)
        require(all(digest(again / name) == sha for name, sha in original.items()), "Resave")
    finally:
        restored.close()

    if channels == 2 and guided:
        cli = [sys.executable, "-B", session.__file__]
        target = root / "cli"
        subprocess.run(cli + ["save", str(again/"source.wav"), str(again), str(target),
                              "--origin", str(ORIGIN), "--guide", str(again/"guide.json")],
                       check=True)
        subprocess.run(cli + ["open", str(target)], check=True)
    print(meta["method"], channels, "exact bytes, samples, relocation, rollback and resave")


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
                check(lib, Path(folder), channels, guided)
