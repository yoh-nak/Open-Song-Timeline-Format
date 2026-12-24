"""Standalone offline reader for separation-host-stereo/1. Python standard library only."""
# SPDX-License-Identifier: MIT
import argparse
from contextlib import ExitStack
from dataclasses import dataclass, field
import hashlib
import json
import math
from pathlib import Path
import re
import struct
import tempfile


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
            return cls(doc["mode"], rate, frames, origin, placement, sha, tuple(files), stack.pop_all())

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

    def close(self):
        self._stack.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--expected-sha256")
    args = parser.parse_args()
    with StereoPair.open(args.folder, expected_sha256=args.expected_sha256) as pair:
        print(json.dumps(dict(mode=pair.mode, rate=pair.rate, frames=pair.frames,
                              input_start=str(pair.input_start), timeline_start=str(pair.timeline_start),
                              manifest_sha256=pair.manifest_sha256)))
