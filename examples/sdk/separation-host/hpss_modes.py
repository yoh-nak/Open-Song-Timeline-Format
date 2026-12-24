"""A/B a stereo HPSS pass against two mono passes of the same source."""
# SPDX-License-Identifier: MIT
from dataclasses import dataclass
import os
from pathlib import Path
import sys
import tempfile
import wave

from remix import MixPreview, preview_solo
from track_import import Timeline, prepare, samples
from track_set import TrackSet, check_range, require
from wav_host import digest, export, revision, uninterrupted


def _split(folder, origin, block, checkpoint):
    with wave.open(str(folder/"S.wav"), "rb") as src:
        channels, width, rate, frames = src.getparams()[:4]
        require(channels == 2 and width == 2 and rate > 0, "Expected stereo PCM16 WAV")
        check_range(origin, frames)
        with wave.open(str(folder/"L.wav"), "wb") as left, wave.open(str(folder/"R.wav"), "wb") as right:
            for out in (left, right):
                out.setparams((1, 2, rate, frames, "NONE", ""))
            for pos in range(0, frames, block):
                checkpoint()
                data = samples(src, min(block, frames-pos))
                if sys.byteorder != "little":
                    data.byteswap()
                left.writeframesraw(data[::2].tobytes())
                right.writeframesraw(data[1::2].tobytes())
    return rate


def prepare_hpss_modes(lib, source, destination, *, origin=0, block=65521,
                       progress=None, checkpoint=uninterrupted):
    """Publish a complete S/L/R track set from one stereo snapshot, offline."""
    require(type(block) is int and 1 <= block <= 65536, "Invalid HPSS block")
    source, destination = Path(source), Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(destination)
    version = revision(source)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".hpss-") as tmp:
        folder = Path(tmp)
        with (folder/"S.wav").open("xb") as copy:
            expected = digest(source, copy, checkpoint=checkpoint)
        rate = _split(folder, origin, block, checkpoint)
        song = TrackSet(rate)
        try:
            for key in ("S", "L", "R"):
                def report(done, total, key=key):
                    checkpoint()
                    return progress and progress(key, done, total)

                path = folder/(key+".wav")
                with tempfile.TemporaryDirectory(dir=folder) as work:
                    output = Path(work)/"tracks"
                    export(lib, path, output, origin=origin, block=block,
                           progress=report, checkpoint=checkpoint)
                    pair = Timeline(path, origin)
                    try:
                        with prepare(pair.begin(), output, checkpoint=checkpoint) as pending:
                            pair.commit(pending, checkpoint=checkpoint)
                    except BaseException:
                        pair.close()
                        raise
                    song._adopt(key, pair, origin)
            # The mono passes are alternative previews, never extra mix layers.
            song.edit_controls({(key, role): {"muted": True} for key in ("L", "R")
                                for role in ("harmonic", "percussive")})
            stage = folder/"set"
            song.save(stage, checkpoint=checkpoint)
        finally:
            song.close()
        require(digest(source, checkpoint=checkpoint) == expected and revision(source) == version,
                "Stereo source changed")
        if os.path.lexists(destination):
            raise FileExistsError(destination)
        stage.rename(destination)
    return destination


@dataclass(frozen=True)
class ModePreview:
    linked: MixPreview
    independent: MixPreview


def _mode_clips(song, stereo_id, left_id, right_id):
    ids = stereo_id, left_id, right_id
    clips = {p.clip_id: p for p in song.placements}
    require(len(set(ids)) == 3 and all(k in clips for k in ids), "Expected three distinct clips")
    linked, left, right = (clips[k] for k in ids)
    require(all(c.roles == ("harmonic", "percussive") and c.frames == linked.frames
                and c.channels == channels for c, channels in ((linked, 2), (left, 1), (right, 1))),
            "Expected one stereo and two matching mono HPSS pairs")
    return linked, left, right


def _check_source(song, clips, offset, frames):
    linked, left, right = clips

    def source(clip):
        return song._source_block(clip.clip_id, clip.start+offset, frames).pcm

    dry = source(linked)
    for ch, clip in enumerate((left, right)):
        require(source(clip) == dry[ch::2], "Mono input differs from stereo channel")


def _mode_window(song, clips, mode, role, offset, frames):
    linked, left, right = clips

    def solo(clip):
        return preview_solo(song, clip.clip_id, role, clip.start+offset, frames, pre_fader=True)

    if mode == "linked":
        return solo(linked)
    require(mode == "independent", "Unknown HPSS mode")
    a, b = solo(left), solo(right)
    pcm = tuple(x for i in range(0, 2*frames, 2) for x in (a.pcm[i], b.pcm[i]))
    return MixPreview(linked.start+offset, frames, song.rate, pcm, max(a.peak, b.peak))


def preview_hpss_modes(song, stereo_id, left_id, right_id, role, offset, frames):
    """Check the requested source window and align both previews to the stereo placement."""
    check_range(offset, frames)
    clips = _mode_clips(song, stereo_id, left_id, right_id)
    require(frames <= 65536 and offset+frames <= clips[0].frames, "Outside HPSS preview")
    require(role in clips[0].roles, "Unknown HPSS role")
    _check_source(song, clips, offset, frames)
    return ModePreview(_mode_window(song, clips, "linked", role, offset, frames),
                       _mode_window(song, clips, "independent", role, offset, frames))


if __name__ == "__main__":
    import argparse
    import ctypes

    parser = argparse.ArgumentParser(description="Prepare linked and independent HPSS previews")
    parser.add_argument("library", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--dll-dir", type=Path)
    parser.add_argument("--origin", type=int, default=0)
    parser.add_argument("--block", type=int, default=65521)
    args = parser.parse_args()
    if args.dll_dir:
        runtime = os.add_dll_directory(str(args.dll_dir.resolve()))
    print(prepare_hpss_modes(ctypes.CDLL(str(args.library.resolve())), args.source,
                             args.destination, origin=args.origin, block=args.block))
