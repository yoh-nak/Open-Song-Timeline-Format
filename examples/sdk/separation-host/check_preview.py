"""Compare bounded previews with a published mix and test ticket lifetime."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import os
from pathlib import Path
import struct
import tempfile
from threading import Event
from unittest.mock import patch

from check_prepare_cancel import terminal
from check_track_set import make_pair, reject, ORIGIN, FRAMES
from mix_queue import MixQueue, JobFailure
from remix import render
from track_set import TrackSet, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    folder = root/"set"
    queue = MixQueue(host, folder)
    start, total = ORIGIN-13, FRAMES+103
    entered, resume = Event(), Event()

    def submit(name):
        return queue.submit(root/(name+".wav"), start, total)

    def blocked(*args, **kwargs):
        entered.set()
        require(resume.wait(60), "Editor timeout")
        return render(*args, **kwargs)

    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add("B", root/"b/session", ORIGIN+79)
        host.save(folder)
        host.set_control("A", "percussive", muted=True)
        host.set_control("B", "residual", gain=8)
        with patch("mix_queue.render", blocked):
            job = submit("mix")
            require(entered.wait(60), "Worker did not start")
            waiting = submit("waiting")
            for ticket in (job, waiting):
                reject(lambda: queue.preview(ticket, 0, 1))
            queue.cancel(waiting)
            reject(lambda: queue.preview(waiting, 0, 1))
            require(queue.finish(waiting) == "cancelled", "Cancellation lost")
            resume.set()
            terminal(queue, job)
        for pos, n in ((-1, 1), (0, 0), (True, 1), (0, 65537), (total, 1), (total-1, 2)):
            reject(lambda: queue.preview(job, pos, n))
        before = queue.queue_status()
        head = queue.preview(job, 0, 65536)
        tail = queue.preview(job, 65536, total-65536)
        cross = queue.preview(job, 4090, 17)
        require(head.start == start and tail.start == start+65536 and head.rate == 48000
                and head.frames+tail.frames == total and cross.pcm == head.pcm[8180:8214],
                "Frame mapping or seek")
        require(head.peak == max(map(abs, head.pcm)) > 1 and not any(head.pcm[:26])
                and not any(tail.pcm[-22:]), "Peak or silence")
        require(queue.preview(job, total-1, 1).pcm == tail.pcm[-2:] and not job.destination.exists()
                and queue.queue_status() == before, "Preview consumed or published")
        require(queue.finish(job) == "published", "Publish failed")
        reject(lambda: queue.preview(job, 0, 1), KeyError)
        require(job.destination.read_bytes()[58:] == struct.pack(f"<{total*2}f", *(head.pcm+tail.pcm)),
                "Preview differs from saved WAV")
        drop = submit("drop")
        terminal(queue, drop)
        require(queue.preview(drop, 4090, 17) == cross, "Repeated preview changed")
        require(queue.discard_result(drop).state == "discarded" and not drop.destination.exists(),
                "Discard published")
        stale = submit("stale")
        terminal(queue, stale)
        host.move("B", ORIGIN+80)
        reject(lambda: queue.preview(stale, 0, 1))
        require(queue.finish(stale) == "stale", "Stale output")
        with patch("mix_queue.render", side_effect=OSError("test")):
            failed = submit("failed")
            terminal(queue, failed)
            reject(lambda: queue.preview(failed, 0, 1))
            require(queue.finish_result(failed).state == "failed", "Lost failure")
        changed = submit("changed")
        terminal(queue, changed)
        queue.preview(changed, 0, 1)
        stage = Path(queue._jobs[changed][1].name)/"pending.wav"
        with stage.open("ab") as out:
            out.write(b"x")
        reject(lambda: queue.preview(changed, 0, 1))
        require(queue.finish_result(changed).failure == JobFailure("publish", "invalid", None, None)
                and not changed.destination.exists(), "Changed mix published")
        require(queue.queue_status().available == 8 and not list(root.glob(".mix-job-*")), "Leak")
    finally:
        resume.set()
        queue.close()
        host.close()
    print(total, "stereo frames exact, peak", head.peak, "preview, discard and rejection OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
