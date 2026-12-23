"""Check cancellation, retry and staged frame counts against installed separation."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import filecmp
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch

from check_track_set import make_pair, reject, ORIGIN, FRAMES
import remix
from track_set import TrackSet, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    out = root/"mix.wav"
    block = 4093
    length = FRAMES+79
    points = list(range(0, length, block)) + [length]

    def clean():
        require(not out.exists() and not list(root.glob(".remix-*")), "Leaked output")

    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add("B", root/"b/session", ORIGIN+79)
        host.set_control("A", "harmonic", gain=0.25)
        host.save(root/"set")
        reference = root/"expected.wav"
        peak = remix.render(host, reference, ORIGIN, length)
        for stop in (0, 2, len(points)-1):
            calls = []

            def cancel(done, total):
                require(not out.exists() and total == length, "Premature publish or bad total")
                calls.append(done)
                return done == points[stop]

            with patch.object(host, "read", wraps=host.read) as reads:
                reject(lambda: remix.render(host, out, ORIGIN, length, progress=cancel),
                       remix.RemixCancelled)
                require(reads.call_count == stop and calls == points[:stop+1], "Late cancel")
            clean()

        def fail(done, total):
            if done:
                raise RuntimeError("Host stopped")

        reject(lambda: remix.render(host, out, ORIGIN, length, progress=fail), RuntimeError)
        clean()
        calls = []
        actual = remix.render(host, out, ORIGIN, length, progress=lambda n, t: calls.append((n, t)))
        require(calls == [(n, length) for n in points] and actual == peak
                and filecmp.cmp(reference, out, shallow=False), "Retry mismatch")
        require(host.undo_controls() and host.redo_controls(), "History lost")

        cli_out = root/"cli.wav"
        marker = root/"stop"
        marker.touch()
        cli = [sys.executable, "-B", remix.__file__, str(root/"set"), str(cli_out),
               str(ORIGIN), str(length), "--progress"]
        stopped = subprocess.run(cli+["--cancel-file", str(marker)], capture_output=True, text=True)
        require(stopped.returncode == 130 and not cli_out.exists() and marker.exists()
                and stopped.stderr.splitlines() == [f"0/{length}", "Remix cancelled"], "CLI cancel")
        ok = subprocess.run(cli, capture_output=True, text=True, check=True)
        require(ok.stderr.splitlines() == [f"{n}/{length}" for n in points]
                and filecmp.cmp(reference, cli_out, shallow=False), "CLI retry")

        # Keep real separated audio under the playhead for the full minute.
        minute = 60*host.rate
        for i in range(1, (minute+FRAMES-1)//FRAMES):
            host.add(str(i), root/"a/session", ORIGIN+i*FRAMES)
        large = root/"minute.wav"
        counts = []
        remix.render(host, large, ORIGIN, minute, block=32749,
                     progress=lambda n, t: counts.append((n, t)))
        require(counts == [(n, minute) for n in range(0, minute, 32749)] + [(minute, minute)]
                and large.stat().st_size == 58 + minute*8, "Long export mismatch")
        print(length, "frames, start/middle/end cancel, callback failure, exact API/CLI retry,",
              minute, "frames in", len(counts)-1, "blocks OK")
    finally:
        host.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
