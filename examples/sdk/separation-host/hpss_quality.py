"""Offline HPSS measurements from three verified, saved mono or stereo pairs."""
# SPDX-License-Identifier: MIT
import math
from dataclasses import dataclass

from track_set import require
from wav_host import uninterrupted


def _db(energy, reference):
    # JSON null represents zero output energy (minus infinity dB).
    require(reference > 0, "Silent reference")
    return 10 * math.log10(energy / reference) if energy else None


def _energy(pcm):
    return math.fsum(x*x for x in pcm)


def _role(song, clip, role, offset, count):
    part, = song.read(clip.start + offset, count, only=(clip.clip_id, role))
    return part.pcm


def _dry(song, clip, offset, count):
    return song._source_block(clip.clip_id, clip.start + offset, count).pcm


def _attack(reference, actual, frame):
    # Both windows run from 5 ms before the annotation through 20 ms after.
    ref = max(range(len(reference)), key=lambda i: abs(reference[i]))
    got = max(range(len(actual)), key=lambda i: abs(actual[i]))
    peak = _db(actual[got]**2, reference[ref]**2)
    return dict(frame=frame, peak_shift_frames=got-ref if peak is not None else None,
                peak_change_db=peak,
                first_10ms_energy_change_db=_db(_energy(actual[240:720]),
                                                _energy(reference[240:720])))


def measure_hpss(song, harmonic_id, percussive_id, mix_id, hit_frames, *,
                 block=65536, checkpoint=uninterrupted):
    """Compare source-relative frames, ignoring placement offsets and mixer controls."""
    return _measure(song, (harmonic_id, percussive_id, mix_id), (hit_frames,), block, checkpoint)[0]


def measure_hpss_stereo(song, harmonic_id, percussive_id, mix_id, left_hits, right_hits, *,
                        block=65536, checkpoint=uninterrupted):
    """Return independent left/right metrics from the same stereo separation."""
    left, right = _measure(song, (harmonic_id, percussive_id, mix_id),
                           (left_hits, right_hits), block, checkpoint)
    return dict(left=left, right=right)


@dataclass
class _Energy:
    harmonic: float = 0.0
    percussive: float = 0.0
    into_p: float = 0.0
    into_h: float = 0.0
    error_h: float = 0.0
    error_p: float = 0.0


def _inputs(song, ids, annotations, channels, block, checkpoint):
    require(song.rate == 48000 and type(block) is int and 1 <= block <= 65536,
            "Expected 48 kHz and block size 1..65536")
    revision = song.revision
    clips = {p.clip_id: p for p in song.placements}
    require(len(set(ids)) == len(ids) and all(k in clips for k in ids), "Expected distinct clips")
    selected = tuple(clips[k] for k in ids)
    n = selected[0].frames
    require(all(c.roles == ("harmonic", "percussive") and c.channels == channels and c.frames == n
                for c in selected), "Expected equal-length HPSS pairs with matching channels")
    windows = [tuple(seq) for seq in annotations]
    for hits in windows:
        require(hits and all(type(t) is int and 240 <= t <= n-960 for t in hits)
                and all(b-a >= 1200 for a, b in zip(hits, hits[1:])), "Invalid attack windows")

    def check():
        checkpoint()
        require(song.revision == revision, "Edited during HPSS measurement")

    return selected, windows, check


def measure_hpss_interaction(song, baseline_id, variant_id, fixed_side, hit_frames, *,
                             block=65536, checkpoint=uninterrupted):
    """Compare a fixed input channel across two stereo HPSS runs, before mixer controls."""
    require(fixed_side in ("left", "right"), "Expected left or right")
    ch = 0 if fixed_side == "left" else 1
    clips, (hits,), check = _inputs(song, (baseline_id, variant_id), (hit_frames,),
                                   2, block, checkpoint)
    base = clips[0]
    n = base.frames
    energy = 0.0
    delta = {role: 0.0 for role in base.roles}
    for pos in range(0, n, block):
        check()
        size = min(block, n-pos)
        a, b = (_dry(song, c, pos, size)[ch::2] for c in clips)
        require(a == b, "Fixed channel differs between inputs")
        energy += _energy(a)
        for role in base.roles:
            x, y = (_role(song, c, role, pos, size)[ch::2] for c in clips)
            delta[role] += _energy((v-u) for u, v in zip(x, y))
    attacks = []
    for t in hits:
        check()
        ref, actual = (_role(song, c, "percussive", t-240, 1200)[ch::2] for c in clips)
        attacks.append(_attack(ref, actual, t))
    check()
    return dict(rate_hz=song.rate, frames=n, fixed_side=fixed_side,
                delta_db={role: _db(value, energy) for role, value in delta.items()},
                attacks=attacks)


def _measure(song, ids, annotations, block, checkpoint):
    channels = len(annotations)
    (h, p, mix), windows, check = _inputs(song, ids, annotations, channels, block, checkpoint)
    n = mix.frames
    totals = [_Energy() for _ in windows]
    for pos in range(0, n, block):
        check()
        size = min(block, n-pos)
        a, b, x = (_dry(song, c, pos, size) for c in (h, p, mix))
        require(all(u+v == w for u, v, w in zip(a, b, x)), "PCM16 mix differs from references")
        hp = _role(song, h, "percussive", pos, size)
        ph = _role(song, p, "harmonic", pos, size)
        mh = _role(song, mix, "harmonic", pos, size)
        mp = _role(song, mix, "percussive", pos, size)
        for ch, sums in enumerate(totals):
            indices = range(ch, len(x), channels)
            sums.harmonic += _energy(a[ch::channels])
            sums.percussive += _energy(b[ch::channels])
            sums.into_p += _energy(hp[ch::channels])
            sums.into_h += _energy(ph[ch::channels])
            sums.error_h += _energy(mh[i]-a[i] for i in indices)
            sums.error_p += _energy(mp[i]-b[i] for i in indices)
    reports = []
    for ch, hits in enumerate(windows):
        sums = totals[ch]
        attacks = []
        for t in hits:
            check()
            ref = _dry(song, p, t-240, 1200)[ch::channels]
            actual = _role(song, mix, "percussive", t-240, 1200)[ch::channels]
            attacks.append(_attack(ref, actual, t))
        reports.append(dict(rate_hz=song.rate, frames=n,
                            solo_harmonic_into_percussive_db=_db(sums.into_p, sums.harmonic),
                            solo_percussive_into_harmonic_db=_db(sums.into_h, sums.percussive),
                            mix_harmonic_error_db=_db(sums.error_h, sums.harmonic),
                            mix_percussive_error_db=_db(sums.error_p, sums.percussive),
                            attacks=attacks))
    check()
    return reports
