# SPDX-License-Identifier: MIT
"""Apply a linked noise gate or downward expander to a new PCM WAV."""

import argparse
from collections import deque
from contextlib import nullcontext
import json
import math
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, process_pcm16_or_pcm24_wav


class _Dynamics:
    def __init__(self, rate, channels, threshold, depth, attack, release, ratio, hysteresis, hold):
        def coefficient(ms):
            return -math.expm1(-1000 / (rate * ms)) if ms else 1.0

        self.channels = channels
        self.window = max(1, round(rate * .005))
        self.peaks = deque()
        self.frame = 0
        self.threshold = threshold
        self.depth = depth
        self.attack = coefficient(attack)
        self.release = coefficient(release)
        self.ratio = ratio
        self.open_at = 10 ** (threshold / 20)
        self.close_at = 10 ** ((threshold - hysteresis) / 20)
        self.hold = math.ceil(rate * hold / 1000)
        self.remaining = 0
        self.open = False
        self.reduction = depth if ratio is None else 0.0

    def target(self, peak):
        if self.ratio is not None:
            if self.ratio == 1:
                return 0.0
            if not peak:
                return self.depth
            below = max(0, self.threshold - 20 * math.log10(peak))
            return min(self.depth, below * (self.ratio - 1))
        if peak >= self.open_at:
            self.open = True
        if self.open:
            if peak >= self.close_at:
                self.remaining = self.hold
            elif self.remaining:
                self.remaining -= 1
            else:
                self.open = False
        return 0.0 if self.open else self.depth

    def process(self, block):
        # Sliding peak across both channels, with no lookahead.
        for i in range(0, len(block), self.channels):
            peak = max(map(abs, block[i:i+self.channels]))
            while self.peaks and self.peaks[0][0] <= self.frame - self.window:
                self.peaks.popleft()
            while self.peaks and self.peaks[-1][1] <= peak:
                self.peaks.pop()
            self.peaks.append((self.frame, peak))
            target = self.target(self.peaks[0][1])
            if self.frame == 0 and self.ratio is not None:
                self.reduction = target
            alpha = self.attack if target < self.reduction else self.release
            self.reduction += alpha * (target - self.reduction)
            gain = 10 ** (-self.reduction / 20)
            for ch in range(self.channels):
                block[i+ch] *= gain
            self.frame += 1


def render(source, destination, *, mode="gate", threshold_dbfs=-32, range_db=48,
           attack_ms=2, release_ms=80, ratio=None, hysteresis_db=None, hold_ms=None,
           block_frames=DEFAULT_BLOCK_FRAMES):
    """Write PCM16/24 with the input length and format. Return render statistics."""
    def check(name, value, low, high):
        if type(value) not in (float, int) or not low <= value <= high:
            raise ValueError(f"{name} must be between {low} and {high}.")

    if mode == "gate":
        if ratio is not None:
            raise ValueError("Only expander accepts ratio.")
        hysteresis_db = 5 if hysteresis_db is None else hysteresis_db
        hold_ms = 40 if hold_ms is None else hold_ms
        check("hysteresis_db", hysteresis_db, 0, 60)
        check("hold_ms", hold_ms, 0, 10000)
    elif mode == "expander":
        if hysteresis_db is not None or hold_ms is not None:
            raise ValueError("Only gate accepts hysteresis and hold.")
        ratio = 2 if ratio is None else ratio
        check("ratio", ratio, 1, 100)
    else:
        raise ValueError("Expected gate or expander.")
    check("threshold_dbfs", threshold_dbfs, -144, 0)
    check("range_db", range_db, 0, 144)
    check("attack_ms", attack_ms, 0, 10000)
    check("release_ms", release_ms, 0, 10000)
    if type(block_frames) is not int or not 1 <= block_frames <= 65536:
        raise ValueError("Expected 1 to 65536 frames.")

    def prepare(*, sample_rate_hz, channels, max_block_frames):
        if not 1 <= sample_rate_hz <= 768000:
            raise ValueError("Unsupported sample rate.")
        return nullcontext(_Dynamics(sample_rate_hz, channels, threshold_dbfs, range_db,
                                     attack_ms, release_ms, ratio, hysteresis_db or 0, hold_ms or 0))

    info = process_pcm16_or_pcm24_wav(source, destination, prepare=prepare, block_frames=block_frames,
                                     measure_output_peaks=True, reject_clipping=True)
    return info | dict(mode=mode, thresholdDbfs=threshold_dbfs, rangeDb=range_db, attackMs=attack_ms,
                       releaseMs=release_ms, ratio=ratio, hysteresisDb=hysteresis_db, holdMs=hold_ms)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination")
    parser.add_argument("--mode", choices=("gate", "expander"), default="gate")
    for name, default in (("threshold-dbfs", -32), ("range-db", 48), ("attack-ms", 2),
                          ("release-ms", 80), ("ratio", None), ("hysteresis-db", None), ("hold-ms", None)):
        parser.add_argument("--" + name, type=float, default=default)
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    try:
        print(json.dumps(render(**vars(parser.parse_args()))))
    except (ValueError, OSError, wave.Error, EOFError) as error:
        parser.error(str(error))
