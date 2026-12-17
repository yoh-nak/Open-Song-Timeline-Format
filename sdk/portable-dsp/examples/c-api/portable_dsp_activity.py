# SPDX-License-Identifier: MIT
"""Inspect activity and rapid level rises without editing the selected PCM16 WAV."""

import argparse
from collections import deque
import hashlib
import json
import math
import struct
import wave

from pcm16_wav import _read_selection


def _blocks(raw, rate, per_second):
    # Derive each boundary from the origin, including at 22050 and 44100 Hz.
    total = len(raw) // 2
    for i in range((total * per_second + rate - 1) // rate):
        a = i * rate // per_second
        b = min(total, (i + 1) * rate // per_second)
        samples = struct.unpack_from(f"<{b-a}h", raw, 2*a)
        yield a, b, samples, sum(x*x for x in samples)


def _gate_settings(threshold, release, gap_ms, min_active_ms):
    if release is None:
        release = threshold
    if not (type(threshold) in (int, float) and type(release) in (int, float)
            and 0 < release <= threshold <= 1):
        raise ValueError("Expected linear RMS levels 0 < release <= threshold <= 1.")
    for value, minimum in ((gap_ms, 10), (min_active_ms, 0)):
        if type(value) is not int or not minimum <= value <= 60000:
            raise ValueError(f"Expected an integer interval from {minimum} to 60000 ms.")
    return release


def _regions(raw, rate, threshold, gap_ms, release=None, min_active_ms=0):
    """10 ms RMS gate. Only above-gate time counts toward minimum activity."""
    release = threshold if release is None else release
    first = last = None
    active = 0
    opened = False
    for a, b, _, energy in _blocks(raw, rate, 100):
        gate = release if opened else threshold
        opened = bool(energy) and energy >= (gate * 32768) ** 2 * (b - a)
        if not opened:
            continue
        if first is not None and (a - last) * 1000 >= gap_ms * rate:
            if active * 1000 >= min_active_ms * rate:
                yield first, last
            first, active = None, 0
        if first is None:
            first = a
        active += b - a
        last = b
    if first is not None and active * 1000 >= min_active_ms * rate:
        yield first, last


def _attacks(raw, rate, start, threshold, rise_db, spacing_ms):
    # Compare each 5 ms block to the preceding 20 ms, never to invented silence.
    history = deque(maxlen=4)
    previous = None
    ratio = 10 ** (rise_db / 10)
    for a, b, samples, energy in _blocks(raw, rate, 200):
        count = b - a
        if len(history) == 4 and energy and energy >= (threshold * 32768) ** 2 * count:
            ref_energy = sum(item[0] for item in history)
            ref_count = a - history[0][1]
            if (energy * ref_count >= ratio * ref_energy * count and
                    (previous is None or (a - previous) * 1000 >= spacing_ms * rate)):
                previous = a
                peak = max(range(count), key=lambda k: abs(samples[k]))
                yield dict(startFrame=start+a, endFrameExclusive=start+b, peakFrame=start+a+peak,
                           peak=abs(samples[peak])/32768, rms=math.sqrt(energy/count)/32768,
                           referenceRms=math.sqrt(ref_energy/ref_count)/32768,
                           riseDb=10*math.log10(energy*ref_count/(ref_energy*count)) if ref_energy else None)
        history.append((energy, a))


def analyze_activity_wav(source, *, channel=0, start_frame=0, frame_count=None, threshold=0.01,
                         release=None, gap_ms=300, min_active_ms=0, rise_db=9.0, spacing_ms=30):
    """Return independent activity intervals and attack candidates in source frames."""
    release = _gate_settings(threshold, release, gap_ms, min_active_ms)
    if not (type(rise_db) in (float, int) and 0 < rise_db <= 120):
        raise ValueError("Expected a positive rise of at most 120 dB.")
    if type(spacing_ms) is not int or not 5 <= spacing_ms <= 60000:
        raise ValueError("Expected an integer attack spacing from 5 to 60000 ms.")
    raw, rate, start, count = _read_selection(source, channel, start_frame, frame_count)
    regions = [dict(startFrame=start+a, endFrameExclusive=start+b)
               for a, b in _regions(raw, rate, threshold, gap_ms, release, min_active_ms)]
    return dict(resultVersion=1, engine="rms-activity-v1", channel=channel, sampleRateHz=rate,
                startFrame=start, endFrameExclusive=start+count, pcmSha256=hashlib.sha256(raw).hexdigest(),
                threshold=threshold, release=release, gapMs=gap_ms, minActiveMs=min_active_ms,
                riseDb=rise_db, spacingMs=spacing_ms, regions=regions,
                attacks=list(_attacks(raw, rate, start, threshold, rise_db, spacing_ms)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("--channel", type=int, default=0)
    parser.add_argument("--start-frame", type=int, default=0)
    parser.add_argument("--frame-count", type=int)
    parser.add_argument("--threshold", type=float, default=0.01)
    parser.add_argument("--release", type=float)
    parser.add_argument("--gap-ms", type=int, default=300)
    parser.add_argument("--min-active-ms", type=int, default=0)
    parser.add_argument("--rise-db", type=float, default=9.0)
    parser.add_argument("--spacing-ms", type=int, default=30)
    try:
        print(json.dumps(analyze_activity_wav(**vars(parser.parse_args())), allow_nan=False))
    except (ValueError, OSError, wave.Error) as error:
        parser.error(str(error))
