"""Cancel actual snapshot verification at controlled boundaries in the second pair."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
from pathlib import Path
import os
import tempfile
from threading import Event
import time
from unittest.mock import patch

from check_track_set import make_pair, reject, ORIGIN, FRAMES
from mix_queue import JobFailure, MixQueue
from remix import render
import track_import
from track_set import TrackSet, require


def terminal(queue, job):
    deadline = time.monotonic()+60
    while (view := queue.status(job)).phase not in ("ready", "cancelled", "failed"):
        require(time.monotonic() < deadline, "Worker timeout")
        time.sleep(0.005)
    return view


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
            require((status.verified_clips, status.total_clips) == (1, 2), "Partial clip counted")
            queue.cancel(job)
            require(queue.status(job).phase == "cancelling", "Missing stop request")
        finally:
            resume.set()
        result = terminal(queue, job)
        require(result.failure is None, "Cancellation reported as failure")
        require(result.verified_clips == 1 and result.staged_frames == 0, "Lost cancel count")
        require(queue.finish(job) == "cancelled" and not renderer.called, "Rendered after cancel")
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
        index = folder/"set.json"
        original = index.read_bytes()
        for field, value in (("id", "unrelated"), ("result_sha256", "0"*64)):
            doc = json.loads(original)
            doc["clips"][1][field] = value
            index.write_text(json.dumps(doc), encoding="utf8")
            failed = queue.submit(dest, ORIGIN, FRAMES+79)
            view = terminal(queue, failed)
            require(view.phase == "failed" and view.verified_clips == 1
                    and view.total_clips == 2 and view.staged_frames == 0, "Bad binding counted")
            require(view.failure == JobFailure("binding", "invalid", 1, None), "Bad binding location")
            reject(lambda: queue.finish(failed))
            require(not dest.exists(), "Published invalid pair")
        index.write_bytes(original)
        job = queue.submit(dest, ORIGIN, FRAMES+79)
        view = terminal(queue, job)
        require(view.failure is None, "Failure carried into retry")
        require(view.verified_clips == view.total_clips == 2 and view.staged_frames == FRAMES+79,
                "Incomplete retry")
        require(queue.finish(job) == "published" and
                dest.read_bytes() == (root/"reference.wav").read_bytes(), "Retry mismatch")
    finally:
        queue.close()
        host.close()
    print("Four cancellations and two invalid bindings at 1/2, exact retry 2/2", FRAMES+79, "frames")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
