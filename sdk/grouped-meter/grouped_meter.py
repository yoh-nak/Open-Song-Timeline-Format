# SPDX-License-Identifier: MIT
"""Plan one explicitly grouped bar in integer ticks."""


def group_spans(ppq, numerator, denominator, groups):
    """Return (offset, duration) pairs relative to the start of the bar."""
    if (not all(type(n) is int for n in (ppq, numerator, denominator))
            or not 1 <= ppq <= 0x1fffffff or (numerator, denominator) not in ((5, 4), (7, 8))
            or 4 * ppq % denominator):
        raise ValueError("Expected 5/4 or 7/8 with integral ticks per unit")
    if (not isinstance(groups, list) or len(groups) not in (2, 3)
            or any(type(n) is not int or n not in (2, 3) for n in groups)
            or sum(groups) != numerator):
        raise ValueError("Groups of two or three must fill the bar exactly")
    unit = 4 * ppq // denominator
    spans = []
    cursor = 0
    for length in groups:
        spans.append((cursor, length * unit))
        cursor += length * unit
    return spans
