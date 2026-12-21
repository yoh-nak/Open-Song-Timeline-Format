"""Bounded pitch search using agreement among upper harmonics."""
# SPDX-License-Identifier: MIT
import math


def power(samples, omega):
    # Goertzel recurrence for a single frequency, including fractional bins.
    coeff = 2 * math.cos(omega)
    a = b = 0.0
    for x in samples:
        a, b = x + coeff * a - b, a
    return max(0.0, a*a + b*b - coeff*a*b)


def peaks(data, channels, rate, start, length, hz):
    size = min(length, rate // 5)
    if size * hz < 16 * rate:
        return []
    at = (start + (length - size) // 2) * channels
    window = [math.sin(math.pi * i / size)**2 for i in range(size)]
    signals = []
    energy = 0.0
    for ch in range(channels):
        samples = data[at+ch:at+ch+size*channels:channels]
        energy += sum(w*x*x for w, x in zip(window, samples))
        signals.append([w*x for w, x in zip(window, samples)])
    if not energy:
        return []
    result = []
    for order in range(2, 9):
        if order * hz * 2**(64/1200) >= rate / 2:
            break
        # Keep the grid within one spectral bin even at high orders.
        step = min(5, max(0.5, int(1600 * rate / (size * order * hz))))
        radius = math.ceil(60 / step)
        scores = []
        for index in range(-radius, radius + 1):
            cents = step * index
            omega = math.tau * order * hz * 2**(cents/1200) / rate
            scores.append(4 * sum(power(s, omega) for s in signals) / (size * energy))
        i = scores.index(max(scores))
        if i == 0 or i == len(scores)-1 or scores[i] < 0.002:
            continue
        left, mid, right = scores[i-1:i+2]
        curvature = 2*mid - left - right
        if curvature > 0:
            offset = step * (i - radius + 0.5 * (right - left) / curvature)
            # Compare the original guide with the strongest local peak.
            # Inside the Hann main lobe a single tone can explain both.
            bins = abs(2**(offset / 1200) - 1) * order * hz * size / rate
            competing = bins >= 2.0 and scores[radius] >= 0.0625 * mid
            result.append((order, offset, competing))
    return result


def harmonic_frequency(data, channels, rate, start, length, hz):
    """Keep the request unless three or more upper harmonics agree."""
    candidates = peaks(data, channels, rate, start, length, hz)
    if len(candidates) < 3 or math.gcd(*(k for k, _, _ in candidates)) != 1:
        return hz
    # Two resolved partials still supporting the guide are enough to
    # abstain, even when a louder harmonic series wins every peak.
    if sum(competing for _, _, competing in candidates) >= 2:
        return hz
    offsets = sorted(c for _, c, _ in candidates)
    if offsets[-1] - offsets[0] > 8:
        return hz
    mid = len(offsets) // 2
    cents = (offsets[mid] + offsets[-mid-1]) / 2
    if not 6 <= abs(cents) <= 50:
        return hz
    return min(1600, max(50, hz * 2**(cents/1200)))
