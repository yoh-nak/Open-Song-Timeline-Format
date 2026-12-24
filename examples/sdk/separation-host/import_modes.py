"""Standalone offline reader for separation-host-stereo/1. Python standard library only."""
# SPDX-License-Identifier: MIT
import argparse
import array
from contextlib import ExitStack, contextmanager
from dataclasses import dataclass, field
import hashlib
import json
import math
from pathlib import Path
import re
import struct
import tempfile
import wave


_ROLES = ("harmonic", "percussive")
_FIXED = dict(format="separation-host-stereo/1", capability="harmonic-percussive",
              method="hpss", method_version="2", model=None, model_version=None,
              model_license=None, code_license="MIT", runtime="offline-cpu",
              frame_mapping="identity", channels=["L", "R"], encoding="IEEE_FLOAT32_LE")


def _require(ok, message):
    if not ok:
        raise ValueError(message)


def _unique(items):
    obj = dict(items)
    _require(len(items) == len(obj), "Duplicate JSON member")
    return obj


def _clock(value, frames):
    _require(isinstance(value, str) and re.fullmatch(r"0|[1-9][0-9]{0,19}", value)
             and int(value)+frames < 2**64, "Invalid frame clock")
    return int(value)


def _member(folder, name):
    path = folder/name
    _require(path.is_file() and not path.is_symlink(), "Missing or linked " + name)
    return path


def _manifest(raw):
    doc = json.loads(raw.decode("utf8"), object_pairs_hook=_unique)
    fields = {"mode", "input_sha256", "input_start", "timeline_start", "frames",
              "sample_rate_hz", "pre_fader", "result_sha256", "outputs"}
    _require(isinstance(doc, dict) and set(doc) == fields.union(_FIXED)
             and all(doc[k] == v for k, v in _FIXED.items()) and doc["pre_fader"] is True
             and doc["mode"] in ("linked", "independent"), "Unsupported stereo pair")
    rate, frames = doc["sample_rate_hz"], doc["frames"]
    _require(type(rate) is int and 0 < rate*8 < 2**32 and type(frames) is int
             and frames > 0 and 50+frames*8 < 2**32, "Invalid RIFF dimensions")
    hashes = doc["result_sha256"]
    _require(isinstance(hashes, dict) and set(hashes) == {"S", "L", "R"}
             and all(isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
                     for v in (doc["input_sha256"], *hashes.values())), "Invalid source binding")
    rows = doc["outputs"]
    _require(isinstance(rows, list) and len(rows) == 2, "Expected two outputs")
    for role, row in zip(_ROLES, rows):
        _require(isinstance(row, dict) and set(row) == {"role", "file", "sha256", "peak"}
                 and row["role"] == role and row["file"] == role+".wav"
                 and type(row["peak"]) in (float, int) and 0 <= row["peak"] <= 3.403e38,
                 "Invalid " + role + " output")
    return doc


def _snapshot(path, row, rate, frames, target, checkpoint):
    sha = hashlib.sha256()
    peak = 0.0
    with path.open("rb") as src:
        header = src.read(58)
        _require(len(header) == 58 and
                 struct.unpack("<4sI4s4sIHHIIHHH4sII4sI", header) ==
                 (b"RIFF", 50+8*frames, b"WAVE", b"fmt ", 18, 3, 2, rate, rate*8,
                  8, 32, 0, b"fact", 4, frames, b"data", 8*frames), "Unexpected WAV header")
        sha.update(header)
        for pos in range(0, frames, 65536):
            checkpoint()
            n = min(65536, frames-pos)
            data = src.read(n*8)
            _require(len(data) == n*8, "Truncated WAV")
            pcm = struct.unpack(f"<{2*n}f", data)
            _require(all(map(math.isfinite, pcm)), "Nonfinite PCM")
            peak = max(peak, max(map(abs, pcm)))
            sha.update(data)
            if target.write(data) != len(data):
                raise OSError("Incomplete audio snapshot")
        _require(not src.read(1) and peak == row["peak"] and sha.hexdigest() == row["sha256"],
                 "WAV does not match pair.json")
    target.flush()


