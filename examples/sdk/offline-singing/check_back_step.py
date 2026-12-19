"""Exercise moving i/u/i with the same clocks and controls as i/y/i."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_back_join import back_score
from check_front_step import bypass, sweep, verify
from check_voice_choices import encode
from continuous import COMPACT_WIDE, EXTENDED


def back_step(midi, ticks, step, edit=False):
    song = json.loads(back_score(midi, ticks))
    notes = song["tracks"][0]["clips"][0]["notes"]
    notes[-3]["pitch"] += step
    notes[-1]["pitch"] += -step if edit else step
    return encode(song)


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    flag = "briefBackSlide"
    bypass(back_step, flag)
    with TemporaryDirectory() as temp:
        verify(output, Path(temp), back_step, flag)
    for name, profile in (("extended", EXTENDED), ("compact-wide", COMPACT_WIDE)):
        sweep(name, profile, back_step, flag, (76, 79, 81))
