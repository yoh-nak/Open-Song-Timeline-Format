"""Synthetic guide ambiguity probes. No audio files or runtime library needed."""
# SPDX-License-Identifier: MIT
import json
import math
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
from result import refine_guide, steady_frequency


def compare(pcm, rate, hz):
    # The unguarded center estimate is the steady-phase/1 control.
    hop = round(8 * rate / hz)
    center = (len(pcm) - 5 * hop) // 2
    raw = steady_frequency(pcm, 1, rate, center, hop, hz)
    guide = [dict(start_frame=0, frames=len(pcm), frequency_hz=hz)]
    applied = refine_guide(pcm, 1, rate, guide)[0]["frequency_hz"]
    return [round(1200 * math.log2(value / hz), 4) for value in (raw, applied)]


def check():
    rate = 48000
    angles = [math.tau * i / rate for i in range(rate)]
    target = [0.15 * math.sin(220 * t) for t in angles]
    cases = []
    for other in (218, 222):
        for ratio in (0.5, 1, 2):
            offsets, corrections = [], []
            for k in range(8):
                phase = math.tau * k / 8
                pcm = [round(32768 * (x + 0.15 * ratio * math.cos(other * t + phase)))
                       for t, x in zip(angles, target)]
                before, after = compare(pcm, rate, 220)
                if after != 0:
                    raise ValueError((other, ratio, k, before, after))
                offsets.append(before)
                corrections.append(after)
            cases.append(dict(other_hz=other, amplitude_ratio=ratio,
                              unguarded_cents=offsets, applied_cents=corrections))
    if abs(cases[-1]["unguarded_cents"][0] - 12.989) > 0.001:
        raise ValueError("Original +2 Hz control was not reproduced")

    # Linear sweeps cross 223 Hz at the center. A constant correction would
    # misrepresent the pitch at the ends. This tests abstention, not tracking.
    sweeps = []
    for slope in (-6, 6):
        pcm = [round(9000 * math.sin(t * (223 + slope * (t / math.tau - 1) / 2)))
               for t in angles]
        before, after = compare(pcm, rate, 220)
        if not before or after:
            raise ValueError((slope, before, after))
        sweeps.append(dict(hz_per_second=slope, unguarded_cents=before, applied_cents=after))

    # A constant offset must still be corrected at different rates and pitches.
    for sr, hz in ((8000, 80), (44100, 330), (48000, 220), (96000, 880)):
        pcm = [round(9000 * math.sin(math.tau * hz * i / sr)) for i in range(sr)]
        for cents in (-25, 25):
            _, after = compare(pcm, sr, hz * 2**(cents / 1200))
            if abs(after + cents) > 0.1:
                raise ValueError((sr, hz, cents, after))
    return dict(target_hz=220, phase_step_degrees=45, nearby=cases, sweeps=sweeps)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
