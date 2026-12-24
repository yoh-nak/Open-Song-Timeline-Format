"""Render a TrackSet window to a new stereo IEEE float WAV, offline."""
# SPDX-License-Identifier: MIT
import argparse
from dataclasses import dataclass, field
import math
import os
from pathlib import Path
import struct
import sys
import tempfile

from track_set import TrackSet, check_gain, check_range, require


class RemixCancelled(InterruptedError):
    """The host requested cancellation at a frame boundary."""


@dataclass(frozen=True)
class MixPreview:
    start: int
    frames: int
    rate: int
    pcm: tuple[float, ...] = field(repr=False)
    peak: float


def _add_stereo(mixed, part, gain):
    if gain == 0:
        return
    step = part.channels
    dst = part.offset*2
    for i in range(0, len(part.pcm), step):
        mixed[dst] += gain * part.pcm[i]
        mixed[dst+1] += gain * part.pcm[i+step-1]
        dst += 2


@dataclass(frozen=True)
class Comparison:
    source: MixPreview
    solo: MixPreview


def compare_solo(timeline, clip_id, role, start, frames, *, pre_fader=False):
    """Pair the original clip with its solo window on the same stereo clock."""
    solo = preview_solo(timeline, clip_id, role, start, frames, pre_fader=pre_fader)
    part = timeline._source_block(clip_id, start, frames)
    mixed = [0.0] * (2*frames)
    if part is not None:
        _add_stereo(mixed, part, 1.0)
    # PCM16 divided by 32768 is exactly representable in float32.
    source = MixPreview(start, frames, timeline.rate, tuple(mixed), max(map(abs, mixed)))
    return Comparison(source, solo)


def preview_solo(timeline, clip_id, role, start, frames, *, pre_fader=False):
    """Read one role on the absolute timeline, with silence outside the placement."""
    check_range(start, frames)
    require(frames <= 65536 and type(pre_fader) is bool, "Invalid solo preview")
    control = timeline.control(clip_id, role)
    gain = 1.0 if pre_fader else control.level
    mixed = [0.0] * (2*frames)
    if gain:
        for part in timeline.read(start, frames, only=(clip_id, role)):
            _add_stereo(mixed, part, gain)
    fmt = f"<{len(mixed)}f"
    pcm = struct.unpack(fmt, struct.pack(fmt, *mixed))
    require(all(map(math.isfinite, pcm)), "Nonfinite solo mix")
    return MixPreview(start, frames, timeline.rate, pcm, max(map(abs, pcm)))


def fits_riff(rate, frames):
    return 50 + frames * 8 < 2**32 and rate * 8 < 2**32


def mix_header(rate, frames):
    return struct.pack("<4sI4s4sIHHIIHHH4sII4sI", b"RIFF", 50 + frames*8,
                       b"WAVE", b"fmt ", 18, 3, 2, rate, rate*8,
                       8, 32, 0, b"fact", 4, frames, b"data", frames*8)


def read_mix_window(path, rate, total, offset, frames):
    """Read only our own staged stereo float32 format, on a non-audio thread."""
    header = mix_header(rate, total)
    with path.open("rb") as source:
        require(os.fstat(source.fileno()).st_size == len(header) + total*8
                and source.read(len(header)) == header, "Invalid staged mix")
        source.seek(len(header) + offset*8)
        data = source.read(frames*8)
    require(len(data) == frames*8, "Incomplete staged mix")
    pcm = struct.unpack(f"<{frames*2}f", data)
    require(all(map(math.isfinite, pcm)), "Nonfinite staged mix")
    return pcm


def render(timeline, destination, start, frames, gains=(), *, block=4093, progress=None):
    """Return the peak. A truthy progress(staged_frames, frames) cancels before publication."""
    check_range(start, frames)
    require(type(block) is int and 0 < block <= 65536, "Invalid block size")
    require(fits_riff(timeline.rate, frames), "RIFF size limit")
    clips = timeline.placements
    require(clips and all(item.channels in (1, 2) for item in clips), "Need mono/stereo clips")
    saved = {(item.clip_id, role): timeline.control(item.clip_id, role)
             for item in clips for role in item.roles}
    levels = {}
    for name, role, value in gains:
        key = name, role
        require(key in saved and key not in levels, "Unknown or duplicate track")
        check_gain(value)
        levels[key] = 0.0 if saved[key].muted else float(value)
    if os.path.lexists(destination):
        raise FileExistsError(destination)

    def report(done):
        if progress is not None and progress(done, frames):
            raise RemixCancelled("Remix cancelled")

    report(0)
    peak = 0.0
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".remix-") as folder:
        stage = Path(folder) / "mix.wav"
        with stage.open("xb") as out:
            out.write(mix_header(timeline.rate, frames))
            for pos in range(0, frames, block):
                count = min(block, frames-pos)
                mixed = [0.0] * (2*count)
                for part in timeline.read(start+pos, count):
                    key = part.clip_id, part.role
                    gain = levels.get(key, saved[key].level)
                    _add_stereo(mixed, part, gain)
                require(all(map(math.isfinite, mixed)), "Nonfinite mix")
                data = struct.pack(f"<{len(mixed)}f", *mixed)
                peak = max(peak, max(map(abs, struct.unpack(f"<{len(mixed)}f", data))))
                out.write(data)
                report(pos + count)
        # Publish only complete bytes, without replacing a concurrent writer.
        os.link(stage, destination)
    return peak


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("start", type=int)
    parser.add_argument("frames", type=int)
    parser.add_argument("--gain", nargs=3, action="append", default=[], metavar=("ID", "ROLE", "LEVEL"))
    parser.add_argument("--mute", nargs=2, action="append", default=[], metavar=("ID", "ROLE"))
    parser.add_argument("--progress", action="store_true", help="Report staged/total frames on stderr")
    parser.add_argument("--cancel-file", type=Path, help="Stop when this path exists")
    args = parser.parse_args()

    def notify(done, total):
        if args.progress:
            print(f"{done}/{total}", file=sys.stderr, flush=True)
        return args.cancel_file is not None and args.cancel_file.exists()

    levels = [(name, role, float(value)) for name, role, value in args.gain]
    levels.extend((name, role, 0) for name, role in args.mute)
    timeline = TrackSet.open(args.folder)
    try:
        callback = notify if args.progress or args.cancel_file is not None else None
        print("peak", render(timeline, args.destination, args.start, args.frames, levels,
                             progress=callback))
    except RemixCancelled as error:
        print(error, file=sys.stderr)
        sys.exit(130)
    finally:
        timeline.close()
