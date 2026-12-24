"""Save and reopen one committed separation pair without the separation library."""
# SPDX-License-Identifier: MIT
import argparse
import hashlib
import json
import os
from pathlib import Path
import tempfile

from track_import import Timeline, prepare, require, unique
from wav_host import digest, uninterrupted

FORMAT = "separation-host-session/1"


def checksum(data):
    return hashlib.sha256(data).hexdigest()


def copy_verified(stream, path, expected, checkpoint=uninterrupted):
    stream.seek(0)
    with path.open("xb") as dst:
        while True:
            checkpoint()
            data = stream.read(65536)
            if not data:
                break
            if dst.write(data) != len(data):
                raise OSError("Short session write")
    require(digest(path, checkpoint=checkpoint) == expected, "Saved audio digest mismatch")


def save_session(timeline, destination, *, checkpoint=uninterrupted):
    """Save the last applied pair into a new sibling-staged directory."""
    snap = timeline.snapshot
    tracks = timeline.tracks
    require(snap is not None and len(tracks) == 2, "No committed pair")
    if os.path.lexists(destination):
        raise FileExistsError(destination)
    meta = json.loads(snap.manifest, object_pairs_hook=unique)
    index = dict(format=FORMAT, origin=tracks[0].start,
                 result_sha256=checksum(snap.manifest), guide_sha256=snap.guide_hash)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".session-") as temp:
        staged = Path(temp) / "session"
        staged.mkdir()
        copy_verified(snap.source, staged / "source.wav", snap.source_hash, checkpoint)
        for track, output in zip(tracks, meta["outputs"]):
            require(track.role == output["role"], "Mismatched track pair")
            copy_verified(track._file, staged / (track.role + ".wav"), output["sha256"], checkpoint)
        (staged / "result.json").write_bytes(snap.manifest)
        if snap.guide is not None:
            (staged / "guide.json").write_bytes(snap.guide)
        (staged / "session.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf8")
        checkpoint()
        if os.path.lexists(destination):
            raise FileExistsError(destination)
        staged.rename(destination)


def open_session(folder, *, checkpoint=uninterrupted):
    """Build a separate timeline. The caller swaps it in only after success."""
    def member(name):
        path = folder / name
        require(path.is_file() and not path.is_symlink(), "Missing or linked " + name)
        return path

    index = json.loads(member("session.json").read_bytes(), object_pairs_hook=unique)
    require(isinstance(index, dict) and index.get("format") == FORMAT and
            set(index) == {"format", "origin", "result_sha256", "guide_sha256"},
            "Unsupported session")
    guide = None if index["guide_sha256"] is None else member("guide.json")
    timeline = Timeline(member("source.wav"), index["origin"], guide)
    try:
        with prepare(timeline.begin(), folder, checkpoint=checkpoint) as pending:
            require(checksum(pending.snapshot.manifest) == index["result_sha256"],
                    "Result metadata changed")
            require(pending.guide_hash == index["guide_sha256"], "Guide bytes changed")
            timeline.commit(pending, checkpoint=checkpoint)
        return timeline
    except BaseException:
        timeline.close()
        raise


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    save = sub.add_parser("save")
    save.add_argument("source", type=Path)
    save.add_argument("tracks", type=Path)
    save.add_argument("destination", type=Path)
    save.add_argument("--origin", type=int, required=True)
    save.add_argument("--guide", type=Path)
    reopen = sub.add_parser("open")
    reopen.add_argument("folder", type=Path)
    args = parser.parse_args()
    if args.action == "save":
        host = Timeline(args.source, args.origin, args.guide)
    else:
        host = open_session(args.folder)
    try:
        if args.action == "save":
            with prepare(host.begin(), args.tracks) as pair:
                host.commit(pair)
            save_session(host, args.destination)
        for track in host.tracks:
            print(track.role, track.start, track.frames, track.channels, track.rate)
    finally:
        host.close()
