"""Exercise the asynchronous host with deterministic worker barriers."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
import tempfile
from threading import Event, current_thread
import time
from unittest.mock import patch

from check_track_set import make_pair, reject, ORIGIN, FRAMES
import mix_queue
from remix import render
from track_set import TrackSet, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    folder = root/"set"
    output = root/"mix.wav"
    frames = FRAMES+79
    queue = mix_queue.MixQueue(host, folder)
    owner = current_thread()
    started, release = Event(), Event()

    def blocked(*args, **kwargs):
        require(current_thread() is not owner, "Ran on editor")
        started.set()
        require(release.wait(30), "Worker barrier timed out")
        return render(*args, **kwargs)

    def submit(path=output):
        return queue.submit(path, ORIGIN, frames)

    def finish(job):
        deadline = time.monotonic()+60
        while (state := queue.finish(job)) == "pending":
            require(time.monotonic() < deadline, "Worker timeout")
            time.sleep(0.005)
        return state

    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add("B", root/"b/session", ORIGIN+79)
        host.save(folder)
        with patch.object(mix_queue, "render", blocked):
            first = submit()
            require(started.wait(30), "Worker failed to start")
            require(queue.finish(first) == "pending" and not output.exists(), "Early publish")
            require(queue.finish_result(first) == mix_queue.JobResult("pending"), "Consumed pending job")
            reject(submit)
            second = submit(root/"queued.wav")
            queue.cancel(second)
            require(finish(second) == "cancelled", "Queued cancellation")
            host.set_control("A", "harmonic", gain=0.5)
            host.undo_controls()
            release.set()
            require(finish(first) == "stale" and not output.exists(), "Edit/undo escaped check")

        started.clear()
        release.clear()
        with patch.object(mix_queue, "render", blocked):
            active = submit()
            require(started.wait(30), "Worker failed to restart")
            reject(lambda: queue.cancel(first), KeyError)
            queue.cancel(active)
            release.set()
            require(finish(active) == "cancelled" and not output.exists(), "Active cancel")

        stale = submit()
        host.move("B", ORIGIN+11)
        require(finish(stale) == "stale" and not output.exists(), "Move escaped check")
        host.set_control("B", "residual", muted=True)
        render(host, root/"expected.wav", ORIGIN, frames)
        job = submit()
        host.move("B", ORIGIN+11)
        host.set_control("B", "residual", muted=True)
        require(finish(job) == "published" and
                output.read_bytes() == (root/"expected.wav").read_bytes(), "Snapshot mismatch")
        reject(lambda: queue.finish(job), KeyError)
        race = submit(root/"race.wav")
        race.destination.write_bytes(b"other")
        reject(lambda: finish(race), FileExistsError)
        require(race.destination.read_bytes() == b"other", "External file replaced")
        with patch.object(mix_queue, "render", side_effect=OSError("write failure")):
            failed = submit(root/"error.wav")
            reject(lambda: finish(failed), OSError)
            require(not failed.destination.exists(), "Published failed job")
        host.add("extra", root/"a/session", ORIGIN)
        mismatch = submit(root/"mismatch.wav")
        reject(lambda: finish(mismatch))
        require(not mismatch.destination.exists(), "Wrong source set")
        submit(root/"shutdown.wav")
    finally:
        release.set()
        queue.close()
        host.close()
    require(not list(root.glob(".mix-job-*")) and not (root/"shutdown.wav").exists()
            and not (root/"queued.wav").exists(), "Queue cleanup")
    print(frames, "exact frames, stale edits, queued/active cancellation, failure and cleanup OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
