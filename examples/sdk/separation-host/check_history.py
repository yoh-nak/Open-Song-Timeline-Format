"""Exercise grouped mix history with installed HPSS and guided separation."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
import tempfile

from check_track_set import make_pair, reject, ORIGIN, FRAMES
from remix import render
from track_set import TrackSet, Control, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    a = ("A", "harmonic")
    b = ("B", "residual")
    c = ("B", "pitched-target")

    def wav(name):
        path = root/(name+".wav")
        render(host, path, ORIGIN, FRAMES+79)
        return path.read_bytes()

    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add("B", root/"b/session", ORIGIN+79)
        dry = wav("dry")
        edits = {a: {"gain": 0.25}, b: {"muted": True, "gain": 0.4}, c: {"gain": 0.5}}
        require(host.edit_controls(edits), "No edit")
        wet = wav("wet")
        require(wet != dry, "No audible change in samples")
        edits[a]["gain"] = 1
        require(host.undo_controls() and not host.undo_controls(), "Expected one undo")
        require(wav("undo") == dry, "Undo samples")
        for key, value in ((b, {"gain": -1}), (b, {"muted": 0}), (b, {"pan": 1}),
                           (("B", "harmonic"), {"gain": 1})):
            reject(lambda: host.edit_controls({a: {"gain": 0}, key: value}))
            require(host.control(*a) == Control() and not host.undo_controls(), "Partial edit")
        require(not host.edit_controls({a: {"gain": 1}}), "No-op changed history")
        require(host.redo_controls() and not host.redo_controls(), "Expected one redo")
        require(wav("redo") == wet and host.control(*b) == Control(0.4, True), "Redo state")
        host.save(root/"saved")
        reopened = TrackSet.open(root/"saved")
        try:
            require(not reopened.undo_controls() and not reopened.redo_controls(), "Saved history")
            require(reopened.control(*a) == Control(0.25), "Lost saved gain")
        finally:
            reopened.close()
        host.move("B", ORIGIN+17)
        host.set_control(*a, gain=2)
        require(host.undo_controls() and host.control(*a) == Control(0.25), "Single edit")
        require(host.undo_controls() and host.control(*b) == Control(), "Group edit")
        require(host.placements[1].start == ORIGIN+17, "Undo moved audio")
        require(host.redo_controls(), "Missing redo")
        host.set_control(*b, muted=False)
        require(not host.redo_controls() and host.control(*b) == Control(0.4), "Branch")
        for i in range(130):
            host.set_control(*a, gain=i+1)
        require(all(host.undo_controls() for _ in range(128)) and not host.undo_controls()
                and host.control(*a) == Control(2), "Undo limit")
        require(all(host.redo_controls() for _ in range(128)) and not host.redo_controls()
                and host.control(*a) == Control(130), "Redo limit")
    finally:
        host.close()
    require(not host.undo_controls() and not host.redo_controls(), "History after close")
    print(FRAMES+79, "frames, exact undo and redo WAVs, rollback, branch and 128 steps OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
