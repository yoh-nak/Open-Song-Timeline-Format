# SPDX-License-Identifier: MIT
"""Local band power retained by arithmetic mono fold-down of stereo samples."""
import json
import math

from onset_causal_noise import LONG, METHODS, OFFSET, ORDERS, RATE, StereoBlockTracker


def fold_down(row, method="single"):
    """Compare (L+R)/2 with the average of channel powers, not the sum."""
    power = row["power"]
    if set(power) != {"M", "S"} or method not in METHODS:
        raise ValueError("Expected MS estimates and a known smoothing method")
    bands = []
    for order, mid, side in zip(ORDERS, power["M"][method], power["S"][method], strict=True):
        total = mid + side
        if not math.isfinite(total) or min(mid, side) < 0:
            raise ValueError("Invalid local power")
        bands.append(dict(order=order, monoPower=mid / 2, channelMeanPower=total / 2,
                          retained=mid / total if total else None))
    return dict(frames=list(row["frames"]), availableAtFrame=row["availableAtFrame"],
                historyWindows=row["historyWindows"], method=method, bands=bands)


def probe(delay, offset):
    """Four equal-level bin-centered tones. Positive delay means right lags."""
    bins = [20 * order + offset for order in ORDERS]
    cycle = [sum(math.cos(math.tau * k * i / LONG) for k in bins) / 4
             for i in range(LONG)]
    left = cycle * 3
    right = [cycle[(i - delay) % LONG] for i in range(len(left))]
    t = StereoBlockTracker(20 * RATE / LONG, basis="MS")
    rows = []
    for i in range(0, len(left), 127):
        rows.extend(t.process(left[i:i+127], right[i:i+127], 9000 + i))
    return bins, rows


if __name__ == "__main__":
    for offset in (-OFFSET, OFFSET):
        for delay in (0, 1, 8, 16, 32, 64, -16):
            bins, rows = probe(delay, offset)
            print(json.dumps(dict(delayFrames=delay, sampleRate=RATE,
                                  frequenciesHz=[k * RATE / LONG for k in bins],
                                  result=fold_down(rows[-1])), allow_nan=False))
