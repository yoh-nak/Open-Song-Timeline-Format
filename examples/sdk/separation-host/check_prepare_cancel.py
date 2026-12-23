"""Cancel actual snapshot verification at controlled boundaries in the second pair."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
from pathlib import Path
import os
import tempfile
from threading import Event
import time
from unittest.mock import patch

from check_track_set import make_pair, ORIGIN, FRAMES
from mix_queue import MixQueue
from remix import render
import track_import
from track_set import TrackSet, require


def finish(queue, job):
    deadline = time.monotonic()+60
    while (state := queue.finish(job)) == "pending":
        require(time.monotonic() < deadline, "Worker timeout")
        time.sleep(0.005)
    return state


def interrupt(queue, dest, stage):
    reached, resume = Event(), Event()
    opened = []
    temporary = tempfile.TemporaryFile
    digest = track_import.digest
    samples = track_import.samples
    stereo_reads = 0
    checkpoints = 0

    def allocate(*args, **kwargs):
        stream = temporary(*args, **kwargs)
        opened.append(stream)
        return stream

    def pause():
        reached.set()
        require(resume.wait(60), "Editor timeout")

    def observe(path, copy=None, *, checkpoint):
        def boundary():
            nonlocal checkpoints
            checkpoints += 1
            if checkpoints == 2:
                pause()
            checkpoint()

        target = path.parent.name == "pair-1" and (
            (stage == "source" and path.name == "source.wav" and copy is not None)
            or (stage == "output" and path.name == "residual.wav")
            or (stage == "recheck" and path.name == "source.wav" and copy is None))
        return digest(path, copy, checkpoint=boundary if target else checkpoint)

    def read(reader, count):
        nonlocal stereo_reads
        result = samples(reader, count)
        if stage == "reconstruction" and reader.getnchannels() == 2:
            stereo_reads += 1
            if stereo_reads == 3:
                pause()
        return result

    with patch.object(tempfile, "TemporaryFile", allocate), patch.object(
            track_import, "digest", observe), patch.object(track_import, "samples", read), patch(
            "mix_queue.render", side_effect=AssertionError("Reached render")) as renderer:
        job = queue.submit(dest, ORIGIN, FRAMES+79)
        try:
            require(reached.wait(60), "Checkpoint missing: " + stage)
            status = queue.status(job)
            require(status.phase == "preparing" and status.staged_frames == 0, "Wrong phase")
            queue.cancel(job)
            require(queue.status(job).phase == "cancelling", "Missing stop request")
        finally:
            resume.set()
        require(finish(queue, job) == "cancelled" and not renderer.called, "Rendered after cancel")
    require((stereo_reads == 3 if stage == "reconstruction" else checkpoints == 2),
            "Read beyond cancellation boundary")
    require(len(opened) >= 4 and all(stream.closed for stream in opened), "Snapshot leak")
    require(not dest.exists() and not list(dest.parent.glob(".mix-job-*")), "Staging leak")


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    folder, dest = root/"set", root/"result.wav"
    queue = MixQueue(host, folder)
    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add("B", root/"b/session", ORIGIN+79)
        host.save(folder)
        host.set_control("B", "residual", gain=0.25)
        render(host, root/"reference.wav", ORIGIN, FRAMES+79)
        for stage in ("source", "output", "reconstruction", "recheck"):
            interrupt(queue, dest, stage)
        job = queue.submit(dest, ORIGIN, FRAMES+79)
        require(finish(queue, job) == "published" and
                dest.read_bytes() == (root/"reference.wav").read_bytes(), "Retry mismatch")
    finally:
        queue.close()
        host.close()
    print("Four preparation cancellations, closed snapshots, exact retry", FRAMES+79, "frames")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
