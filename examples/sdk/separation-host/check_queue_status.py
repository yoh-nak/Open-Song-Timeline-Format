"""Inspect mixed job outcomes without consuming them or exposing destinations."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
import tempfile
from threading import Event
from unittest.mock import patch

from check_prepare_cancel import terminal
from check_track_set import make_pair, reject, ORIGIN, FRAMES
from mix_queue import JobFailure, JobResult, MixQueue, QueueStatus
from remix import render
from track_set import TrackSet, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    host = TrackSet(48000)
    folder = root/"set"
    queue = MixQueue(host, folder)
    started, release = Event(), Event()

    def submit(name):
        return queue.submit(root/(name+".wav"), ORIGIN, FRAMES)

    def blocked(*args, **kwargs):
        started.set()
        require(release.wait(60), "Editor timeout")
        return render(*args, **kwargs)

    try:
        host.add("A", root/"a/session", ORIGIN)
        host.save(folder)
        stale = submit("old")
        terminal(queue, stale)
        require(queue.completed_jobs() == (stale,), "Missing completed job")
        before = queue.queue_status()
        host.set_control("A", "harmonic", gain=0.25)
        require(queue.queue_status().stale == 1 and before.ready == 1, "Late invalidation")
        ready = submit("current")
        terminal(queue, ready)
        with patch("mix_queue.render", side_effect=OSError("private path")):
            failed = submit("failed")
            terminal(queue, failed)
        with patch("mix_queue.render", blocked):
            running = submit("active")
            require(started.wait(60), "Worker did not start")
            queued = submit("waiting")
            cancelled = submit("cancelled")
            queue.cancel(cancelled)
            expected = QueueStatus(8, 1, 1, 1, 1, 1, 1)
            require(queue.queue_status() == queue.queue_status() == expected
                    and expected.completed == 4 and expected.available == 2, "Mixed outcomes")
            listed = queue.completed_jobs()
            require(listed == queue.completed_jobs() == (stale, ready, failed, cancelled),
                    "Incorrect list or consumed ticket")
            for pending in (running, queued):
                require(queue.discard_result(pending) == JobResult("pending"), "Consumed active job")
            require(queue.queue_status() == expected, "Preview changed queue")
            require(not list(root.glob("*.wav")), "Poll published an output")
            queue.cancel(running)
            require(queue.queue_status() == expected, "Cancelling worker lost its slot")
            release.set()
            terminal(queue, queued)
        require(queue.queue_status() == QueueStatus(8, 0, 0, 2, 1, 1, 2), "Worker handoff")
        require(queue.completed_jobs() == (stale, ready, failed, running, queued, cancelled)
                and listed == (stale, ready, failed, cancelled), "Unstable completion order")
        outcomes = [(running, "cancelled"), (stale, "stale"), (failed, "failed"),
                    (ready, "published"), (queued, "published"), (cancelled, "cancelled")]
        for free, (job, state) in enumerate(outcomes, 3):
            result = queue.finish_result(job) if state == "published" else queue.discard_result(job)
            require(result.state == state, "Outcome changed")
            if state == "failed":
                require(result.failure == JobFailure("render", "io", None, None), "Lost failure")
            view = queue.queue_status()
            require(view.available == free and view.completed == 8-free, "Slot accounting")
            require(job not in queue.completed_jobs() and len(queue.completed_jobs()) == view.completed,
                    "Consumed job still listed")
        require(ready.destination.read_bytes() == queued.destination.read_bytes(), "Output mismatch")
        drop = submit("drop")
        keep = submit("keep")
        terminal(queue, keep)
        require(queue.completed_jobs() == (drop, keep), "Missing pair")
        drop.destination.write_bytes(b"other writer")
        with patch("mix_queue.os.link", side_effect=AssertionError("Discard attempted publication")):
            require(queue.discard_result(drop) == JobResult("discarded"), "Discard failed")
        require(drop.destination.read_bytes() == b"other writer", "External file changed")
        reject(lambda: queue.finish_result(drop), KeyError)
        require(queue.completed_jobs() == (keep,) and not keep.destination.exists(), "Lost selection")
        require(queue.finish_result(keep) == JobResult("published") and
                keep.destination.read_bytes() == ready.destination.read_bytes(), "Selected WAV changed")
        require(queue.completed_jobs() == () and queue.queue_status().available == 8
                and not list(root.glob(".mix-job-*")), "Uncollected job or storage")
    finally:
        release.set()
        queue.close()
        host.close()
    print("Six categories, selective discard, conflict preservation and exact WAV OK", FRAMES)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
