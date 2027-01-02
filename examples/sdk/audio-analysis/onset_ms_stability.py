# SPDX-License-Identifier: MIT
"""Matched nonrepeating stereo inputs for meter stability and sign response."""
import json
import math
import random
from statistics import median, pstdev

from onset_ms_correlation import LONG, ORDERS, RollingStereo
from onset_ms_response import SEED, START, ZERO

BEFORE = 24
AFTER = 16
STEADY = 12
TRIALS = 16


def source(seed, *, rho=.6):
    """Independent uniform draws, nominal correlation +rho then -rho."""
    if type(rho) not in (int, float) or not 0 < rho <= 1:
        raise ValueError("Expected positive correlation up to one")
    residual = math.sqrt(1 - rho*rho)
    rng = random.Random(seed)
    for i in range(BEFORE + AFTER):
        sign = 1 if i < BEFORE else -1
        left = [rng.uniform(-.5, .5) for _ in range(LONG)]
        right = [sign * (rho * x + residual * rng.uniform(-.5, .5)) for x in left]
        yield left, right


def confirmation(values):
    """Number of post-step updates through three consecutive negative signs."""
    run = 0
    for i, value in enumerate(values, 1):
        run = run + 1 if value is not None and value < -ZERO else 0
        if run == 3:
            return i
    return None


def trial(rate, duration_ms, seed, *, rho=.6):
    meter = RollingStereo(500, duration_ms=duration_ms, sample_rate=rate)
    values = [[] for _ in ORDERS]
    for i, (left, right) in enumerate(source(seed, rho=rho)):
        row = meter.process(left, right, START + i * LONG)
        if i >= BEFORE - STEADY:
            if not row["historyComplete"]:
                raise ValueError("Requested history exceeds warm-up")
            for trace, band in zip(values, row["bands"], strict=True):
                trace.append(band["correlation"])
    return values


def summary(rate, duration_ms):
    traces = [trace for seed in range(SEED, SEED + TRIALS)
              for trace in trial(rate, duration_ms, seed)]
    steady = [v for trace in traces for v in trace[:STEADY]]
    counts = [confirmation(trace[STEADY:]) for trace in traces]
    hits = sorted(v * LONG for v in counts if v is not None)
    return dict(sampleRate=rate, requestedMs=duration_ms, candidateHz=500,
                frames=[START, START + (BEFORE + AFTER)*LONG], stepFrame=START + BEFORE*LONG,
                firstSeed=SEED, seeds=TRIALS, orders=ORDERS, steadyCount=len(steady),
                steadyStd=pstdev(steady), steadyRmsError=math.sqrt(
                    math.fsum((v-.6)**2 for v in steady) / len(steady)),
                wrongSignCount=sum(v < -ZERO for v in steady),
                confirmed=len(hits), unconfirmed=len(counts)-len(hits),
                medianFrames=median(hits) if hits else None,
                p90Frames=hits[math.ceil(.9*len(hits))-1] if hits else None)


if __name__ == "__main__":
    for rate in (44100, 48000):
        for ms in (100, 300, 400):
            print(json.dumps(summary(rate, ms), allow_nan=False), flush=True)
