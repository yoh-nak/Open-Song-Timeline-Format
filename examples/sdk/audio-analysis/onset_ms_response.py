# SPDX-License-Identifier: MIT
"""Measure rolling correlation after a known right-channel polarity reversal."""
import json

from onset_ms_correlation import LONG, ORDERS, RollingStereoBlocks, matched

START = 9000
SEED = 8130
ZERO = 1e-12
TOLERANCE = .01


def timings(trace, target):
    """Return frame offsets for first new sign and first sustained target match."""
    first = settled = None
    run = 0
    for offset, rho in trace:
        if first is None and rho is not None and rho * target > ZERO:
            first = offset
        if rho is None or abs(rho - target) > TOLERANCE:
            run, settled = 0, None
        else:
            if not run:
                settled = offset
            run += 1
    return first, settled if run >= 2 else None


def response(rate, duration_ms, phase_frames=0, target=-1):
    """Repeat the same noise window so aligned changes have equal band powers."""
    if type(phase_frames) is not int or not 0 <= phase_frames < LONG:
        raise ValueError("Expected a frame within the window")
    if type(target) is not int or target not in (-1, 1):
        raise ValueError("Expected a target polarity of -1 or +1")
    if duration_ms not in (100, 300, 400):
        raise ValueError("Probe supports 100, 300 or 400 ms")
    meter = RollingStereoBlocks(500, duration_ms=duration_ms, sample_rate=rate)
    _, x, _ = next(matched(SEED))
    old = [-target*v for v in x]
    new = [target*v for v in x]
    row, = meter.process(x, old, START)
    depth = row["requestedWindows"]
    for i in range(1, depth):
        row, = meter.process(x, old, START+i*LONG)
    boundary = row["availableAtFrame"]
    step = boundary + phase_frames
    left = x * (depth + 2)
    right = old[:phase_frames] + new[phase_frames:] + new * (depth + 1)
    rows = []
    for i in range(0, len(left), 127):
        rows.extend(meter.process(left[i:i+127], right[i:i+127], boundary+i))

    bands = []
    for index, order in enumerate(ORDERS):
        trace = [(r["availableAtFrame"] - step, r["bands"][index]["correlation"])
                 for r in rows]
        first, settled = timings(trace, target)
        bands.append(dict(order=order, initial=row["bands"][index]["correlation"],
                          firstSignFrames=first, settledFrames=settled, trace=trace))
    return dict(sampleRate=rate, candidateHz=500, requestedMs=duration_ms,
                plannedFrames=row["plannedFrames"], windows=depth, seed=SEED,
                frames=[START, rows[-1]["availableAtFrame"]], stepFrame=step,
                phaseFrames=phase_frames, target=target, zeroTolerance=ZERO,
                settlingTolerance=TOLERANCE, bands=bands)


def sweep():
    for rate in (44100, 48000):
        for ms in (100, 300, 400):
            for phase in (0, 512, 1024, 1536):
                for target in (-1, 1):
                    yield response(rate, ms, phase, target)


if __name__ == "__main__":
    for case in sweep():
        print(json.dumps(case, allow_nan=False))
