"""Offline reference timeline containing independent, movable separation pairs."""
# SPDX-License-Identifier: MIT
import argparse
from collections import deque
from dataclasses import dataclass, replace
import json
import math
import os
from pathlib import Path
import tempfile
import wave

from track_import import reconstruction_limit, require, samples, unique
from track_session import checksum, open_session, save_session
from wav_host import uninterrupted

FORMAT = "separation-host-set/1"
MIX_FORMAT = "separation-host-set/2"
HISTORY_LIMIT = 128


def check_gain(value):
    require(type(value) in (int, float) and 0 <= value <= 3.4028234663852886e38,
            "Expected nonnegative finite float32 gain")


@dataclass(frozen=True)
class Control:
    gain: float = 1.0
    muted: bool = False

    def __post_init__(self):
        check_gain(self.gain)
        require(type(self.muted) is bool, "Expected boolean mute")

    @property
    def level(self):
        return 0.0 if self.muted else self.gain


def check_range(start, frames):
    require(type(start) is int and type(frames) is int and frames > 0
            and 0 <= start <= 2**64 - 1 - frames, "Invalid timeline range")


@dataclass(frozen=True)
class Placement:
    clip_id: str
    start: int
    frames: int
    channels: int
    source_origin: int
    roles: tuple
    result_sha256: str
    guide_sha256: str | None

    def record(self):
        return dict(id=self.clip_id, start=self.start, result_sha256=self.result_sha256,
                    guide_sha256=self.guide_sha256)


@dataclass(frozen=True)
class Block:
    clip_id: str
    role: str
    offset: int  # frames relative to the requested window
    channels: int
    pcm: list  # interleaved, shared gain undone


@dataclass(frozen=True)
class ChannelError:
    peak: float
    peak_frame: int
    rms: float
    over_limit: int


@dataclass(frozen=True)
class Reconstruction:
    clip_id: str
    start: int
    source_start: int
    frames: int
    rate: int
    limit: float
    channels: tuple[ChannelError, ...]


