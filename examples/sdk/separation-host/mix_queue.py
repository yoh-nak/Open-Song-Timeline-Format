"""One offline export worker. Only the owning editor thread may publish a result."""
# SPDX-License-Identifier: MIT
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, replace
import os
from pathlib import Path
import tempfile
from threading import Event, Lock, current_thread

from remix import render, RemixCancelled
from track_set import TrackSet, check_range, require


@dataclass(frozen=True)
class JobStatus:
    phase: str
    staged_frames: int
    total_frames: int
    stale: bool


class _Progress:
    """Keep only the latest count, never call editor code from the worker."""

    def __init__(self, frames):
        self.stop = Event()
        self.lock = Lock()
        self.snapshot = JobStatus("queued", 0, frames, False)

    def report(self, done, total):
        with self.lock:
            self.snapshot = JobStatus("rendering", done, total, False)
        return self.stop.is_set()


def _run(folder, clips, controls, rate, stage, start, frames, progress):
    if progress.stop.is_set():
        raise RemixCancelled("Cancelled before opening")
    with progress.lock:
        progress.snapshot = replace(progress.snapshot, phase="preparing")
    def checkpoint():
        if progress.stop.is_set():
            raise RemixCancelled("Cancelled during input verification")

    source = TrackSet.open(folder, checkpoint=checkpoint)
    try:
        # Open independent file handles. Only positions and controls may differ.
        require(source.rate == rate and len(source.placements) == len(clips), "Changed set")
        for saved, live in zip(source.placements, clips):
            checkpoint()
            require(replace(saved, start=live.start) == live, "Changed clip binding")
            source.move(live.clip_id, live.start)
        source.edit_controls(controls)
        checkpoint()
        return render(source, stage, start, frames, progress=progress.report)
    finally:
        source.close()


@dataclass(frozen=True, eq=False)
class Job:
    destination: Path


class MixQueue:
    """Serialize submit/status/cancel/finish/close on the creating thread."""

    def __init__(self, timeline, folder):
        self._owner = current_thread()
        self._timeline = timeline
        self._folder = Path(folder).resolve()
        self._pool = ThreadPoolExecutor(max_workers=1, thread_name_prefix="remix")
        self._jobs = {}

    def _check(self):
        require(current_thread() is self._owner and self._pool is not None,
                "Wrong thread or closed queue")

    def submit(self, destination, start, frames):
        self._check()
        check_range(start, frames)
        require(len(self._jobs) < 8, "Finish pending jobs first")
        path = Path(destination)
        path = path.parent.resolve() / path.name
        if os.path.lexists(path):
            raise FileExistsError(path)
        require(all(j.destination != path for j in self._jobs), "Destination already pending")
        host = self._timeline
        clips = host.placements
        require(clips, "Empty set")
        controls = {(c.clip_id, role): vars(host.control(c.clip_id, role)).copy()
                    for c in clips for role in c.roles}
        temp = tempfile.TemporaryDirectory(dir=path.parent, prefix=".mix-job-")
        progress = _Progress(frames)
        try:
            future = self._pool.submit(_run, self._folder, clips, controls, host.rate,
                                       Path(temp.name)/"pending.wav", start, frames, progress)
        except BaseException:
            temp.cleanup()
            raise
        job = Job(path)
        self._jobs[job] = (host.revision, temp, progress, future)
        return job

    def status(self, job):
        """Inspect a job without waiting for completion, consuming it or publishing."""
        self._check()
        revision, _, progress, future = self._jobs[job]
        with progress.lock:
            snapshot = progress.snapshot
            phase = snapshot.phase
            if progress.stop.is_set():
                phase = "cancelled" if future.done() else "cancelling"
            elif future.done():
                phase = "failed" if future.exception() is not None else "ready"
        return replace(snapshot, phase=phase, stale=self._timeline.revision != revision)

    def cancel(self, job):
        self._check()
        _, _, progress, future = self._jobs[job]
        progress.stop.set()
        future.cancel()

    def finish(self, job):
        """Poll on the editor thread. Consume a completed job exactly once."""
        self._check()
        revision, temp, progress, future = self._jobs[job]
        if not future.done():
            return "pending"
        del self._jobs[job]
        try:
            if progress.stop.is_set():
                return "cancelled"
            future.result()
            if self._timeline.revision != revision:
                return "stale"
            os.link(Path(temp.name)/"pending.wav", job.destination)
            return "published"
        finally:
            temp.cleanup()

    def close(self):
        if self._pool is None:
            return
        self._check()
        for job in self._jobs:
            self.cancel(job)
        self._pool.shutdown(wait=True)
        self._pool = None
        while self._jobs:
            _, (_, temp, _, _) = self._jobs.popitem()
            temp.cleanup()
