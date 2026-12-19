"""Measure the two sides of a voiced z entry, including checkpoint replay."""
from copy import deepcopy
import math
from pathlib import Path
import sys

import continuous
from check_z_opening import (PROFILES, comparisons, db, encode, friction, generate,
                             resume, samples, suffix, take)


def pair(args):
    take(args, common_flags=["--z-opening"], compare_flags=["--z-entry"])


def measure(x):
    # Centers from 30 ms before to 30 ms after the vowel / z boundary.
    levels = [db(x[i-240:i+240]) for i in range(3960, 6841, 48)]
    return [max(abs(a-b) for a, b in zip(levels, levels[k:])) for k in (2, 5, 10)]


def controls(entry, singer):
    job, _, states = entry
    part = deepcopy(suffix(job, states[27], 27))
    part["phonemes"] = part["phonemes"][:3]
    left, z, right = part["phonemes"]
    right["endFrame"] = 200000
    part["pcm"]["frameCount"] = 12200
    notes = {n["id"]: n for n in part["notes"]}
    source, target = (notes[p["resolvedNoteId"]] for p in (left, z))

    def unchanged():
        a, b = [continuous.render(part, dict(job["capabilities"], zEntry=flag), PROFILES[singer])
                for flag in (False, True)]
        assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]

    for interval in (-2, 3, 12):
        target["midi"] = source["midi"]-interval
        unchanged()
    target["midi"] = source["midi"]-7
    left["endFrame"] = z["startFrame"] = 194400
    unchanged()
    left["endFrame"] = z["startFrame"] = 193200
    part["pitchCurves"].append(dict(targetNoteId=target["id"], interpolation="linear",
                                    points=[dict(frame=196800, value=5), dict(frame=200000, value=10)]))
    unchanged()


def verify(root):
    rows = []
    for entries, singer, voice in comparisons(root):
        assert entries[1][0]["capabilities"]["zEntry"]
        raw, pcm = [e[1] for e in entries]
        assert raw[:2*170352] == pcm[:2*170352] and raw[2*172944:] == pcm[2*172944:]
        assert resume(entries[0], singer, 27) == resume(entries[1], singer, 27)
        controls(entries[1], singer)
        x, y = [samples(p)[166200:] for p in (raw, pcm)]
        a, b = measure(x), measure(y)
        assert all(t < s for s, t in zip(a, b))
        assert abs(db(y[5400:9000])-db(x[5400:9000])) < .1 and max(map(abs, y)) < 32767
        delta = [10*math.log10(friction(y[i:i+960])/friction(x[i:i+960])) for i in (5400, 5784, 6120)]
        assert max(map(abs, delta)) < .06
        rows.append(dict(singer=singer, voice=voice, oldStepsDb=a, newStepsDb=b, bandDeltaDb=delta))
    (root/"entry.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, pair)
    verify(root)