@dataclass(frozen=True)
class PairWindow:
    start: int
    frames: int
    harmonic: tuple[float, ...] = field(repr=False)
    percussive: tuple[float, ...] = field(repr=False)


@dataclass
class _Span:
    start: int
    frames: int
    peak: float
    peak_offset: int

    left_frames: int = 0
    right_frames: int = 0
    peak_side: str | None = None

    def report(self, pair):
        row = dict(input_start=str(pair.input_start+self.start),
                   timeline_start=str(pair.timeline_start+self.start),
                   frames=self.frames, peak=self.peak,
                   peak_input_frame=str(pair.input_start+self.peak_offset),
                   peak_timeline_frame=str(pair.timeline_start+self.peak_offset))
        if self.peak_side is not None:
            row.update(left_frames=self.left_frames, right_frames=self.right_frames,
                       peak_side=self.peak_side)
        return row


@dataclass
class _Runs:
    max_spans: int = 0
    excess: int = 0
    spans: list = field(default_factory=list)
    span_count: int = 0
    next_offset: int | None = None
    in_span: bool = False

    def add(self, i, value, limit):
        """Return the current retained run, counting omitted runs across blocks."""
        if value <= limit:
            self.in_span = False
            return None
        self.excess += 1
        if not self.in_span:
            self.in_span = True
            self.span_count += 1
            if self.span_count <= self.max_spans:
                self.spans.append(_Span(i, 0, value, i))
            elif self.next_offset is None:
                self.next_offset = i
        if self.span_count > self.max_spans:
            return None
        current = self.spans[-1]
        current.frames += 1
        if value > current.peak:
            current.peak = value
            current.peak_offset = i
        return current

    def merge(self, left, right, pos, limit):
        # Classify before per-side truncation. Count a simultaneous error once.
        for i, (a, b) in enumerate(zip(left, right, strict=True), pos):
            run = self.add(i, max(a, b), limit)
            if run is not None:
                run.left_frames += a > limit
                run.right_frames += b > limit
                if run.peak_offset == i:
                    run.peak_side = "both" if a == b else ("left" if a > b else "right")

    def summary(self, pair):
        return dict(over_limit=self.excess, span_count=self.span_count,
                    spans=[s.report(pair) for s in self.spans],
                    next_timeline_start=None if self.next_offset is None else
                    str(pair.timeline_start+self.next_offset))


@dataclass
class _Error(_Runs):
    peak: float = 0.0
    offset: int = 0
    norm: float = 0.0

    def update(self, errors, pos, limit):
        peak = max(errors)
        if peak > self.peak:
            self.peak = peak
            self.offset = pos + errors.index(peak)
        self.norm = math.hypot(self.norm, *errors)
        if limit is None:
            return
        if not self.max_spans:
            self.excess += sum(x > limit for x in errors)
            return
        for i, value in enumerate(errors, pos):
            self.add(i, value, limit)

    def report(self, pair, limit, count):
        row = dict(peak=self.peak, rms=self.norm/math.sqrt(count),
                   peak_input_frame=str(pair.input_start+self.offset),
                   peak_timeline_frame=str(pair.timeline_start+self.offset),
                   over_limit=None if limit is None else self.excess)
        if self.max_spans:
            row.update(self.summary(pair))
        return row


