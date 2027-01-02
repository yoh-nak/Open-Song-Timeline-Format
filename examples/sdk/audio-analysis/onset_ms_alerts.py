# SPDX-License-Identifier: MIT
"""Compare consecutive-negative alert policies on identical weak stereo traces."""
import json
import math
from statistics import median

from onset_ms_stability import AFTER, BEFORE, LONG, SEED, START, STEADY, TRIALS, ZERO, trial

RHO = .2
COUNTS = (1, 2, 3, 5)
STEP = START + BEFORE * LONG


class CorrelationAlert:
    """One band, one update per reading. Missing measurements clear all state."""

    def __init__(self, count, *, enter=-ZERO, release=-ZERO):
        if type(count) is not int or count < 1:
            raise ValueError("Expected a positive integer count")
        if (any(type(v) not in (int, float) for v in (enter, release))
                or not -1 < enter <= release <= 1):
            raise ValueError("Expected -1 < enter <= release <= 1")
        self._count = count
        self._enter = enter
        self._release = release
        self.reset()

    def reset(self):
        self._run = 0
        self._active = False

    def update(self, value):
        if value is None:
            self.reset()
        elif type(value) not in (int, float) or not -1 <= value <= 1:
            raise ValueError("Expected correlation in [-1,1] or None")
        elif self._active:
            if value >= self._release:
                self.reset()
        else:
            self._run = self._run + 1 if value < self._enter else 0
            self._active = self._run >= self._count
        return self._active


def events(values, count, *, enter=-ZERO, release=-ZERO):
    """Emit one (start index, confirmation index) per activation."""
    gate = CorrelationAlert(count, enter=enter, release=release)
    previous = False
    result = []
    for i, value in enumerate(values):
        active = gate.update(value)
        if active and not previous:
            result.append((i + 1 - count, i))
        previous = active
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
