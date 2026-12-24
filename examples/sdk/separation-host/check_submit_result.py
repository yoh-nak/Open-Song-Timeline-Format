"""Check editor-side rejection, capacity, recovery and legacy submission."""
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
    make_pair(lib, root/"input", 1, False, 37)
    host = TrackSet(48000)
    folder, dest = root/"set", root/"private-result.wav"
    queue = MixQueue(host, folder)
    entered, release = Event(), Event()
    codes = set()

    def denied(code, path=dest, start=ORIGIN, frames=FRAMES):
        before = set(root.glob(".mix-job-*"))
        result = queue.submit_result(path, start, frames)
        require(result.job is None and result.failure == JobFailure("submit", code, None, None),
                f"Expected {code}, got {result.failure}")
        require("private" not in repr(result) and set(root.glob(".mix-job-*")) == before,
                "Leaked a path or allocated job storage")
        codes.add(code)

    def blocked(*args, **kwargs):
        entered.set()
        require(release.wait(60), "Editor timeout")
        return render(*args, **kwargs)

    try:
        empty = QueueStatus(8, 0, 0, 0, 0, 0, 0)
        require(queue.queue_status() == empty and empty.available == 8, "Initial capacity")
        denied("empty")
        host.add("A", root/"input/session", ORIGIN)
        host.save(folder)
        with patch.object(queue._pool, "submit", side_effect=AssertionError("Unexpected worker")):
            denied("range", frames=0)
            denied("range", start=True)
            denied("range", start=2**64-1)
            denied("riff_limit", frames=(2**32-51)//8+1)
            denied("destination", path=None)
            denied("destination", path="private\0.wav")
            denied("missing", path=root/"missing"/dest.name)
            existing = root/"private-existing.wav"
            existing.write_bytes(b"keep")
            denied("conflict", path=existing)
            reject(lambda: queue.submit(existing, ORIGIN, FRAMES), FileExistsError)
            require(existing.read_bytes() == b"keep", "Existing file overwritten")
            for kind, code in ((PermissionError, "permission"), (OSError, "io")):
                with patch("mix_queue.tempfile.TemporaryDirectory", side_effect=kind(str(dest))):
                    denied(code)
        with patch.object(queue._pool, "submit", side_effect=OSError(str(dest))):
            denied("io")
        with patch("mix_queue.render", blocked):
            first = queue.submit_result(dest, ORIGIN, FRAMES)
            require(first.failure is None and first.job is not None and "private" not in repr(first),
                    "Bad accepted ticket")
            require(entered.wait(60), "No worker")
            denied("duplicate")
            waiting = [queue.submit_result(root/f"queued-{i}.wav", ORIGIN, 1).job for i in range(7)]
            require(all(waiting), "Lost capacity after rejection")
            full = queue.queue_status()
            require(full == QueueStatus(8, 7, 1, 0, 0, 0, 0) and full.available == 0, "Not full")
            denied("queue_full", path=root/"next.wav")
            for job in waiting:
                queue.cancel(job)
            stopped = queue.queue_status()
            require(stopped == QueueStatus(8, 0, 1, 0, 0, 0, 7) and stopped.completed == 7
                    and stopped.available == 0 and full.queued == 7, "Released before collection")
            denied("queue_full", path=root/"next.wav")
            for index, job in enumerate(waiting, 1):
                require(queue.finish_result(job) == JobResult("cancelled"), "Failed to free slot")
                require(queue.queue_status().available == index, "Wrong free slot count")
            next_job = queue.submit_result(root/"next.wav", ORIGIN, FRAMES).job
            require(next_job is not None, "Capacity not recovered")
            release.set()
            for job in (first.job, next_job):
                terminal(queue, job)
                require(queue.finish_result(job) == JobResult("published"), "Failed to publish")
        legacy = queue.submit(root/"legacy.wav", ORIGIN, FRAMES)
        terminal(queue, legacy)
        require(queue.finish(legacy) == "published" and
                legacy.destination.read_bytes() == dest.read_bytes() == next_job.destination.read_bytes(),
                "Legacy output differs")
        require(not list(root.glob(".mix-job-*")), "Temporary directory leaked")
        require(queue.queue_status() == empty, "Legacy job retained")
    finally:
        release.set()
        queue.close()
        host.close()
    reject(lambda: queue.submit_result(dest, ORIGIN, FRAMES))
    reject(queue.queue_status)
    require(len(codes) == 10, "Missing rejection coverage")
    print(len(codes), "rejection codes, eight slots, retry and legacy WAV match", FRAMES, "frames")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
