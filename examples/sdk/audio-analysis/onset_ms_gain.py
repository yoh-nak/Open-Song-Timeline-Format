# SPDX-License-Identifier: MIT
"""Reproducible fold-down comparison with independent left/right noise."""
import json
import math
import random

from onset_causal_noise import LONG, RATE, StereoBlockTracker
from onset_ms_delay import fold_down

AMPLITUDE = 1 / 32
TRIALS = 16


def signals(gain, sigma, seed):
    rng = random.Random(seed)
    width = math.sqrt(3) * sigma
    tone = [AMPLITUDE * math.cos(math.tau * 64 * i / LONG) for i in range(LONG)]
    return ([v + rng.uniform(-width, width) for v in tone],
            [-gain * v + rng.uniform(-width, width) for v in tone])


def compare(gain, sigma):
    # Pool powers before dividing. Each trial starts with a fresh history.
    bands = []
    for i in range(TRIALS):
        left, right = signals(gain, sigma, 8130 + i)
        row, = StereoBlockTracker(20 * RATE / LONG, basis="MS").process(left, right, 9000)
        bands.append(fold_down(row)["bands"][1])
    noise = 6 * sigma ** 2 / LONG
    signal = AMPLITUDE ** 2 * (1 + gain ** 2) / 8
    mono = AMPLITUDE ** 2 * (1 - gain) ** 2 / 16
    return dict(rightGain=gain, noiseRms=sigma, trials=TRIALS,
                pooledRetained=math.fsum(b["monoPower"] for b in bands) /
                               math.fsum(b["channelMeanPower"] for b in bands),
                ratioOfExpectedPowers=(mono + noise / 2) / (signal + noise))


if __name__ == "__main__":
    for gain in (1., .5, 0.):
        for sigma in (0., .05, .25):
            print(json.dumps(compare(gain, sigma), allow_nan=False))
