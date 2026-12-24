"""One offline export worker. Only the owning editor thread may publish a result."""
# SPDX-License-Identifier: MIT
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field, replace
import os
from pathlib import Path
import tempfile
from threading import Event, Lock, current_thread

from remix import compare_solo, fits_riff, MixPreview, preview_solo, read_mix_window, render, RemixCancelled
from track_set import TrackSet, check_range, require
from wav_host import revision as file_revision

QUEUE_CAPACITY = 8


@dataclass(frozen=True)
class QueueStatus:
    capacity: int
    queued: int
    running: int
    ready: int
    stale: int
    failed: int
    cancelled: int

    @property
    def completed(self):
        return self.ready + self.stale + self.failed + self.cancelled

    @property
    def available(self):
        return self.capacity - self.queued - self.running - self.completed


@dataclass(frozen=True)
class JobFailure:
    stage: str
    code: str
    clip_index: int | None
    role: str | None


@dataclass(frozen=True)
class JobResult:
    state: str
    failure: JobFailure | None = None
    cleanup_failure: JobFailure | None = None


def _failure_code(error):
    # Never copy exception text, paths or values supplied by a saved set.
    for kind, code in ((FileNotFoundError, "missing"), (PermissionError, "permission"),
                       (OSError, "io"), (ValueError, "invalid"), (OverflowError, "overflow")):
        if isinstance(error, kind):
            return code
    return "unexpected"


@dataclass(frozen=True)
class JobStatus:
    phase: str
    staged_frames: int
    total_frames: int
    stale: bool
    verified_clips: int = 0
    total_clips: int = 0
    failure: JobFailure | None = None


class _Progress:
    """Keep only the latest count, never call editor code from the worker."""

    def __init__(self, start, frames, clips):
        self.start = start
        self.stop = Event()
        self.lock = Lock()
        self.snapshot = JobStatus("queued", 0, frames, False, 0, clips)
        self.location = ("set", None, None)

    def locate(self, stage, index=None, role=None):
        # Only the worker writes this tuple. The editor reads it after completion.
        self.location = (stage, index, role)

    def describe(self, error):
        stage, index, role = self.location
        return JobFailure(stage, _failure_code(error), index, role)

    def verified(self, count):
        with self.lock:
            self.snapshot = replace(self.snapshot, verified_clips=count)

    def report(self, done, total):
        with self.lock:
            self.snapshot = replace(self.snapshot, phase="rendering", staged_frames=done)
        return self.stop.is_set()


def _run(folder, clips, controls, rate, stage, start, frames, progress):
    if progress.stop.is_set():
        raise RemixCancelled("Cancelled before opening")
    with progress.lock:
        progress.snapshot = replace(progress.snapshot, phase="preparing")
    def checkpoint():
        if progress.stop.is_set():
            raise RemixCancelled("Cancelled during input verification")

    source = TrackSet.open(folder, checkpoint=checkpoint, expected=(rate, clips),
                           on_verified=progress.verified, on_clip_error=progress.locate)
    try:
        # Open independent file handles. Only positions and controls may differ.
        progress.locate("setup")
        for live in clips:
            checkpoint()
            source.move(live.clip_id, live.start)
        source.edit_controls(controls)
        checkpoint()
        progress.locate("render")
        render(source, stage, start, frames, progress=progress.report)
        return file_revision(stage)
    finally:
        source.close()


@dataclass(frozen=True, eq=False)
class Job:
    destination: Path


@dataclass(frozen=True)
class Submission:
    job: Job | None = field(repr=False)
    failure: JobFailure | None = None


