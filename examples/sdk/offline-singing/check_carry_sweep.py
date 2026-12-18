"""Replay the isolated ɯ/u glides from check_carry_resonance with upper detail."""
from pathlib import Path
import sys

from check_carry_resonance import INTERVALS, level_span, trial
from check_palatal_flow import samples
from continuous import PROFILES, _balance_carry
from reuse import previous


def verify(root):
    changes = []
    for name, folder in (("extended", "after"), ("compact-wide", "tuned"), ("compact", "supported")):
        job, _, _ = previous(root / folder, 0)
        # Direct DSP probe. The host path and engine ID are tested separately.
        job["capabilities"]["carryDetail"] = True
        vowel = job["phonemes"][1]["symbol"]
        threshold = PROFILES[name][vowel][0]+35
        for pair in INTERVALS+[(72, 79), (79, 72), (79, 67), (67, 79)]:
            raw = trial(job, PROFILES[name], pair)
            adjusted = bytearray(raw)
            if 440*2**((max(pair)-69)/12) > threshold:
                _balance_carry(adjusted, 8400, 2304)
            a, b = [level_span(samples(x), 8400) for x in (raw, adjusted)]
            changes.append(b-a)
            if b > a:
                print(name, pair, "increase dB", b-a)
    print("reduced / identical / increased", *(sum(test(d) for d in changes)
          for test in (lambda x: x < 0, lambda x: x == 0, lambda x: x > 0)))
    assert len(changes) == 51 and max(changes) < .01 and sum(changes) < 0


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
