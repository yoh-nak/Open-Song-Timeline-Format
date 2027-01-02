# SPDX-License-Identifier: MIT
"""Offline stereo metrics on an arbitrary contiguous source-frame selection."""
from math import log10, sqrt

from analysis import identity, integer
from onset_ms_pcm import _snapshot
from onset_ms_ticks import _map_frames
from pcm16_wav import _read_pcm_blocks


def measure_stereo_selection(wav, *, start=0, end=None, frames_per_window=None,
                             score=None, origin=None, expected_source_id=None):
    """Measure [start, end) once, optionally reporting individual windows and score ticks."""
    if (score is None) != (origin is None):
        raise ValueError("Supply both score and frame-zero Source Tick, or neither")
    if frames_per_window is not None:
        integer(frames_per_window, 1, 2**31-1)
    with _snapshot(wav) as (stream, digest, rate, width):
        if expected_source_id is not None and expected_source_id != digest:
            raise ValueError("Unexpected WAV source ID")
        total = stream.getnframes()
        integer(start, 0, total)
        end = total if end is None else integer(end, start, total)
        count = end-start
        step = frames_per_window or max(count, 1)
        if (count+step-1)//step > 4096:
            raise ValueError("More than 4096 stereo windows")

        mapping = ticks = None
        if score is not None:
            boundaries = [*range(start, end, step), end]
            mapping, ticks = _map_frames(score, origin, rate, boundaries)

        windows = []
        ll = rr = lr = 0
        if count:
            stream.setpos(start)
        for pos in range(start, end, step):
            length = min(step, end-pos)
            left, right, cross = _stereo_sums(stream, width, length)
            ll += left
            rr += right
            lr += cross
            if frames_per_window is not None:
                values = _stereo_result(width, length, left, right, cross, include_mono=True)
                windows.append(dict(startFrame=pos, frames=length, **values))

        # Sum sample energies, not window ratios. An empty range has no measurement.
        summary = _stereo_result(width, count, ll, rr, lr, include_mono=True) if count else None
        result = dict(contract="stereo-selection/1", measurement="stereo-rms-zero-lag-dc/1",
                      sourceId=digest, sourceFrames=total, sampleRate=rate, sampleBits=8*width,
                      layout=["L", "R"], requestedFrames=[start, end], processedFrames=[start, end],
                      pendingFrames=None, framesPerWindow=frames_per_window, windows=windows,
                      summary=summary, mapping=mapping, sourceTicks=ticks)
        return dict(result, resultId=identity(result))


def _stereo_sums(stream, width, count):
    # PCM16/24 are exactly representable by the shared decoder. Accumulate in
    # integer units to retain a one-bit side signal even under full-scale mid.
    scale = 1 << (8*width-1)
    ll = rr = lr = frames = 0
    for block in _read_pcm_blocks(stream, count, width, 2, 4096):
        for left, right in zip(block[::2], block[1::2], strict=True):
            lval, rval = int(left*scale), int(right*scale)
            ll += lval*lval
            rr += rval*rval
            lr += lval*rval
        frames += len(block)//2
    if frames != count:
        raise ValueError("Incomplete stereo measurement window")
    return ll, rr, lr


def _stereo_result(width, count, ll, rr, lr, *, include_mono):
    scale = 1 << (8*width-1)
    mid = ll + rr + 2*lr
    side = ll + rr - 2*lr
    total = mid + side
    correlation = max(-1., min(1., lr / sqrt(ll*rr))) if ll and rr else None
    result = dict(leftRms=sqrt(ll/count)/scale, rightRms=sqrt(rr/count)/scale,
                  midRms=sqrt(mid/count)/(2*scale), sideRms=sqrt(side/count)/(2*scale),
                  correlation=correlation, sidePowerFraction=side/total if total else None)
    if include_mono:
        # Use the exact half-sum energy. Subtracting a rounded side fraction
        # from one could hide a weak residual near complete cancellation.
        retained = mid/total if total else None
        status = "silent" if not total else "cancelled" if not mid else "measured"
        divisor = 4*count*scale*scale
        result["monoFoldDown"] = dict(
            method="half-sum/1", status=status, channelMeanPower=total/divisor,
            monoPower=mid/divisor, retained=retained,
            changeDb=10*log10(retained) if mid else None)
    return result
