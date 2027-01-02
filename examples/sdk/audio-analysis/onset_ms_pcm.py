# SPDX-License-Identifier: MIT
"""Bind stereo review groups to exact WAV bytes and return original PCM slices."""
from contextlib import contextmanager
from io import BytesIO
import sys
import wave

from analysis import bounded, integer, sha
from pcm16_wav import _read_pcm_blocks, _validate_pcm_chunks
from onset_ms_correlation import LONG
from onset_ms_alert_review import StereoAlertReview
from onset_ms_auditions import _span, group_auditions


@contextmanager
def _snapshot(path):
    data = bounded(path, 64 << 20)
    if len(data) < 12 or int.from_bytes(data[4:8], "little") + 8 != len(data):
        raise ValueError("Invalid RIFF length")
    with BytesIO(data) as stream, wave.open(stream, "rb") as wav:
        rate, width = wav.getframerate(), wav.getsampwidth()
        if rate not in (44100, 48000) or wav.getnchannels() != 2 or width not in (2, 3):
            raise ValueError("Expected 44100/48000 Hz stereo PCM16 or packed PCM24")
        _validate_pcm_chunks(stream, width, 2, rate)
        if stream.tell() + wav.getnframes()*2*width > len(data):
            raise ValueError("Truncated PCM data")
        yield wav, sha(data), rate, width


def review_wav(path, hz, count, *, start=0, end=None, pre_frames=0, post_frames=0,
               **settings):
    """Read one contiguous selection. Positions always reference the full WAV."""
    with _snapshot(path) as (wav, digest, rate, width):
        total = wav.getnframes()
        integer(start, 0, total-1)
        end = total if end is None else integer(end, start+1, total)
        meter = StereoAlertReview(digest, hz, count, sample_rate=rate, **settings)
        wav.setpos(start)

        def rows():
            pos = start
            for samples in _read_pcm_blocks(wav, end-start, width, 2, 4096):
                yield meter.process(samples[::2], samples[1::2], pos)
                pos += len(samples)//2
            yield meter.reset("stop")

        groups = group_auditions(rows(), pre_frames=pre_frames, post_frames=post_frames)
        stop = end - (end-start) % LONG
        return dict(sourceId=digest, sampleRate=rate, sampleBits=width*8, layout=["L","R"],
                    requestedFrames=[start, end], processedFrames=[start, stop],
                    pendingFrames=[stop, end] if stop < end else None, groups=groups)


def _selection(group, digest, rate, total):
    if group["sourceId"] != digest or group["sampleRate"] != rate:
        raise ValueError("WAV identity or rate changed")
    lo, hi = _span(group["auditionFrames"])
    if not group["evidence"] or hi > total:
        raise ValueError("Missing evidence or range outside WAV")
    covered = None
    for item in group["evidence"]:
        a, b = _span(item["reviewFrames"])
        if covered is None and a != lo:
            raise ValueError("Evidence must start at the audition boundary")
        if (item["sourceId"] != digest or item["sampleRate"] != rate
                or item["candidateHz"] != group["candidateHz"]
                or a < lo or (covered is not None and a >= covered)
                or (a-lo) % LONG or (b-lo) % LONG):
            raise ValueError("Inconsistent audition evidence")
        covered = b if covered is None else max(covered, b)
    if covered != hi:
        raise ValueError("Evidence does not cover audition")
    context = {"contextFrames", "measuredFrames", "requestedPreFrames", "requestedPostFrames",
               "appliedPreFrames", "appliedPostFrames"}
    if context.intersection(group) and not context.issubset(group):
        raise ValueError("Incomplete context fields")
    if "contextFrames" not in group:
        return lo, hi
    first, last = _span(group["measuredFrames"])
    pre, post = group["requestedPreFrames"], group["requestedPostFrames"]
    if (not first <= lo < hi <= last <= total
            or any(type(n) is not int or n < 0 for n in (pre, post))
            or any((v-first) % LONG for v in (lo, hi, last))):
        raise ValueError("Invalid measured context")
    start, end = _span(group["contextFrames"])
    if (start != max(first, lo-pre) or end != min(last, hi+post)
            or group["appliedPreFrames"] != lo-start or group["appliedPostFrames"] != end-hi):
        raise ValueError("Context does not match measured range")
    return start, end


def audition_pcm(path, group):
    """Return interleaved little-endian stereo PCM, without a WAV header."""
    with _snapshot(path) as (wav, digest, rate, width):
        start, end = _selection(group, digest, rate, wav.getnframes())
        wav.setpos(start)
        pcm = wav.readframes(end-start)
        if len(pcm) != (end-start)*2*width:
            raise ValueError("Incomplete selection")
        if sys.byteorder == "big":
            pcm = b"".join(pcm[i:i+width][::-1] for i in range(0, len(pcm), width))
        return dict(sourceId=digest, frames=[start, end], sampleRate=rate,
                    sampleBits=width*8, layout=["L","R"], pcm=pcm)