class TrackSet:
    """Serialize all operations on a non-real-time host thread."""

    def __init__(self, rate):
        require(type(rate) is int and 0 < rate < 2**32, "Invalid clock")
        self._rate = rate
        self._revision = 0
        self._on_clip_error = None
        self._pairs = {}
        self._controls = {}
        self._undo = deque(maxlen=HISTORY_LIMIT)
        self._redo = deque(maxlen=HISTORY_LIMIT)

    @property
    def rate(self):
        return self._rate

    @property
    def revision(self):
        return self._revision

    @property
    def placements(self):
        return tuple(item for item, _ in self._pairs.values())

    def close(self):
        self._revision += 1
        for _, pair in self._pairs.values():
            pair.close()
        self._pairs.clear()
        self._controls.clear()
        self._undo.clear()
        self._redo.clear()

    def control(self, clip_id, role):
        key = clip_id, role
        require(key in self._controls, "Unknown track")
        return self._controls[key]

    def set_control(self, clip_id, role, **changes):
        self.edit_controls({(clip_id, role): changes})

    def edit_controls(self, edits):
        """Validate the entire group before applying one undoable mix change."""
        require(isinstance(edits, dict), "Expected a track dictionary")
        before, after = {}, {}
        for key, changes in edits.items():
            require(key in self._controls, "Unknown track")
            require(isinstance(changes, dict) and changes and
                    changes.keys() <= {"gain", "muted"}, "Invalid control fields")
            old = self._controls[key]
            new = replace(old, **changes)
            if old != new:
                before[key], after[key] = old, new
        if not after:
            return False
        self._undo.append((before, after))
        self._controls.update(after)
        self._revision += 1
        self._redo.clear()
        return True

    def undo_controls(self):
        if not self._undo:
            return False
        change = self._undo.pop()
        self._controls.update(change[0])
        self._revision += 1
        self._redo.append(change)
        return True

    def redo_controls(self):
        if not self._redo:
            return False
        change = self._redo.pop()
        self._controls.update(change[1])
        self._revision += 1
        self._undo.append(change)
        return True

    def add(self, clip_id, folder, start, *, checkpoint=uninterrupted):
        require(isinstance(clip_id, str) and clip_id.strip() and clip_id not in self._pairs,
                "Empty or duplicate clip ID")
        require(folder.is_dir() and not folder.is_symlink(), "Invalid session directory")
        checkpoint()
        return self._adopt(clip_id, open_session(folder, checkpoint=checkpoint), start)

    def _adopt(self, clip_id, pair, start):
        """Take ownership of a verified timeline, closing it on failure."""
        try:
            require(isinstance(clip_id, str) and clip_id.strip() and clip_id not in self._pairs,
                    "Empty or duplicate clip ID")
            first, second = pair.tracks
            require(first.rate == self.rate, "Sample rate mismatch")
            check_range(start, first.frames)
            item = Placement(clip_id, start, first.frames, first.channels, first.start,
                             (first.role, second.role), checksum(pair.snapshot.manifest),
                             pair.snapshot.guide_hash)
            self._pairs[clip_id] = item, pair
            for role in item.roles:
                self._controls[clip_id, role] = Control()
            self._revision += 1
            return item
        except BaseException:
            pair.close()
            raise

    def move(self, clip_id, start):
        item, pair = self._pairs[clip_id]
        check_range(start, item.frames)
        if start == item.start:
            return
        self._pairs[clip_id] = replace(item, start=start), pair
        self._revision += 1

    def _source_block(self, clip_id, start, frames):
        """Read the verified PCM16 snapshot, indexed relative to the current placement."""
        item, pair = self._pairs[clip_id]
        lo = max(start, item.start)
        hi = min(start + frames, item.start + item.frames)
        if lo >= hi:
            return None
        source = pair.snapshot.source
        source.seek(0)
        with wave.open(source, "rb") as reader:
            reader.setpos(lo - item.start)
            pcm = [x / 32768 for x in samples(reader, hi - lo)]
        return Block(clip_id, "source", lo - start, item.channels, pcm)

    def measure_reconstruction(self, clip_id, start, frames, *, block=65536,
                               checkpoint=uninterrupted):
        """Measure the unedited pair over the intersection with one placed clip."""
        check_range(start, frames)
        require(type(block) is int and 1 <= block <= 65536, "Invalid measurement block")
        require(isinstance(clip_id, str) and clip_id in self._pairs, "Unknown clip")
        item, pair = self._pairs[clip_id]
        lo = max(start, item.start)
        hi = min(start + frames, item.start + item.frames)
        require(lo < hi, "No source frames in window")
        first, second = pair.tracks
        scale = first.scale
        limit = reconstruction_limit(scale)
        revision = self.revision
        channels = item.channels
        peaks = [0.0] * channels
        positions = [lo] * channels
        excess = [0] * channels
        norms = [0.0] * channels
        for pos in range(lo, hi, block):
            checkpoint()
            require(self.revision == revision, "Timeline changed during measurement")
            count = min(block, hi - pos)
            dry = self._source_block(clip_id, pos, count).pcm
            origin = item.source_origin + (pos - item.start)
            a = first._read_pcm16(origin, count)
            b = second._read_pcm16(origin, count)
            for ch in range(channels):
                errors = [abs(dry[i] - (a[i] + b[i]) / scale)
                          for i in range(ch, len(dry), channels)]
                peak = max(errors)
                if peak > peaks[ch]:
                    peaks[ch] = peak
                    positions[ch] = pos + errors.index(peak)
                excess[ch] += sum(e > limit for e in errors)
                norms[ch] = math.hypot(norms[ch], *errors)
        checkpoint()
        require(self.revision == revision, "Timeline changed during measurement")
        stats = tuple(ChannelError(peaks[i], positions[i], norms[i] / math.sqrt(hi-lo),
                                   excess[i]) for i in range(channels))
        return Reconstruction(clip_id, lo, item.source_origin + (lo-item.start),
                              hi-lo, self.rate, limit, stats)

    def read(self, start, frames, *, only=None):
        """Read all intersections, or just one (clip ID, role), without padding."""
        check_range(start, frames)
        if only is not None:
            require(isinstance(only, tuple) and only in self._controls, "Unknown track")
        result = []
        for index, (item, pair) in enumerate(self._pairs.values()):
            if only is not None and item.clip_id != only[0]:
                continue
            lo = max(start, item.start)
            hi = min(start + frames, item.start + item.frames)
            if lo >= hi:
                continue
            source_frame = item.source_origin + (lo - item.start)
            for track in pair.tracks:
                if only is not None and track.role != only[1]:
                    continue
                try:
                    pcm = track.read(source_frame, hi - lo)
                except Exception:
                    if self._on_clip_error is not None:
                        self._on_clip_error("read", index, track.role)
                    raise
                result.append(Block(item.clip_id, track.role, lo - start, item.channels, pcm))
        return tuple(result)

    def save(self, destination, *, checkpoint=uninterrupted):
        require(self._pairs, "No pairs")
        revision = self.revision
        if os.path.lexists(destination):
            raise FileExistsError(destination)
        custom = any(c != Control() for c in self._controls.values())
        index = dict(format=MIX_FORMAT if custom else FORMAT, rate=self.rate, clips=[])
        with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".track-set-") as temp:
            stage = Path(temp) / "set"
            stage.mkdir()
            for i, (item, pair) in enumerate(self._pairs.values()):
                # Neither host IDs nor manifest fields are interpreted as paths.
                save_session(pair, stage / f"pair-{i}", checkpoint=checkpoint)
                row = item.record()
                if custom:
                    row["controls"] = {role: vars(self.control(item.clip_id, role))
                                       for role in item.roles}
                index["clips"].append(row)
            (stage / "set.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf8")
            checkpoint()
            require(self.revision == revision, "Timeline changed during save")
            if os.path.lexists(destination):
                raise FileExistsError(destination)
            stage.rename(destination)

    @classmethod
    def open(cls, folder, *, checkpoint=uninterrupted, expected=None, on_verified=None,
             on_clip_error=None):
        """Optionally check (rate, placements) from the editor before reporting each clip."""
        checkpoint()
        path = folder / "set.json"
        require(path.is_file() and not path.is_symlink(), "Missing or linked index")
        doc = json.loads(path.read_bytes(), object_pairs_hook=unique)
        require(isinstance(doc, dict) and set(doc) == {"format", "rate", "clips"}
                and doc["format"] in (FORMAT, MIX_FORMAT) and isinstance(doc["clips"], list)
                and doc["clips"], "Invalid set index")
        candidate = cls(doc["rate"])
        if expected is not None:
            rate, clips = expected
            require(candidate.rate == rate and len(doc["clips"]) == len(clips), "Changed set")
        custom = doc["format"] == MIX_FORMAT
        fields = {"id", "start", "result_sha256", "guide_sha256"}
        if custom:
            fields.add("controls")
        location = None
        try:
            for i, row in enumerate(doc["clips"]):
                location = "clip"
                require(isinstance(row, dict) and set(row) == fields, "Invalid clip")
                item = candidate.add(row["id"], folder / f"pair-{i}", row["start"],
                                     checkpoint=checkpoint)
                if custom:
                    location = "controls"
                    controls = row.pop("controls")
                    require(isinstance(controls, dict) and set(controls) == set(item.roles),
                            "Missing or unknown output")
                    for role, values in controls.items():
                        require(isinstance(values, dict) and set(values) == {"gain", "muted"},
                                "Invalid saved control")
                        candidate._controls[item.clip_id, role] = Control(**values)
                location = "binding"
                require(item.record() == row, "Session binding mismatch")
                if expected is not None:
                    live = clips[i]
                    require(replace(item, start=live.start) == live, "Changed clip binding")
                location = None
                checkpoint()
                if on_verified is not None:
                    on_verified(i+1)
            checkpoint()
            candidate._on_clip_error = on_clip_error
            return candidate
        except BaseException:
            candidate.close()
            if on_clip_error is not None and location is not None:
                on_clip_error(location, i, None)
            raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    build = commands.add_parser("save")
    build.add_argument("folder", type=Path)
    build.add_argument("--rate", type=int, required=True)
    build.add_argument("--clip", nargs=3, metavar=("ID", "FRAME", "SESSION"),
                       action="append", required=True)
    commands.add_parser("open").add_argument("folder", type=Path)
    edit = commands.add_parser("edit")
    edit.add_argument("folder", type=Path)
    edit.add_argument("destination", type=Path)
    edit.add_argument("--gain", nargs=3, action="append", default=[], metavar=("ID", "ROLE", "LEVEL"))
    for flag in ("--mute", "--unmute"):
        edit.add_argument(flag, nargs=2, action="append", default=[], metavar=("ID", "ROLE"))
    args = parser.parse_args()
    timeline = TrackSet(args.rate) if args.action == "save" else TrackSet.open(args.folder)
    try:
        if args.action == "save":
            for name, start, source in args.clip:
                timeline.add(name, Path(source), int(start))
            timeline.save(args.folder)
        elif args.action == "edit":
            edits = {}
            for name, role, gain in args.gain:
                value = float(gain)
                check_gain(value)
                edits.setdefault((name, role), {})["gain"] = value
            for name, role in args.mute:
                edits.setdefault((name, role), {})["muted"] = True
            for name, role in args.unmute:
                require([name, role] not in args.mute, "Conflicting mute settings")
                edits.setdefault((name, role), {})["muted"] = False
            timeline.edit_controls(edits)
            timeline.save(args.destination)
        for clip in timeline.placements:
            print(clip.clip_id, clip.start, clip.frames, clip.channels, *clip.roles)
    finally:
        timeline.close()
