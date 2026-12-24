"""A/B a stereo HPSS pass against two mono passes of the same source."""
# SPDX-License-Identifier: MIT
from dataclasses import dataclass

from remix import MixPreview, preview_solo
from track_set import check_range, require


@dataclass(frozen=True)
class ModePreview:
    linked: MixPreview
    independent: MixPreview


def preview_hpss_modes(song, stereo_id, left_id, right_id, role, offset, frames):
    """Check the requested source window and align both previews to the stereo placement."""
    check_range(offset, frames)
    ids = stereo_id, left_id, right_id
    clips = {p.clip_id: p for p in song.placements}
    require(len(set(ids)) == 3 and all(k in clips for k in ids), "Expected three distinct clips")
    linked, left, right = (clips[k] for k in ids)
    require(frames <= 65536 and offset+frames <= linked.frames, "Outside HPSS preview")
    require(role in ("harmonic", "percussive") and
            all(c.roles == ("harmonic", "percussive") and c.frames == linked.frames
                and c.channels == channels for c, channels in ((linked, 2), (left, 1), (right, 1))),
            "Expected one stereo and two matching mono HPSS pairs")

    def source(clip):
        return song._source_block(clip.clip_id, clip.start+offset, frames).pcm

    dry = source(linked)
    for ch, clip in enumerate((left, right)):
        require(source(clip) == dry[ch::2], "Mono input differs from stereo channel")

    def solo(clip):
        return preview_solo(song, clip.clip_id, role, clip.start+offset, frames, pre_fader=True)

    stereo = solo(linked)
    a, b = solo(left), solo(right)
    pcm = tuple(x for i in range(0, 2*frames, 2) for x in (a.pcm[i], b.pcm[i]))
    independent = MixPreview(stereo.start, frames, song.rate, pcm, max(a.peak, b.peak))
    return ModePreview(stereo, independent)
