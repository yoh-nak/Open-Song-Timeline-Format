# SPDX-License-Identifier: MIT
"""Bind stereo review groups to exact WAV bytes and return original PCM slices."""
from contextlib import contextmanager
from io import BytesIO
from struct import pack_into
import sys
import wave

from analysis import bounded, identity, integer, sha
from onset_ms_alerts import ZERO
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
    with _snapshot(path) as snapshot:
        return _review(snapshot, hz, count, start=start, end=end, pre_frames=pre_frames,
                       post_frames=post_frames, **settings)


def _review(snapshot, hz, count, *, start, end, pre_frames, post_frames, **settings):
    wav, digest, rate, width = snapshot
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
    with _snapshot(path) as snapshot:
        return _clip(snapshot, group)


def _clip(snapshot, group):
    wav, digest, rate, width = snapshot
    start, end = _selection(group, digest, rate, wav.getnframes())
    return _pcm_range(snapshot, start, end)


def _pcm_range(snapshot, start, end):
    wav, digest, rate, width = snapshot
    if not 0 <= start < end <= wav.getnframes():
        raise ValueError("Invalid PCM frame range")
    wav.setpos(start)
    pcm = wav.readframes(end-start)
    if len(pcm) != (end-start)*2*width:
        raise ValueError("Incomplete selection")
    if sys.byteorder == "big":
        pcm = b"".join(pcm[i:i+width][::-1] for i in range(0, len(pcm), width))
    return dict(sourceId=digest, frames=[start, end], sampleRate=rate,
                sampleBits=width*8, layout=["L","R"], pcm=pcm)


def _mono_preview(clip):
    """Encode the arithmetic half-sum of verified PCM16/24 as normalized float32 LE."""
    start, end = clip["frames"]
    bits = clip["sampleBits"]
    width = bits//8
    # Even the sum of two signed 24-bit samples fits binary32 precision.
    # Divide by twice the full-scale integer to avoid rounding half an LSB.
    scale = 1 << bits
    data = clip["pcm"]
    output = bytearray(4*(end-start))
    for frame, pos in enumerate(range(0, len(data), 2*width)):
        left = int.from_bytes(data[pos:pos+width], "little", signed=True)
        right = int.from_bytes(data[pos+width:pos+2*width], "little", signed=True)
        pack_into("<f", output, frame*4, (left+right)/scale)
    return dict(sourceId=clip["sourceId"], frames=[start, end], sampleRate=clip["sampleRate"],
                layout=["M"], sampleBits=32, sampleFormat="float32le", method="half-sum/1",
                pcm=bytes(output))


def _record(snapshot, hz, count, *, start=0, end=None, pre_frames=0, post_frames=0,
            windows=None, duration_ms=None, min_power=0., enter=-ZERO, release=-ZERO):
    if type(hz) not in (int, float) or not 330 <= hz <= 700:
        raise ValueError("Expected a candidate frequency in 330–700 Hz")
    conditions = dict(hz=hz, count=count, start=start, end=end, pre_frames=pre_frames,
                      post_frames=post_frames, windows=windows, duration_ms=duration_ms,
                      min_power=min_power, enter=enter, release=release)
    report = _review(snapshot, **conditions)
    body = dict(contract="stereo-wav-review/1", conditions=conditions, report=report)
    return dict(body, reviewId=identity(body))


def review_record(path, hz, count, **settings):
    """Create a replayable JSON record, including settings even without alerts."""
    with _snapshot(path) as snapshot:
        return _record(snapshot, hz, count, **settings)


def recheck_wav(path, record, *, group_index=None, expected_id=None):
    """Recompute the entire record; optionally extract a clip from that same snapshot."""
    with _snapshot(path) as snapshot:
        current = _recheck_snapshot(snapshot, record, expected_id)
        clip = None
        if group_index is not None:
            groups = current["report"]["groups"]
            integer(group_index, 0, len(groups)-1)
            clip = _clip(snapshot, groups[group_index])
        return dict(reviewId=current["reviewId"], report=current["report"], clip=clip)


def _recheck_snapshot(snapshot, record, expected_id=None):
    if not isinstance(record, dict) or record.get("contract") != "stereo-wav-review/1":
        raise ValueError("Unsupported stereo review record")
    try:
        body = {k: record[k] for k in ("contract", "conditions", "report")}
        if set(record) != {*body, "reviewId"} or record["reviewId"] != identity(body):
            raise ValueError("Stereo review record changed")
        if expected_id is not None and expected_id != record["reviewId"]:
            raise ValueError("Unexpected stereo review ID")
        if body["report"]["sourceId"] != snapshot[1]:
            raise ValueError("WAV identity changed")
        current = _record(snapshot, **body["conditions"])
        if current["reviewId"] != record["reviewId"]:
            raise ValueError("Recomputed stereo review does not match")
        return current
    except (KeyError, TypeError, OverflowError) as exc:
        raise ValueError("Invalid stereo review record") from exc
