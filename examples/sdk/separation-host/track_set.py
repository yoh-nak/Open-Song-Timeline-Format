"""Offline reference timeline containing independent, movable separation pairs."""
# SPDX-License-Identifier: MIT
import argparse
from dataclasses import dataclass, replace
import json
import os
from pathlib import Path
import tempfile

from track_import import require, unique
from track_session import checksum, open_session, save_session

FORMAT = "separation-host-set/1"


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


class TrackSet:
    """Serialize all operations on a non-real-time host thread."""

    def __init__(self, rate):
        require(type(rate) is int and 0 < rate < 2**32, "Invalid clock")
        self._rate = rate
        self._pairs = {}

    @property
    def rate(self):
        return self._rate

    @property
    def placements(self):
        return tuple(item for item, _ in self._pairs.values())

    def close(self):
        for _, pair in self._pairs.values():
            pair.close()
        self._pairs.clear()

    def add(self, clip_id, folder, start):
        require(isinstance(clip_id, str) and clip_id.strip() and clip_id not in self._pairs,
                "Empty or duplicate clip ID")
        require(folder.is_dir() and not folder.is_symlink(), "Invalid session directory")
        pair = open_session(folder)
        try:
            first, second = pair.tracks
            require(first.rate == self.rate, "Sample rate mismatch")
            check_range(start, first.frames)
            item = Placement(clip_id, start, first.frames, first.channels, first.start,
                             (first.role, second.role), checksum(pair.snapshot.manifest),
                             pair.snapshot.guide_hash)
            self._pairs[clip_id] = item, pair
            return item
        except BaseException:
            pair.close()
            raise

    def move(self, clip_id, start):
        item, pair = self._pairs[clip_id]
        check_range(start, item.frames)
        self._pairs[clip_id] = replace(item, start=start), pair

    def read(self, start, frames):
        """Return both roles of every intersecting clip, without summing or padding."""
        check_range(start, frames)
        result = []
        for item, pair in self._pairs.values():
            lo = max(start, item.start)
            hi = min(start + frames, item.start + item.frames)
            if lo >= hi:
                continue
            source_frame = item.source_origin + (lo - item.start)
            for track in pair.tracks:
                pcm = track.read(source_frame, hi - lo)
                result.append(Block(item.clip_id, track.role, lo - start, item.channels, pcm))
        return tuple(result)

    def save(self, destination):
        require(self._pairs, "No pairs")
        if os.path.lexists(destination):
            raise FileExistsError(destination)
        index = dict(format=FORMAT, rate=self.rate, clips=[])
        with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".track-set-") as temp:
            stage = Path(temp) / "set"
            stage.mkdir()
            for i, (item, pair) in enumerate(self._pairs.values()):
                # Neither host IDs nor manifest fields are interpreted as paths.
                save_session(pair, stage / f"pair-{i}")
                index["clips"].append(item.record())
            (stage / "set.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf8")
            if os.path.lexists(destination):
                raise FileExistsError(destination)
            stage.rename(destination)

    @classmethod
    def open(cls, folder):
        path = folder / "set.json"
        require(path.is_file() and not path.is_symlink(), "Missing or linked index")
        doc = json.loads(path.read_bytes(), object_pairs_hook=unique)
        require(isinstance(doc, dict) and set(doc) == {"format", "rate", "clips"}
                and doc["format"] == FORMAT and isinstance(doc["clips"], list)
                and doc["clips"], "Invalid set index")
        candidate = cls(doc["rate"])
        try:
            for i, row in enumerate(doc["clips"]):
                require(isinstance(row, dict) and set(row) ==
                        {"id", "start", "result_sha256", "guide_sha256"}, "Invalid clip")
                item = candidate.add(row["id"], folder / f"pair-{i}", row["start"])
                require(item.record() == row, "Session binding mismatch")
            return candidate
        except BaseException:
            candidate.close()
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
    args = parser.parse_args()
    timeline = TrackSet(args.rate) if args.action == "save" else TrackSet.open(args.folder)
    try:
        if args.action == "save":
            for name, start, source in args.clip:
                timeline.add(name, Path(source), int(start))
            timeline.save(args.folder)
        for clip in timeline.placements:
            print(clip.clip_id, clip.start, clip.frames, clip.channels, *clip.roles)
    finally:
        timeline.close()