@dataclass(frozen=True)
class StereoPair:
    mode: str
    rate: int
    frames: int
    input_start: int
    timeline_start: int
    manifest_sha256: str
    _files: tuple = field(repr=False)
    _stack: ExitStack = field(repr=False)
    input_sha256: str = ""

    @classmethod
    def open(cls, folder, *, expected_sha256=None, checkpoint=lambda: None):
        """Pin an optional externally supplied pair.json digest, then verify both WAVs."""
        checkpoint()
        folder = Path(folder)
        with _member(folder, "pair.json").open("rb") as stream:
            raw = stream.read(65537)
        _require(len(raw) <= 65536, "Oversized manifest")
        sha = hashlib.sha256(raw).hexdigest()
        _require(expected_sha256 is None or expected_sha256 == sha, "Changed pair.json")
        doc = _manifest(raw)
        rate, frames = doc["sample_rate_hz"], doc["frames"]
        origin = _clock(doc["input_start"], frames)
        placement = _clock(doc["timeline_start"], frames)
        with ExitStack() as stack:
            files = []
            for row in doc["outputs"]:
                target = stack.enter_context(tempfile.TemporaryFile())
                _snapshot(_member(folder, row["file"]), row, rate, frames, target, checkpoint)
                files.append(target)
            checkpoint()
            return cls(doc["mode"], rate, frames, origin, placement, sha, tuple(files),
                       stack.pop_all(), doc["input_sha256"])

    def read(self, start, frames):
        """Return both interleaved stereo tracks on the absolute timeline, padded with silence."""
        _require(not self._files[0].closed, "Closed stereo pair")
        _require(type(start) is int and type(frames) is int and 1 <= frames <= 65536
                 and 0 <= start <= 2**64-1-frames, "Invalid read window")
        lo = max(start, self.timeline_start)
        hi = min(start+frames, self.timeline_start+self.frames)

        def read_track(stream):
            if hi <= lo:
                return (0.0,)*(2*frames)
            stream.seek(8*(lo-self.timeline_start))
            data = stream.read(8*(hi-lo))
            if len(data) != 8*(hi-lo):
                raise OSError("Short snapshot read")
            return ((0.0,)*(2*(lo-start)) + struct.unpack(f"<{2*(hi-lo)}f", data)
                    + (0.0,)*(2*(start+frames-hi)))

        return PairWindow(start, frames, *(read_track(stream) for stream in self._files))

    def _selection(self, start, frames, block, limit, max_spans, max_regions):
        _require(type(block) is int and 1 <= block <= 65536, "Invalid measurement block")
        _require(limit is None or (type(limit) in (int, float) and 0 <= limit < math.inf),
                 "Expected nonnegative finite absolute error limit")
        _require(type(max_spans) is int and 0 <= max_spans <= 4096
                 and (not max_spans or limit is not None), "Expected 0..4096 spans and a limit")
        _require(type(max_regions) is int and 0 <= max_regions <= 4096
                 and (not max_regions or limit is not None), "Expected 0..4096 regions and a limit")
        selected = start is not None or frames is not None
        if not selected:
            start, frames = self.timeline_start, self.frames
        _require(type(start) is int and type(frames) is int and frames > 0
                 and 0 <= start <= 2**64-1-frames, "Invalid timeline selection")
        lo = max(0, start-self.timeline_start)
        hi = min(self.frames, start+frames-self.timeline_start)
        _require(lo < hi, "No original frames in selection")
        return lo, hi, selected

    def measure_reconstruction(self, source, *, start=None, frames=None, block=65536,
                               limit=None, max_spans=0, max_regions=0, checkpoint=lambda: None):
        """Compare the whole clip or the overlap with an absolute timeline selection."""
        bounds = self._selection(start, frames, block, limit, max_spans, max_regions)
        with self.open_reference(source, checkpoint=checkpoint) as reference:
            return reference._measure(bounds, block, limit, max_spans, max_regions, checkpoint)

    @contextmanager
    def open_reference(self, source, *, checkpoint=lambda: None):
        """Verify one original WAV once and reuse its private copy for serial measurements."""
        _require(not self._files[0].closed, "Closed stereo pair")
        # Decode only the bytes that were hashed, even if the path is later replaced.
        checkpoint()
        with tempfile.TemporaryFile() as snapshot:
            sha = hashlib.sha256()
            with Path(source).open("rb") as original:
                while data := original.read(65536):
                    checkpoint()
                    sha.update(data)
                    if snapshot.write(data) != len(data):
                        raise OSError("Incomplete source snapshot")
            _require(sha.hexdigest() == self.input_sha256, "Original WAV digest mismatch")
            snapshot.seek(0)
            with wave.open(snapshot, "rb") as wav:
                _require(wav.getparams()[:4] == (2, 2, self.rate, self.frames),
                         "Original WAV format or length mismatch")
                yield Reference(self, wav, snapshot)

    def close(self):
        self._stack.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


