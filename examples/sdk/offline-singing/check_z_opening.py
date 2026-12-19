"""Compare a voiced descending z before i in the wind duet."""
import base64
from copy import deepcopy
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_sibilant import band_share
from check_wide_m import PROFILES, suffix

from check_phrase_v7 import (db, encode, generate, matched, previous, read_stem,
                             samples, take, wind)


def pair(args):
    take(args, compare_flags=["--z-opening"])


def measure(x):
    # 10 ms RMS windows centered every millisecond from 30 ms into /z/.
    levels = [db(x[i-240:i+240]) for i in range(1440, 4081, 48)]
    steps = [max(abs(a-b) for a, b in zip(levels, levels[k:])) for k in (2, 5, 10)]
    return dict(stepsDb=steps, rmsDbfs=db(x[:3600]))


def friction(x):
    # Undo normalization in band_share for an absolute power comparison.
    w = [v*math.sin(math.pi*i/959)**2 for i, v in enumerate(x)]
    return band_share(x)*(sum(v*v for v in w)-sum(w)**2/960)


def resume(entry, singer, index=28):
    job, pcm, states = entry
    phases = []
    pulse = continuous.glottal_pulse

    def observe(t, *args):
        phases.append(t)
        return pulse(t, *args)

    part = suffix(job, states[index], index)
    with patch.object(continuous, "glottal_pulse", observe):
        result = continuous.render(part, job["capabilities"], PROFILES[singer])
    assert result["checkpoints"] == states[index:]
    offset = states[index]["frame"]-job["pcm"]["startFrame"]
    assert base64.b64decode(result["audio"]) == pcm[2*offset:]
    return phases


def controls(entry, singer):
    job, _, states = entry
    part = deepcopy(suffix(job, states[28], 28))
    part["phonemes"] = part["phonemes"][:2]
    z, vowel = part["phonemes"]
    vowel["endFrame"] = 200000
    part["pcm"]["frameCount"] = 6800

    def unchanged():
        a, b = [continuous.render(part, dict(job["capabilities"], zOpening=flag), PROFILES[singer])
                for flag in (False, True)]
        assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]

    vowel["symbol"] = "a"
    unchanged()
    vowel["symbol"] = "i"
    part["pitchCurves"].append(dict(targetNoteId=z["resolvedNoteId"], interpolation="linear",
                                    points=[dict(frame=196800, value=5), dict(frame=200000, value=10)]))
    unchanged()


def comparisons(root):
    assert (root/"wind.ostf").read_bytes() == wind()
    for v in (0, 1):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    for tag in ("", "-swap"):
        dirs = [root/(k+tag) for k in ("old", "new")]
        matched(root/f"wind{tag}-ab.wav", [read_stem(d/"mix.wav") for d in dirs])
        for v in (0, 1):
            singer = "compact" if bool(tag) == bool(v) else "extended"
            entries = [previous(d, v) for d in dirs]
            (old, raw, points), (job, pcm, states) = entries
            assert states == points and not job["unsupported"]
            assert job["capabilities"]["zOpening"] and old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
            assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
            assert job["pcm"]["startFrame"] == 21600 and len(raw) == len(pcm) == 423360
            assert [s["frame"] for s in states[27:30]] == [187800, 193200, 196800]
            assert [p["symbol"] for p in job["phonemes"][27:30]] == list("uzi" if singer == "compact" else "yzi")
            assert resume(entries[0], singer) == resume(entries[1], singer)
            clips = [list(samples(p)[184200-21600:]) for p in (raw, pcm)]
            for clip in clips:
                for i in range(480):
                    clip[i] = round(clip[i]*math.sin(math.pi*i/958)**2)
            matched(root/f"musique{v}{tag}-ab.wav", clips)
            yield entries, singer, v


def verify(root):
    rows = []
    for entries, singer, v in comparisons(root):
        raw, pcm = [e[1] for e in entries]
        assert raw[:2*173184] == pcm[:2*173184] and raw[2*175200:] == pcm[2*175200:]
        controls(entries[1], singer)
        x, y = [samples(p)[171600:] for p in (raw, pcm)]
        a, b = measure(x), measure(y)
        assert all(t < s for s, t in zip(a["stepsDb"], b["stepsDb"]))
        assert 0 < b["rmsDbfs"]-a["rmsDbfs"] < .6 and max(map(abs, y)) < 32767
        delta = [10*math.log10(friction(y[i:i+960])/friction(x[i:i+960])) for i in (1320, 1920)]
        assert max(map(abs, delta)) < .2
        rows.append(dict(singer=singer, voice=v, old=a, new=b, bandDeltaDb=delta))
    (root/"opening.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, pair)
    verify(root)