class _Rejected(ValueError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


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
        return self._enqueue(destination, start, frames)

    def submit_result(self, destination, start, frames):
        """Reject invalid requests before scheduling. Queue lifecycle errors still raise."""
        self._check()
        try:
            check_range(start, frames)
        except ValueError:
            return Submission(None, JobFailure("submit", "range", None, None))
        if not fits_riff(self._timeline.rate, frames):
            return Submission(None, JobFailure("submit", "riff_limit", None, None))
        try:
            path = Path(destination)
            if not path.name or path.name == ".." or "\0" in str(path):
                raise _Rejected("destination", "Invalid destination")
            return Submission(self._enqueue(path, start, frames))
        except _Rejected as error:
            code = error.code
        except FileExistsError:
            code = "conflict"
        except (TypeError, ValueError, NotADirectoryError):
            code = "destination"
        except OSError as error:
            code = _failure_code(error)
        return Submission(None, JobFailure("submit", code, None, None))

    def _enqueue(self, destination, start, frames):
        if len(self._jobs) >= QUEUE_CAPACITY:
            raise _Rejected("queue_full", "Finish pending jobs first")
        path = Path(destination)
        path = path.parent.resolve() / path.name
        if os.path.lexists(path):
            raise FileExistsError(path)
        if any(j.destination == path for j in self._jobs):
            raise _Rejected("duplicate", "Destination already pending")
        host = self._timeline
        clips = host.placements
        if not clips:
            raise _Rejected("empty", "Empty set")
        controls = {(c.clip_id, role): vars(host.control(c.clip_id, role)).copy()
                    for c in clips for role in c.roles}
        temp = tempfile.TemporaryDirectory(dir=path.parent, prefix=".mix-job-")
        progress = _Progress(start, frames, len(clips))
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
                error = future.exception()
                phase = "failed" if error is not None else "ready"
                if error is not None:
                    snapshot = replace(snapshot, failure=progress.describe(error))
        return replace(snapshot, phase=phase, stale=self._timeline.revision != revision)

    def _categories(self):
        self._check()

        def category(job):
            view = self.status(job)
            if view.phase == "ready" and view.stale:
                return "stale"
            if view.phase in ("preparing", "rendering", "cancelling"):
                return "running"
            return view.phase

        # Jobs cannot be added or removed during an editor poll. Worker transitions
        # are one-way, so two matching scans exclude a mid-scan worker handoff.
        previous = None
        while True:
            states = tuple(category(job) for job in self._jobs)
            if states == previous:
                return states
            previous = states

    def queue_status(self):
        """Count outstanding jobs without consuming tickets or publishing WAVs."""
        states = self._categories()
        return QueueStatus(QUEUE_CAPACITY, states.count("queued"), states.count("running"),
                           states.count("ready"), states.count("stale"),
                           states.count("failed"), states.count("cancelled"))

    def completed_jobs(self):
        """Return uncollected terminal tickets in submission order, without publishing."""
        states = self._categories()
        return tuple(job for job, state in zip(self._jobs, states)
                     if state in ("ready", "stale", "failed", "cancelled"))

    def _preview_window(self, job, offset, frames):
        view = self.status(job)
        require(view.phase == "ready" and not view.stale, "Preview unavailable")
        check_range(offset, frames)
        require(frames <= 65536 and offset + frames <= view.total_frames, "Invalid preview window")
        return view

    def compare_solo(self, job, clip_id, role, offset, frames, *, pre_fader=False):
        """Compare the selected role with its original on the ready export clock."""
        self._preview_window(job, offset, frames)
        start = self._jobs[job][2].start + offset
        return compare_solo(self._timeline, clip_id, role, start, frames, pre_fader=pre_fader)

    def preview_solo(self, job, clip_id, role, offset, frames, *, pre_fader=False):
        """Use the ready mix clock and the matching editor's isolated track."""
        self._preview_window(job, offset, frames)
        start = self._jobs[job][2].start + offset
        return preview_solo(self._timeline, clip_id, role, start, frames, pre_fader=pre_fader)

    def preview(self, job, offset, frames):
        """Copy an export-relative window without consuming the ready ticket."""
        view = self._preview_window(job, offset, frames)
        _, temp, progress, future = self._jobs[job]
        stage = Path(temp.name)/"pending.wav"
        expected = future.result()
        try:
            require(file_revision(stage) == expected, "Staged mix changed")
            pcm = read_mix_window(stage, self._timeline.rate, view.total_frames, offset, frames)
            require(file_revision(stage) == expected, "Staged mix changed")
        except OSError:
            raise OSError("Cannot read staged mix") from None
        return MixPreview(progress.start + offset, frames, self._timeline.rate, pcm, max(map(abs, pcm)))

    def cancel(self, job):
        self._check()
        _, _, progress, future = self._jobs[job]
        progress.stop.set()
        future.cancel()

    def cancel_queued(self, jobs=None):
        """Cancel only tickets still waiting for the worker. Return newly cancelled tickets."""
        self._check()
        selected = tuple(self._jobs) if jobs is None else tuple(dict.fromkeys(jobs))
        # Validate the whole selection before changing any ticket.
        targets = [(job, self._jobs[job]) for job in selected]
        cancelled = []
        for job, (_, _, progress, future) in targets:
            # Future.cancel arbitrates the race with worker startup. Setting the
            # stop event before winning that race would interrupt a running export.
            if not progress.stop.is_set() and future.cancel():
                progress.stop.set()
                cancelled.append(job)
        return tuple(cancelled)

    def finish(self, job):
        """Poll on the editor thread. Consume a completed job exactly once."""
        return self._finish(job, structured=False).state

    def finish_result(self, job):
        """Consume like finish, returning path-free worker, publication and cleanup errors."""
        return self._finish(job, structured=True)

    def discard_result(self, job):
        """Collect without publishing. Pending jobs continue and retain their tickets."""
        return self._finish(job, structured=True, publish=False)

    def _finish(self, job, *, structured, publish=True):
        self._check()
        revision, temp, progress, future = self._jobs[job]
        if not future.done():
            return JobResult("pending")
        del self._jobs[job]
        publishing = False
        cleanup_failure = None
        try:
            if progress.stop.is_set():
                result = JobResult("cancelled")
            else:
                future.result()
                if self._timeline.revision != revision:
                    result = JobResult("stale")
                elif not publish:
                    result = JobResult("discarded")
                else:
                    publishing = True
                    stage = Path(temp.name)/"pending.wav"
                    require(file_revision(stage) == future.result(), "Staged mix changed")
                    os.link(stage, job.destination)
                    result = JobResult("published")
        except Exception as error:
            if not structured:
                raise
            if publishing:
                code = "conflict" if isinstance(error, FileExistsError) else _failure_code(error)
                failure = JobFailure("publish", code, None, None)
            else:
                failure = progress.describe(error)
            result = JobResult("failed", failure)
        finally:
            try:
                temp.cleanup()
            except Exception as error:
                if not structured:
                    raise
                # A successfully linked WAV remains published even if cleanup fails.
                cleanup_failure = JobFailure("cleanup", _failure_code(error), None, None)
        return replace(result, cleanup_failure=cleanup_failure)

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
