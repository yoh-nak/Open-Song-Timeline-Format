"""Bounded pitch search using agreement among upper harmonics."""
# SPDX-License-Identifier: MIT
import cmath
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


def competing_motion(data, channels, rate, start, size, requested, candidate, peaks):
    """Test whether the original guide explains variation around the candidate."""
    width = size // 3
    window = [math.sin(math.pi * i / width)**2 for i in range(width)]
    offsets = [i * (size - width) // 4 for i in range(5)]
    total = variation = explained = 0.0
    for order, _, _ in peaks:
        omega = math.tau * order * candidate / rate
        delta = math.tau * order * (requested - candidate) / rate
        kernel = [w * cmath.exp(-1j * omega * i) for i, w in enumerate(window)]
        # In the candidate's phase frame its contribution is constant. The
        # requested partial rotates at delta. Remove the constant from both.
        basis = [cmath.exp(1j * delta * n) for n in offsets]
        mean = sum(basis) / len(basis)
        basis = [z - mean for z in basis]
        norm = sum(abs(z)**2 for z in basis)
        if not norm:
            continue
        for ch in range(channels):
            values = []
            for n in offsets:
                at = (start + n) * channels + ch
                pcm = data[at:at+width*channels:channels]
                values.append(cmath.exp(-1j * omega * n) * sum(x*z for x, z in zip(pcm, kernel)))
            total += sum(abs(z)**2 for z in values)
            mean = sum(values) / len(values)
            residual = [z - mean for z in values]
            variation += sum(abs(z)**2 for z in residual)
            projection = sum(a.conjugate() * z for a, z in zip(basis, residual))
            explained += abs(projection)**2 / norm
    # Ignore minor fluctuations. Abstain when the requested series accounts
    # for most of a material change in complex amplitude.
    return variation > 0.02 * total and explained > 0.5 * variation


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
    candidate = min(1600, max(50, hz * 2**(cents/1200)))
    size = min(length, rate // 5)
    if competing_motion(data, channels, rate, start + (length - size) // 2,
                        size, hz, candidate, candidates):
        return hz
    return candidate
