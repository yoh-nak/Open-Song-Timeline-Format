# SPDX-License-Identifier: MIT
"""Project a step-tempo Source Tick clock into rational audio frames."""

from bisect import bisect_right
from fractions import Fraction


def source_frame_clock(tempos, ppq, sample_rate):
    starts = [change["at"] for change in tempos]
    if not starts or starts[0] != 0 or any(left >= right for left, right in zip(starts, starts[1:])):
        raise ValueError("Expected increasing tempo changes starting at Source Tick zero.")
    bpms = [Fraction(change["bpm"]) for change in tempos]
    if ppq <= 0 or any(bpm <= 0 for bpm in bpms):
        raise ValueError("PPQ and every tempo must be positive.")
    rates = [Fraction(60 * sample_rate, ppq) / bpm for bpm in bpms]
    offsets = [Fraction(0)]
    for index, (left, right) in enumerate(zip(starts, starts[1:])):
        offsets.append(offsets[-1] + (right - left) * rates[index])

    def frame_at(tick):
        index = bisect_right(starts, tick) - 1
        return offsets[index] + (tick - starts[index]) * rates[index]

    return frame_at