@dataclass(frozen=True)
class Reference:
    """Valid only inside StereoPair.open_reference on the same host thread."""
    pair: StereoPair
    _wav: wave.Wave_read = field(repr=False)
    _snapshot: object = field(repr=False)

    def measure(self, start=None, frames=None, *, block=65536, limit=None, max_spans=0, max_regions=0,
                checkpoint=lambda: None):
        pair = self.pair
        _require(not self._snapshot.closed and not pair._files[0].closed, "Closed reference")
        bounds = pair._selection(start, frames, block, limit, max_spans, max_regions)
        return self._measure(bounds, block, limit, max_spans, max_regions, checkpoint)

    def _measure(self, bounds, block, limit, max_spans, max_regions, checkpoint):
        pair = self.pair
        lo, hi, selected = bounds
        channels = {side: _Error(offset=lo, max_spans=max_spans) for side in ("left", "right")}
        timeline = _Runs(max_regions) if max_regions else None
        self._wav.setpos(lo)
        for pos in range(lo, hi, block):
            checkpoint()
            n = min(block, hi-pos)
            # wave.readframes returns native-endian samples.
            dry = array.array("h", self._wav.readframes(n))
            _require(len(dry) == 2*n, "Truncated original WAV")
            window = pair.read(pair.timeline_start+pos, n)
            by_side = []
            for ch, stats in enumerate(channels.values()):
                errors = [abs(dry[i]/32768 - (window.harmonic[i] + window.percussive[i]))
                          for i in range(ch, 2*n, 2)]
                stats.update(errors, pos, limit)
                if timeline is not None:
                    by_side.append(errors)
            if timeline is not None:
                timeline.merge(*by_side, pos, limit)
        checkpoint()
        result = dict(input_sha256=pair.input_sha256, frames=hi-lo, limit=limit,
                      **{side: stats.report(pair, limit, hi-lo) for side, stats in channels.items()})
        if timeline is not None:
            result["timeline"] = timeline.summary(pair)
        if selected:
            result.update(input_start=str(pair.input_start+lo),
                          timeline_start=str(pair.timeline_start+lo))
        return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--expected-sha256")
    parser.add_argument("--source", type=Path, help="Measure against the original stereo PCM16 WAV")
    parser.add_argument("--limit", type=float, help="Absolute sample error limit for --source")
    parser.add_argument("--max-spans", type=int, default=0, help="First N over-limit runs per side")
    parser.add_argument("--max-regions", type=int, default=0, help="First N combined timeline runs")
    parser.add_argument("--start", type=int, help="Absolute timeline frame of the selection")
    parser.add_argument("--frames", type=int, help="Selection length in frames")
    args = parser.parse_args()
    if (args.start is None) != (args.frames is None):
        parser.error("Supply --start and --frames together")
    if args.start is not None and args.source is None:
        parser.error("Selection requires --source")
    if args.limit is not None and args.source is None:
        parser.error("--limit requires --source")
    if not 0 <= args.max_spans <= 4096 or (args.max_spans and args.limit is None):
        parser.error("--max-spans requires --limit and a count from 1 to 4096 (0 disables)")
    if not 0 <= args.max_regions <= 4096 or (args.max_regions and args.limit is None):
        parser.error("--max-regions requires --limit and a count from 1 to 4096 (0 disables)")
    with StereoPair.open(args.folder, expected_sha256=args.expected_sha256) as pair:
        summary = dict(mode=pair.mode, rate=pair.rate, frames=pair.frames,
                       input_start=str(pair.input_start), timeline_start=str(pair.timeline_start),
                       manifest_sha256=pair.manifest_sha256)
        if args.source is not None:
            summary["reconstruction"] = pair.measure_reconstruction(
                args.source, start=args.start, frames=args.frames, limit=args.limit,
                max_spans=args.max_spans, max_regions=args.max_regions)
        print(json.dumps(summary, allow_nan=False))
        if args.limit is not None and any(summary["reconstruction"][side]["over_limit"]
                                          for side in ("left", "right")):
            raise SystemExit(1)
