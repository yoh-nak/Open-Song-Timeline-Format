"""Offline reference timeline for the PCM16 folders from wav_host.py."""
# SPDX-License-Identifier: MIT
import argparse
import array
from contextlib import ExitStack
from dataclasses import dataclass
import hashlib
import json
import math
from pathlib import Path
import sys
import tempfile
import wave

from wav_host import digest, pitch_args, revision, uninterrupted

METHODS = {
    ("harmonic-percussive", "hpss", "2"): ("harmonic", "percussive"),
    ("pitch-guided", "pitch-comb", "1"): ("pitched-target", "residual"),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(items):
    obj = dict(items)
    require(len(obj) == len(items), "Duplicate JSON key")
    return obj


def numbers(obj, **expected):
    for key, value in expected.items():
        require(type(obj.get(key)) is int and obj[key] == value, f"Invalid {key}")


def samples(reader, count):
    pcm = array.array("h", reader.readframes(count))
    require(len(pcm) == count * reader.getnchannels(), "Short PCM read")
    if sys.byteorder != "little":
        pcm.byteswap()
    return pcm


def reconstruction_limit(scale):
    # Two rounded PCM16 values allow one quantization step plus float error.
    return 1 / scale + 1e-7


@dataclass(frozen=True)
class Track:
    role: str
    start: int
    frames: int
    channels: int
    rate: int
    scale: float
    _file: object

    def read(self, position, count):
        """Read interleaved floats at an absolute frame position, offline only."""
        return [x / self.scale for x in self._read_pcm16(position, count)]

    def _read_pcm16(self, position, count):
        offset = position - self.start
        require(type(position) is int and type(count) is int and 0 <= offset <= self.frames
                and 0 < count <= self.frames - offset, "Outside track")
        self._file.seek(0)
        with wave.open(self._file, "rb") as reader:
            reader.setpos(offset)
            return samples(reader, count)


class Timeline:
    """One selected source and its derived pair. Serialize edits on the host thread."""

    def __init__(self, source, origin, guide_path=None):
        self.source = source
        self.origin = origin
        self.guide_path = guide_path
        self.tracks = ()
        self.snapshot = None
        self._ticket = None
        self._storage = ExitStack()

    def close(self):
        self._ticket = None
        self.tracks = ()
        self.snapshot = None
        self._storage.close()

    def begin(self):
        require(type(self.origin) is int and 0 <= self.origin < 2**64, "Invalid origin")
        ticket = object()
        paths = (self.source,) if self.guide_path is None else (self.source, self.guide_path)
        versions = tuple(revision(p) for p in paths)
        request = Request(ticket, paths, versions, self.origin)
        self._ticket = ticket
        return request

    def cancel(self):
        self._ticket = None

    def commit(self, pending, *, checkpoint=uninterrupted):
        request = pending.request
        require(self._ticket is request.ticket and pending.ready, "Stale or consumed request")
        paths = (self.source,) if self.guide_path is None else (self.source, self.guide_path)
        require(paths == request.paths and self.origin == request.origin and
                tuple(revision(p) for p in paths) == request.versions, "Selection changed")
        require(digest(self.source, checkpoint=checkpoint) == pending.source_hash and
                (self.guide_path is None or
                 digest(self.guide_path, checkpoint=checkpoint) == pending.guide_hash),
                "Source or guide changed")
        checkpoint()
        old = self._storage
        self._storage = pending.take()
        self.snapshot = pending.snapshot
        self.tracks = pending.tracks
        self._ticket = None
        old.close()


@dataclass(frozen=True)
class Request:
    ticket: object
    paths: tuple
    versions: tuple
    origin: int


class Pending:
    """Use as a context manager, including on stale completions."""

    def __init__(self, request):
        self.files = ExitStack()
        self.request = request
        self.ready = False
        self.tracks = ()
        self.snapshot = None

    def take(self):
        require(self.ready, "Closed request")
        self.ready = False
        # Store the two temporary files under one lifetime.
        return self.files.pop_all()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.ready = False
        self.files.close()


def prepare(request, folder, *, checkpoint=uninterrupted):
    """Worker step. Copy verified audio into private, seekable temporary files."""
    pending = Pending(request)
    try:
        pending.tracks, pending.snapshot = verify(request, folder, pending.files, checkpoint=checkpoint)
        pending.source_hash = pending.snapshot.source_hash
        pending.guide_hash = pending.snapshot.guide_hash
        pending.ready = True
        return pending
    except BaseException:
        pending.files.close()
        raise


@dataclass(frozen=True)
class Snapshot:
    source: object
    source_hash: str
    manifest: bytes
    guide: bytes | None
    guide_hash: str | None


def verify(request, folder, files, *, checkpoint=uninterrupted):
    checkpoint()
    source = request.paths[0]
    guide = guide_hash = raw = None
    if len(request.paths) == 2:
        raw = request.paths[1].read_bytes()
        guide_hash = hashlib.sha256(raw).hexdigest()
        guide = json.loads(raw, object_pairs_hook=unique)
        require(isinstance(guide, list), "Missing guide")
    manifest = folder / "result.json"
    require(manifest.is_file() and not manifest.is_symlink(), "Invalid manifest")
    manifest_bytes = manifest.read_bytes()
    meta = json.loads(manifest_bytes, object_pairs_hook=unique)
    require(isinstance(meta, dict) and meta.get("format") == "separation-result/1"
            and meta.get("frame_mapping") == "identity", "Unknown result")
    key = tuple(meta.get(k) for k in ("capability", "method", "method_version"))
    require(all(isinstance(s, str) for s in key) and key in METHODS, "Unsupported method")
    roles = METHODS[key]
    require((guide is not None) == (key[0] == "pitch-guided"), "Wrong capability")
    require(all(k in meta and meta[k] is None for k in ("model", "model_version", "model_license"))
            and meta.get("code_license") == "MIT" and meta.get("runtime") == "offline-cpu",
            "Unexpected model or runtime")
    scale = meta.get("pcm16_scale")
    require(type(scale) in (int, float) and 0 < scale <= 32768 and math.isfinite(scale)
            and math.isfinite(32768 / scale),
            "Invalid PCM scale")
    outputs = meta.get("outputs")
    require(isinstance(outputs, list) and len(outputs) == 2, "Expected a pair")
    tracks = []
    with ExitStack() as readers:
        snapshot = files.enter_context(tempfile.TemporaryFile())
        require(digest(source, snapshot, checkpoint=checkpoint) == meta.get("input_sha256"),
                "Wrong source")
        snapshot.seek(0)
        original = readers.enter_context(wave.open(snapshot, "rb"))
        channels, width, rate, frames = original.getparams()[:4]
        require(channels in (1, 2) and width == 2 and rate and frames
                and request.origin + frames < 2**64, "Invalid source clock")
        numbers(meta, status=0, input_start=request.origin, input_frames=frames,
                accepted_frames=frames, channels=channels, sample_rate_hz=rate)
        if guide is not None:
            require(8000 <= rate <= 192000, "Unsupported guide clock")
            end = 0
            for span in pitch_args(guide, frames):
                checkpoint()
                require(span.start_frame >= end and span.frames >= math.ceil(6 * (rate / span.frequency_hz)),
                        "Invalid pitch span range")
                end = span.start_frame + span.frames
            pitch_args(meta.get("guide"), frames)
            require(meta["guide"] == guide, "Changed pitch guide")
        else:
            require("guide" not in meta, "Unexpected guide")
        audio = []
        for item, role in zip(outputs, roles):
            name = role + ".wav"
            require(isinstance(item, dict) and item.get("role") == role
                    and item.get("file") == name, "Unexpected role or filename")
            numbers(item, frames=frames, input_start=request.origin)
            path = folder / name
            require(path.is_file() and not path.is_symlink(), "Invalid track file")
            copy = files.enter_context(tempfile.TemporaryFile())
            require(digest(path, copy, checkpoint=checkpoint) == item.get("sha256"),
                    "Track digest mismatch")
            copy.seek(0)
            reader = readers.enter_context(wave.open(copy, "rb"))
            require(reader.getparams()[:4] == (channels, 2, rate, frames), "Track clock mismatch")
            audio.append(reader)
            tracks.append(Track(role, request.origin, frames, channels, rate, scale, copy))
        limit = reconstruction_limit(scale)
        peak = 0
        for start in range(0, frames, 8192):
            checkpoint()
            n = min(8192, frames-start)
            dry, a, b = (samples(r, n) for r in (original, *audio))
            peak = max(peak, max(map(abs, a)), max(map(abs, b)))
            require(all(abs(x / 32768 - (y + z) / scale) <= limit
                        for x, y, z in zip(dry, a, b)), "Pair does not reconstruct input")
        require(scale == 32768 or peak == 32767, "Unexpected normalization")
    return tuple(tracks), Snapshot(snapshot, meta["input_sha256"], manifest_bytes, raw, guide_hash)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--origin", type=int, required=True)
    parser.add_argument("--guide", type=Path)
    args = parser.parse_args()
    timeline = Timeline(args.source, args.origin, args.guide)
    try:
        with prepare(timeline.begin(), args.folder) as pair:
            timeline.commit(pair)
        for track in timeline.tracks:
            print(track.role, track.start, track.frames, track.channels, track.rate)
    finally:
        timeline.close()
