# SPDX-License-Identifier: MIT
"""Compare consecutive-negative alert policies on identical weak stereo traces."""
import json
import math
from statistics import median

from onset_ms_stability import AFTER, BEFORE, LONG, SEED, START, STEADY, TRIALS, ZERO, trial

RHO = .2
COUNTS = (1, 2, 3, 5)
STEP = START + BEFORE * LONG


def events(values, count):
    """Emit one (start index, confirmation index) per qualifying negative run."""
    if type(count) is not int or count < 1:
        raise ValueError("Expected a positive integer count")
    run = 0
    result = []
    for i, value in enumerate(values):
        if value is not None and (type(value) not in (int, float) or not -1 <= value <= 1):
            raise ValueError("Expected correlation in [-1,1] or None")
        run = run + 1 if value is not None and value < -ZERO else 0
        if run == count:
            result.append((i + 1 - count, i))
    return result


def evaluate(trace, count):
    """Score a continuous trace without resetting the counter at the known step."""
    if len(trace) != STEADY + AFTER:
        raise ValueError("Expected the complete pre/post trace")
    runs = events(trace, count)
    false = [STEP + (i + 1 - STEADY)*LONG for _, i in runs if i < STEADY]
    crossing = next((STEP + (i + 1 - STEADY)*LONG for j, i in runs
                     if j < STEADY <= i), None)
    fresh = next((STEP + (i + 1 - STEADY)*LONG for j, i in runs if j >= STEADY), None)
    active = any(i < STEADY for _, i in runs) and all(
        v is not None and v < -ZERO for v in trace[STEADY-count:STEADY])
    return dict(falseFrames=false, activeAtStep=active, crossingFrame=crossing,
                freshFrame=fresh)


def summarize(traces, count):
    rows = [evaluate(trace, count) for trace in traces]
    delays = sorted(r["freshFrame"] - STEP for r in rows if r["freshFrame"] is not None)
    return dict(consecutive=count, traces=len(rows),
                falseEvents=sum(len(r["falseFrames"]) for r in rows),
                falseTraces=sum(bool(r["falseFrames"]) for r in rows),
                activeAtStep=sum(r["activeAtStep"] for r in rows),
                crossing=sum(r["crossingFrame"] is not None for r in rows),
                fresh=len(delays), noFresh=len(rows)-len(delays),
                medianFrames=median(delays) if delays else None,
                p90Frames=delays[math.ceil(.9*len(delays))-1] if delays else None)


def compare(rate, duration_ms):
    traces = [trace for seed in range(SEED, SEED + TRIALS)
              for trace in trial(rate, duration_ms, seed, rho=RHO)]
    return dict(sampleRate=rate, requestedMs=duration_ms, candidateHz=500,
                nominalBefore=RHO, nominalAfter=-RHO, firstSeed=SEED, seeds=TRIALS,
                scoredFrames=[STEP-STEADY*LONG, STEP+AFTER*LONG], stepFrame=STEP,
                policies=[summarize(traces, count) for count in COUNTS])


if __name__ == "__main__":
    for rate in (44100, 48000):
        for ms in (100, 300, 400):
            print(json.dumps(compare(rate, ms), allow_nan=False), flush=True)
