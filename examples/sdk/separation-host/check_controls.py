"""Check saved controls against explicit mixes from an unchanged /1 set."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from check_track_set import make_pair, reject, ORIGIN, FRAMES
from remix import render
import track_set as host
from track_set import TrackSet, Control, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    old, edited, moved = (root/name for name in ("old", "edited", "moved"))
    original = TrackSet(48000)
    try:
        for name, at in (("A", ORIGIN), ("B", ORIGIN+29)):
            original.add(name, root/"a/session", at)
        original.save(old)
        require(json.loads((old/"set.json").read_bytes())["format"] == host.FORMAT, "Legacy format")
        cli = [sys.executable, "-B", host.__file__, "edit"]
        subprocess.run(cli + [str(old), str(edited), "--gain", "A", "harmonic", "0.25",
                              "--mute", "A", "harmonic", "--gain", "B", "percussive", "0.5"],
                       check=True)
        live = TrackSet.open(edited)
        try:
            require(live.control("A", "harmonic") == Control(0.25, True), "Lost muted gain")
            require(live.control("B", "harmonic") == Control(), "Leaked control")
            for gain in (True, -1, float("inf"), float("nan"), None):
                reject(lambda: live.set_control("A", "harmonic", gain=gain, muted=False))
            reject(lambda: live.set_control("A", "harmonic", muted=1))
            reject(lambda: live.set_control("A", "residual", muted=True))
            require(live.control("A", "harmonic") == Control(0.25, True), "Partial edit")
            for timeline in (original, live):
                timeline.move("A", ORIGIN+83)
            require(original.read(ORIGIN, 512) == live.read(ORIGIN, 512), "Changed raw tracks")
            live.save(moved)
            reject(lambda: live.save(moved), FileExistsError)
        finally:
            live.close()
        moved = moved.rename(root/"relocated")
        subprocess.run(cli + [str(moved), str(root/"on"), "--unmute", "A", "harmonic"], check=True)
        for folder, gain in ((moved, 0), (root/"on", 0.25)):
            live = TrackSet.open(folder)
            try:
                expected = root/(folder.name+"-expected.wav")
                actual = root/(folder.name+".wav")
                levels = [("A", "harmonic", gain), ("B", "percussive", 0.5)]
                render(original, expected, ORIGIN, FRAMES+83, levels)
                render(live, actual, ORIGIN, FRAMES+83)
                require(actual.read_bytes() == expected.read_bytes(), "Wrong restored mix")
                if gain == 0:
                    render(live, root/"muted.wav", ORIGIN, FRAMES+83, [("A", "harmonic", 2)])
                    require((root/"muted.wav").read_bytes() == actual.read_bytes(), "Mute bypassed")
                render(live, root/(folder.name+"-override.wav"), ORIGIN, 1000,
                       [("B", "percussive", 0)])
                require(live.control("B", "percussive") == Control(0.5), "Override persisted")
            finally:
                live.close()
        require((root/"relocated.wav").read_bytes() != (root/"on.wav").read_bytes(), "Mute ignored")
        path = moved/"set.json"
        raw = path.read_bytes()
        for bad in ({}, {"gain": True, "muted": False}, {"gain": 1, "muted": 1},
                    {"gain": -1, "muted": False}, {"gain": float("nan"), "muted": False}, None):
            doc = json.loads(raw)
            controls = doc["clips"][1]["controls"]
            if bad is None:
                del controls["harmonic"]
            else:
                controls["harmonic"] = bad
            path.write_text(json.dumps(doc), encoding="utf8")
            reject(lambda: TrackSet.open(moved))
        path.write_bytes(raw)
        require(original.control("B", "percussive") == Control(), "Source changed")
        print(FRAMES+83, "frames, legacy import, move, mute, unmute and rejection OK")
    finally:
        original.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
