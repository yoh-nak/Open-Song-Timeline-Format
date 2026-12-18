"""Measure low stop-to-vowel attacks from a common pre-stop state."""
import base64
from copy import deepcopy
from pathlib import Path
import sys

from blind_phrase import encode
from check_long_breath import db
from check_low_air_flow import TRIAL, phrase, sing
from check_palatal_flow import samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from reuse import previous


def sweep(root, name):
    job, _, states = previous(root / ("compact" if name == "compact" else "fresh"),
                              int(name == "compact-wide"))
    part = deepcopy(suffix(job, states[23], 23))
    stop, vowel = part["phonemes"][:2]
    assert stop["symbol"] == "p"
    edge = vowel["startFrame"]-stop["startFrame"]
    note = next(n for n in part["notes"] if n["id"] == vowel["resolvedNoteId"])
    rows = []
    for midi in (48, 52, 55, 59, 62, 64):
        note["midi"] = midi
        period = round(48000/(440*2**((midi-69)/12)))
        for symbol in "aiueo":
            vowel["symbol"] = symbol
            pair = []
            for flag in (False, True):
                caps = dict(job["capabilities"], lowAirFlow=flag)
                reply = render(part, caps, PROFILES[name])
                pair.append(samples(base64.b64decode(reply["audio"])))
            a, b = pair
            assert a[:edge] == b[:edge] and max(map(abs, b)) < 32767
            if midi == 64:
                assert a == b
            levels = [[db(x, edge+j*period, period) for j in range(-1, 5)] for x in pair]
            body = [db(x, edge+1920, 2880) for x in pair]
            rows.append(dict(midi=midi, vowel=symbol, levels=levels, body=body,
                             changed=a != b))
        print(name, midi, flush=True)
        (root / f"{name}-low.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    sing(phrase("i"), root / "compact", "compact", True, trial=TRIAL)
    for name in ("compact-wide", "extended", "compact"):
        sweep(root, name)
