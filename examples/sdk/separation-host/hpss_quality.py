"""Offline HPSS measurements from three verified, saved mono pairs."""
# SPDX-License-Identifier: MIT
import math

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
    require(song.rate == 48000 and type(block) is int and 1 <= block <= 65536,
            "Expected 48 kHz and block size 1..65536")
    revision = song.revision
    ids = harmonic_id, percussive_id, mix_id
    clips = {p.clip_id: p for p in song.placements}
    require(len(set(ids)) == 3 and all(k in clips for k in ids), "Expected three clips")
    h, p, mix = (clips[k] for k in ids)
    n = mix.frames
    require(all(c.roles == ("harmonic", "percussive") and c.channels == 1 and c.frames == n
                for c in (h, p, mix)), "Expected equal-length mono HPSS pairs")
    hits = tuple(hit_frames)
    require(hits and all(type(t) is int and 240 <= t <= n-960 for t in hits)
            and all(b-a >= 1200 for a, b in zip(hits, hits[1:])), "Invalid attack windows")

    def check():
        checkpoint()
        require(song.revision == revision, "Edited during HPSS measurement")

    eh = ep = leak_h = leak_p = err_h = err_p = 0.0
    for pos in range(0, n, block):
        check()
        size = min(block, n-pos)
        a, b, x = (_dry(song, c, pos, size) for c in (h, p, mix))
        require(all(u+v == w for u, v, w in zip(a, b, x)), "PCM16 mix differs from references")
        eh += _energy(a)
        ep += _energy(b)
        leak_p += _energy(_role(song, h, "percussive", pos, size))
        leak_h += _energy(_role(song, p, "harmonic", pos, size))
        err_h += _energy(y-u for y, u in zip(_role(song, mix, "harmonic", pos, size), a))
        err_p += _energy(y-v for y, v in zip(_role(song, mix, "percussive", pos, size), b))
    attacks = []
    for t in hits:
        check()
        attacks.append(_attack(_dry(song, p, t-240, 1200),
                               _role(song, mix, "percussive", t-240, 1200), t))
    check()
    return dict(rate_hz=song.rate, frames=n,
                solo_harmonic_into_percussive_db=_db(leak_p, eh),
                solo_percussive_into_harmonic_db=_db(leak_h, ep),
                mix_harmonic_error_db=_db(err_h, eh),
                mix_percussive_error_db=_db(err_p, ep), attacks=attacks)
