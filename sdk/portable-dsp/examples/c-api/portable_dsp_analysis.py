# SPDX-License-Identifier: MIT
"""Offline Audio Analysis preview for one selected channel of normalized PCM."""

from collections import OrderedDict
import hashlib
import math
import struct

ENGINE = "yin-cmnd-v1"
MAX_WINDOW_FRAMES = 4096
MAX_LAG_FRAMES = 1024
PERIODICITY_THRESHOLD = 0.15
RMS_FLOOR = 0.001


def _estimate(samples, first_lag, last_lag):
    """Find the first sufficiently periodic trough in a normalized difference curve."""
    mean = sum(samples) / len(samples)
    rms = math.sqrt(sum((value - mean) ** 2 for value in samples) / len(samples))
    if rms < RMS_FLOOR:
        return None, None, "below-level-floor"

    # Compare the same number of sample pairs at every lag, including neighbors
    # of the search bounds needed for interpolation.
    comparison_frames = len(samples) - last_lag - 1
    reference = samples[:comparison_frames]
    curve = [1.0]
    total = 0.0
    for lag in range(1, last_lag + 2):
        shifted = samples[lag:lag + comparison_frames]
        difference = sum((a - b) ** 2 for a, b in zip(reference, shifted, strict=True))
        total += difference
        curve.append(lag * difference / total if total else 1.0)

    for lag in range(first_lag, last_lag + 1):
        left, center, right = curve[lag - 1:lag + 2]
        if center < PERIODICITY_THRESHOLD and center < left and center <= right:
            offset = (left - right) / (2.0 * (left - 2.0 * center + right))
            return lag + offset, 1.0 - center, None
    return None, None, "no-periodic-candidate"


class PcmWindowCache:
    """Caller-owned offline LRU for a single worker. Never retains source samples."""

    def __init__(self, capacity=64):
        if type(capacity) is not int or not 1 <= capacity <= 4096:
            raise ValueError("capacity must be an integer from 1 to 4096.")
        self._capacity = capacity
        self._entries = OrderedDict()
        self.hits = self.misses = 0

    def _lookup(self, key):
        if key not in self._entries:
            self.misses += 1
            return None
        self._entries.move_to_end(key)
        self.hits += 1
        return self._entries[key].copy()

    def _store(self, key, result):
        # All fields in the v1 window report are scalars.
        self._entries[key] = result.copy()
        if len(self._entries) > self._capacity:
            self._entries.popitem(last=False)


def analyze_pcm_window(samples, *, sample_rate_hz, start_frame, channel=0,
                       min_hz=80.0, max_hz=1000.0, cache=None):
    """Measure levels and dominant pitch. The caller slices one channel before calling."""
    if type(sample_rate_hz) is not int or not 1 <= sample_rate_hz <= 2**32 - 1:
        raise ValueError("Expected a positive uint32 sample rate in Hz.")
    if any(type(value) is not int or value < 0 for value in (start_frame, channel)):
        raise ValueError("Source frame and channel must be nonnegative integers.")
    if not (type(min_hz) in (int, float) and type(max_hz) in (int, float)
            and 1 <= min_hz < max_hz <= sample_rate_hz / 4):
        raise ValueError("Expected 1 <= min_hz < max_hz <= sample_rate_hz / 4.")
    first_lag = math.floor(sample_rate_hz / max_hz)
    last_lag = math.ceil(sample_rate_hz / min_hz)
    if last_lag > MAX_LAG_FRAMES or not 3 * last_lag + 1 <= len(samples) <= MAX_WINDOW_FRAMES:
        raise ValueError("Pitch range or window exceeds the analysis budget or window is too short.")
    values = tuple(samples)
    if any(type(x) not in (int, float) or not -1 <= x <= 1 for x in values):
        raise ValueError("Expected finite PCM samples in [-1, 1].")

    if cache is not None:
        if not isinstance(cache, PcmWindowCache):
            raise TypeError("cache must be a PcmWindowCache or None.")
        # Hash the same snapshot used by the estimator, independent of WAV packing.
        digest = hashlib.sha256(struct.pack(f"<{len(values)}d", *values)).digest()
        key = (ENGINE, sample_rate_hz, start_frame, channel, len(values),
               type(min_hz), min_hz, type(max_hz), max_hz, digest)
        cached = cache._lookup(key)
        if cached is not None:
            return cached

    lag, periodicity, reason = _estimate(values, first_lag, last_lag)
    pitch = sample_rate_hz / lag if lag is not None else None
    if pitch is not None and not min_hz <= pitch <= max_hz:
        pitch, periodicity, reason = None, None, "outside-pitch-range"
    result = {
        "resultVersion": 1,
        "engine": ENGINE,
        "sampleRateHz": sample_rate_hz,
        "channel": channel,
        "startFrame": start_frame,
        "endFrameExclusive": start_frame + len(values),
        "minHz": min_hz,
        "maxHz": max_hz,
        "peak": max(map(abs, values)),
        "rms": math.sqrt(sum(x * x for x in values) / len(values)),
        "pitchHz": pitch,
        "periodicity": periodicity,
        "reason": reason,
    }
    if cache is not None:
        cache._store(key, result)
    return result
