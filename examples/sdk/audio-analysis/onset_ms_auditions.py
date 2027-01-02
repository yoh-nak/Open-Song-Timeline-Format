# SPDX-License-Identifier: MIT
"""Group completed review intervals for audition without changing alert evidence."""
from copy import deepcopy

from onset_ms_correlation import LONG, ORDERS

_SETTINGS = ("sourceId", "sampleRate", "candidateHz", "consecutive", "enter",
             "release", "minPower", "windows", "durationMs")


def _span(frames):
    if (not isinstance(frames, (tuple, list)) or len(frames) != 2
            or any(type(v) is not int for v in frames)
            or not 0 <= frames[0] < frames[1]):
        raise ValueError("Expected a nonempty source frame range")
    return frames


def _groups(settings, index, evidence):
    # An interval can close after a later-starting one, even in a single block.
    current = None
    for item in sorted(evidence, key=lambda v: (*v["reviewFrames"], v["order"])):
        start, end = item["reviewFrames"]
        if current is None or start >= current["auditionFrames"][1]:
            if current is not None:
                yield current
            current = dict(settings, passIndex=index, auditionFrames=[start, end], evidence=[])
        else:
            current["auditionFrames"][1] = max(current["auditionFrames"][1], end)
        current["evidence"].append(item)
    if current is not None:
        yield current


def _check_context(pre_frames, post_frames):
    if any(type(n) is not int or n < 0 for n in (pre_frames, post_frames)):
        raise ValueError("Expected nonnegative integer context lengths in source frames")


def _audition_context(lo, hi, first, end, pre_frames, post_frames):
    """Clip optional source-frame margins to one measured pass."""
    if not (pre_frames or post_frames):
        return {}
    left = max(first, lo - pre_frames)
    right = min(end, hi + post_frames)
    return dict(contextFrames=[left, right], measuredFrames=[first, end],
                requestedPreFrames=pre_frames, requestedPostFrames=post_frames,
                appliedPreFrames=lo - left, appliedPostFrames=right - hi)


def group_auditions(rows, *, pre_frames=0, post_frames=0):
    """Add optional audition context within each contiguous pass of measured audio."""
    _check_context(pre_frames, post_frames)

    def finish_pass():
        # Wait for the pass boundary: later blocks may provide post-roll.
        for group in _groups(settings, index, evidence):
            if pre_frames or post_frames:
                group.update(_audition_context(*group["auditionFrames"], first, end,
                                               pre_frames, post_frames))
            groups.append(group)

    groups, evidence = [], []
    settings = first = end = None
    index = 0
    for row in rows:
        config = {key: row[key] for key in _SETTINGS}
        reset = "interrupted" in row
        processed = None if reset else row["processedFrames"]
        if processed is not None:
            start, stop = _span(processed)
            if (stop - start) % LONG:
                raise ValueError("Expected complete measurement windows")
        if settings is not None and (settings != config or
                (processed is not None and end is not None and start != end)):
            finish_pass()
            index += 1
            first = end = None
            evidence = []
        settings = config
        if processed is not None:
            if first is None:
                first = start
            end = stop
        for item in row["intervals"]:
            lo, hi = _span(item["reviewFrames"])
            if (first is None or not first <= lo < hi <= end
                    or (lo-first) % LONG or (hi-first) % LONG
                    or item["order"] not in ORDERS
                    or any(item[k] != settings[k] for k in ("sourceId", "sampleRate", "candidateHz"))):
                raise ValueError("Review interval outside its measured source or pass")
            evidence.append(deepcopy(item))
        if reset:
            finish_pass()
            index += 1
            settings = first = end = None
            evidence = []
    finish_pass()
    return groups
