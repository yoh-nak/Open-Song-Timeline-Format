"""Check path-free status reports without changing finish exception behavior."""
# SPDX-License-Identifier: MIT
import argparse
import ctypes
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

from check_prepare_cancel import terminal
from check_track_set import make_pair, reject, ORIGIN, FRAMES
from mix_queue import JobFailure, JobResult, MixQueue
from track_import import Track
from track_set import TrackSet, require


def check(lib, root):
    make_pair(lib, root/"a", 1, False, 37)
    make_pair(lib, root/"b", 2, True, ORIGIN)
    host = TrackSet(48000)
    folder, dest = root/"set", root/"mix.wav"
    queue = MixQueue(host, folder)
    private = str(root/"private-source.wav")

    def failed(stage, code, index=None, role=None, error=ValueError):
        job = queue.submit(dest, ORIGIN, FRAMES+79)
        view = terminal(queue, job)
        require(view.phase == "failed" and view.failure == JobFailure(stage, code, index, role),
                "Incorrect failure classification")
        require(private not in repr(view) and "private-source" not in repr(view)
                and queue.status(job) == view, "Unsafe or unstable status")
        reject(lambda: queue.finish(job), error)
        reject(lambda: queue.status(job), KeyError)
        repeat = queue.submit(dest, ORIGIN, FRAMES+79)
        terminal(queue, repeat)
        require(queue.finish_result(repeat) == JobResult("failed", view.failure),
                "Structured worker error changed")
        reject(lambda: queue.finish_result(repeat), KeyError)
        require(not dest.exists() and not list(root.glob(".mix-job-*")), "Leaked output")

    try:
        host.add("A", root/"a/session", ORIGIN)
        host.add(private, root/"b/session", ORIGIN+79)
        host.set_control("A", "harmonic", gain=0.5)
        host.save(folder)
        path = folder/"set.json"
        original = path.read_bytes()
        path.write_text("{}", encoding="utf8")
        failed("set", "invalid")
        for field, value, stage in (("controls", {}, "controls"), ("id", "wrong", "binding"),
                                    ("start", -1, "clip")):
            doc = json.loads(original)
            doc["clips"][1][field] = value
            path.write_text(json.dumps(doc), encoding="utf8")
            failed(stage, "invalid", 1)
        path.write_bytes(original)
        read = Track.read

        def broken(track, position, count):
            if track.role == "residual":
                raise OSError(5, "private-source error", private)
            return read(track, position, count)

        with patch.object(Track, "read", broken):
            failed("read", "io", 1, "residual", OSError)
        for kind, code in ((PermissionError, "permission"), (FileNotFoundError, "missing"),
                           (OverflowError, "overflow"), (RuntimeError, "unexpected")):
            with patch("mix_queue.render", side_effect=kind(private)):
                failed("render", code, error=kind)
        def ready(path):
            job = queue.submit(path, ORIGIN, FRAMES+79)
            require(terminal(queue, job).phase == "ready", "Expected ready")
            return job

        conflict = root/"private-conflict.wav"
        job = ready(conflict)
        conflict.write_bytes(b"keep")
        collision = JobFailure("publish", "conflict", None, None)
        require(queue.finish_result(job) == JobResult("failed", collision)
                and conflict.read_bytes() == b"keep", "Clobbered existing file")
        for kind, code in ((PermissionError, "permission"), (FileNotFoundError, "missing"),
                           (OSError, "io")):
            job = ready(dest)
            with patch("mix_queue.os.link", side_effect=kind(private)):
                result = queue.finish_result(job)
            require(result == JobResult("failed", JobFailure("publish", code, None, None))
                    and not dest.exists(), "Publication failure")

        cleanup = tempfile.TemporaryDirectory.cleanup

        def cleanup_error(temp):
            cleanup(temp)
            raise PermissionError(private)

        warning = JobFailure("cleanup", "permission", None, None)
        job = ready(dest)
        with patch.object(tempfile.TemporaryDirectory, "cleanup", cleanup_error), patch(
                "mix_queue.os.link", side_effect=FileExistsError(private)):
            require(queue.finish_result(job) == JobResult("failed", collision, warning),
                    "Lost original failure")
        job = ready(dest)
        with patch.object(tempfile.TemporaryDirectory, "cleanup", cleanup_error):
            require(queue.finish_result(job) == JobResult("published", None, warning)
                    and dest.is_file(), "Published file misreported")
        job = ready(root/"cancel.wav")
        queue.cancel(job)
        require(queue.finish_result(job) == JobResult("cancelled"), "Late cancellation")
        job = ready(root/"stale.wav")
        host.move("A", ORIGIN+1)
        require(queue.finish_result(job) == JobResult("stale"), "Stale publication")
        host.move("A", ORIGIN)
        job = queue.submit(root/"retry.wav", ORIGIN, FRAMES+79)
        view = terminal(queue, job)
        require(view.phase == "ready" and view.failure is None, "Retry retained failure")
        require(queue.finish_result(job) == JobResult("published")
                and (root/"retry.wav").read_bytes() == dest.read_bytes(), "Retry failed")
        require(not list(root.glob(".mix-job-*")), "Staging leaked")
    finally:
        queue.close()
        host.close()
    print("Nine failures, path-free snapshots, original exceptions and retry OK")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    with tempfile.TemporaryDirectory() as folder:
        check(ctypes.CDLL(str(args.library.resolve())), Path(folder))
