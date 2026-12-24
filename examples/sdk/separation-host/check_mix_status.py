"""Check non-consuming editor polls against controlled worker checkpoints."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
from queue import Queue
import tempfile
import time
from unittest.mock import patch

from check_track_set import make_pair, reject, ORIGIN, FRAMES
from mix_queue import JobStatus, MixQueue
from remix import render
from track_set import TrackSet, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    host = TrackSet(48000)
    folder = root/"set"
    length = host.rate*60
    checkpoints, resume = Queue(), Queue()
    queue = MixQueue(host, folder)

    def pause(frame):
        checkpoints.put(frame)
        resume.get(timeout=60)

    def controlled(*args, progress, **kwargs):
        pause(-1)

        def report(done, total):
            cancel = progress(done, total)
            if done in (0, 4093, total):
                pause(done)
            return cancel

        return render(*args, **kwargs, progress=report)

    def wait(job):
        deadline = time.monotonic()+120
        previous = 0
        while True:
            view = queue.status(job)
            require(previous <= view.staged_frames <= view.total_frames, "Nonmonotonic frames")
            previous = view.staged_frames
            if view.phase in ("ready", "failed", "cancelled"):
                return view
            require(time.monotonic() < deadline, "Worker timeout")
            time.sleep(0.005)

    try:
        for i in range(0, length, FRAMES):
            host.add(str(i), root/"a/session", ORIGIN+i)
        host.save(folder)
        clips = len(host.placements)
        with patch("mix_queue.render", controlled):
            job = queue.submit(root/"minute.wav", ORIGIN, length)
            require(checkpoints.get(timeout=120) == -1, "Missing preparation")
            require(queue.status(job) == JobStatus("preparing", 0, length, False, clips, clips),
                    "Preparation")
            other = queue.submit(root/"other.wav", ORIGIN, 17)
            require(queue.status(other) == JobStatus("queued", 0, 17, False, 0, clips), "Queued")
            queue.cancel(other)
            require(queue.status(other).phase == "cancelled" and queue.finish(other) == "cancelled",
                    "Queued cancellation")
            resume.put(True)
            for n in (0, 4093, length):
                require(checkpoints.get(timeout=120) == n, "Missing progress")
                expected = JobStatus("rendering", n, length, False, clips, clips)
                require(queue.status(job) == expected and queue.status(job) == expected,
                        "Wrong or consuming poll")
                require(queue.finish(job) == "pending" and not job.destination.exists(), "Early output")
                resume.put(True)
            require(wait(job) == JobStatus("ready", length, length, False, clips, clips), "Ready")
            require(not job.destination.exists() and queue.finish(job) == "published", "Publication")
            require(job.destination.stat().st_size == 58+length*8, "Wrong length")
            reject(lambda: queue.status(job), KeyError)

            active = queue.submit(root/"active.wav", ORIGIN, 9000)
            require(checkpoints.get(timeout=120) == -1, "No preparation")
            queue.cancel(active)
            require(queue.status(active).phase == "cancelling", "Cancellation not requested")
            resume.put(True)
            require(checkpoints.get(timeout=120) == 0, "No initial callback")
            resume.put(True)
            require(wait(active).phase == "cancelled" and queue.finish(active) == "cancelled",
                    "Active cancellation")
        stale = queue.submit(root/"stale.wav", ORIGIN, 17)
        ready = wait(stale)
        host.move("0", ORIGIN+1)
        require(not ready.stale and queue.status(stale) == JobStatus("ready", 17, 17, True, clips, clips),
                "Snapshot or stale flag")
        require(queue.finish(stale) == "stale" and not stale.destination.exists(), "Stale output")
        with patch("mix_queue.render", side_effect=OSError("disk")):
            failed = queue.submit(root/"failed.wav", ORIGIN, 17)
            require(wait(failed).phase == "failed" and queue.status(failed).phase == "failed",
                    "Failure lost")
            reject(lambda: queue.finish(failed), OSError)
    finally:
        for _ in range(5):
            resume.put(True)
        queue.close()
        host.close()
    require(not list(root.glob(".mix-job-*")), "Job storage leaked")
    print(length, "frames, seven phases, monotonic polls, stale and finish OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
