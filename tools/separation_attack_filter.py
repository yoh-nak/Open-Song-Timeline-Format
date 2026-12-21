"""Offline experiment on the first 40 ms of each pitch-comb span."""
# SPDX-License-Identifier: MIT
import math


def eligible(residual, channels, rate, note):
    """Require residual energy to reverse polarity one guide period later."""
    period = rate / note["frequency_hz"]
    start = note["start_frame"] * channels
    end = start + min(note["frames"], round(0.08 * rate)) * channels
    # A second odd delay rejects tones that only approximately invert
    # after one period. Silence and insufficient context abstain.
    for cycles, threshold in ((1, 0.7), (3, 0.3)):
        lag = round(cycles * period) * channels
        dot = energy = 0.0
        for i in range(start, end - lag):
            a, b = residual[i], residual[i + lag]
            dot += a*b
            energy += a*a + b*b
        if 2 * dot >= -threshold * energy:
            return False
    return True


def blend(data, tracks, channels, rate, guide):
    """Modify the two complete float tracks in place after successful rendering."""
    target, residual = tracks["pitched-target"], tracks["residual"]
    fade = math.ceil(rate * 0.003)
    window = round(rate * 0.040)
    for note in guide:
        start, length = note["start_frame"], note["frames"]
        period = rate / note["frequency_hz"]
        # Start with a forward three-tap average and smoothly center the filter as
        # the preceding period becomes available.
        for i in range(min(window, length - math.ceil(2 * period))):
            center = max(0.0, min(1.0, i / period - 1))
            amount = min(1.0, 4 * (window - i) / window,
                         (length - 1 - i - 2 * period) / period)
            edge = min(1.0, i / fade, (length - 1 - i) / fade)
            for ch in range(channels):
                at = (start + i) * channels + ch
                value = 0.0
                for k, weight in enumerate((center, 1 + center, 2 - center, 1 - center)):
                    if not weight:
                        continue
                    pos = i + (k - 1) * period
                    frame = math.floor(pos)
                    frac = pos - frame
                    index = (start + frame) * channels + ch
                    sample = data[index]
                    if frac:
                        sample += frac * (data[index + channels] - sample)
                    value += weight * sample
                target[at] += amount * (edge * value / (4 * 32768) - target[at])
                residual[at] = data[at] / 32768 - target[at]
