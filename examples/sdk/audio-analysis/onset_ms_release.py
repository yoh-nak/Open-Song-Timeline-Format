# SPDX-License-Identifier: MIT
"""Compare alert interruptions and recovery on matched negative-to-positive steps."""
import json
from statistics import median

from onset_ms_alerts import CorrelationAlert, RHO, STEP
from onset_ms_stability import AFTER, LONG, SEED, STEADY, TRIALS, ZERO, trial


def score(traces, release):
    delays = []
    active = repeats = traces_with_alert = reentries = 0
    for trace in traces:
        if len(trace) != STEADY + AFTER:
            raise ValueError("Expected a complete recovery trace")
        gate = CorrelationAlert(2, release=release)
        states = [gate.update(v) for v in trace]
        starts = [i for i, flag in enumerate(states)
                  if flag and (i == 0 or not states[i-1])]
        entries = sum(i < STEADY for i in starts)
        traces_with_alert += int(entries > 0)
        repeats += max(0, entries - 1)
        if states[STEADY-1]:
            active += 1
            for i, flag in enumerate(states[STEADY:], 1):
                if not flag:
                    delays.append(i * LONG)
                    reentries += int(any(states[STEADY+i:]))
                    break
    return dict(enter=-ZERO, consecutive=2, release=release, traces=len(traces),
                alertedBefore=traces_with_alert, repeatStarts=repeats,
                activeAtStep=active, released=len(delays), stillActive=active-len(delays),
                reenteredTraces=reentries, medianReleaseFrames=median(delays) if delays else None)


def compare_release(rate, duration_ms):
    # Inverting one channel negates correlation without changing either power.
    traces = [[-v for v in trace] for seed in range(SEED, SEED + TRIALS)
              for trace in trial(rate, duration_ms, seed, rho=RHO)]
    return dict(sampleRate=rate, requestedMs=duration_ms, candidateHz=500,
                firstSeed=SEED, seeds=TRIALS, nominalBefore=-RHO, nominalAfter=RHO,
                scoredFrames=[STEP-STEADY*LONG, STEP+AFTER*LONG], stepFrame=STEP,
                policies=[score(traces, threshold) for threshold in (-ZERO, .1, .2)])


if __name__ == "__main__":
    for rate in (44100, 48000):
        for ms in (100, 300, 400):
            print(json.dumps(compare_release(rate, ms), allow_nan=False), flush=True)
