"""Force a worker handoff during selective cancellation of waiting exports."""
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
from mix_queue import Job, JobResult, MixQueue, QueueStatus
from remix import render
from track_set import TrackSet, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    folder = root/"set"
    queue = MixQueue(host, folder)
    entered, release = [Event(), Event()], [Event(), Event()]
    calls = []

    def submit(name):
        return queue.submit(root/(name+".wav"), ORIGIN, FRAMES+79)

    def blocked(*args, **kwargs):
        i = len(calls)
        calls.append(i)
        if i < 2:
            entered[i].set()
            require(release[i].wait(60), "Editor timeout")
        return render(*args, **kwargs)

    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add("B", root/"b/session", ORIGIN+79)
        host.save(folder)
        host.set_control("B", "residual", gain=0.25)
        reference = root/"reference.wav"
        render(host, reference, ORIGIN, FRAMES+79)
        ready = submit("ready")
        terminal(queue, ready)
        with patch("mix_queue.render", side_effect=OSError("test")):
            failed = submit("failed")
            terminal(queue, failed)
        with patch("mix_queue.render", blocked):
            active = submit("active")
            require(entered[0].wait(60), "Worker did not start")
            handoff, a, keep, b, extra = map(submit, ("next", "a", "keep", "b", "extra"))
            reject(lambda: queue.cancel_queued([a, Job(a.destination)]), KeyError)
            require(queue.cancel_queued([]) == () and queue.queue_status().queued == 5,
                    "Invalid selection changed queue")
            chosen = [b, active, ready, a, b, failed]
            require(queue.cancel_queued(chosen) == (b, a), "Selection or duplicate handling")
            require(queue.cancel_queued(chosen) == (), "Repeated cancellation")
            require(queue.queue_status() == QueueStatus(8, 3, 1, 1, 0, 1, 2), "Wrong counts")
            future = queue._jobs[handoff][-1]
            cancel = future.cancel

            def race():
                release[0].set()
                require(entered[1].wait(60), "No worker handoff")
                return cancel()

            with patch.object(future, "cancel", race):
                require(queue.cancel_queued([handoff, extra]) == (extra,), "Interrupted new worker")
            require(queue.status(keep).phase == "queued", "Unselected ticket affected")
            require(queue.cancel_queued() == (keep,), "Cancel all waiting")
            require(queue.queue_status().available == 0, "Released slots before collection")
            release[1].set()
            terminal(queue, handoff)
        require(len(calls) == 2, "Cancelled export entered render")
        for job in (a, b, keep, extra):
            require(queue.finish_result(job) == JobResult("cancelled")
                    and not job.destination.exists(), "Cancelled WAV published")
        require(queue.finish_result(failed).state == "failed", "Failure masked")
        for job in (ready, active, handoff):
            require(queue.finish(job) == "published" and
                    job.destination.read_bytes() == reference.read_bytes(), "Kept WAV changed")
        require(queue.queue_status().available == 8 and not list(root.glob(".mix-job-*")),
                "Capacity or staging leak")
        reject(lambda: queue.cancel_queued([a]), KeyError)
    finally:
        for gate in release:
            gate.set()
        queue.close()
        host.close()
    print("Four waiting jobs cancelled, ready/active/handoff WAVs exact", FRAMES+79, "frames")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
