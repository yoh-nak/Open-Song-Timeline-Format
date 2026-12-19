"""Measure earlier vibrato buildup in both parts of the wind duet."""
import math
from pathlib import Path
from statistics import mean, pstdev
import sys
from unittest.mock import patch

import continuous
from check_vibrato_depth import DEPTH
from check_vibrato_phase import (PROFILES, db, encode, frequency, generate, held, matched,
                                 previous, read_stem, render, resume, samples, suffix, take, wind)

ONSET = ["--vibrato-onset-ms", "160"]


def pair(args):
    lower = ["--vibrato-phase", "-60", *DEPTH]
    take(args, common_flags=["--z-entry", "--z-opening"], compare_flags=ONSET,
         lower_flags=lower, old_lower_flags=lower)


def measure(entry):
    job, pcm, _ = entry
    hz = 440*2**((job["notes"][-1]["midi"]-69)/12)
    x = samples(pcm)[175200:]
    cents = [1200*math.log2(frequency(x, i, hz)/hz) for i in range(960, 29300, 480)]
    return dict(earlySd=pstdev(cents[12:23]), meanCents=mean(cents), peakCents=max(map(abs, cents)),
                entryDbfs=db(x[:17800]), burstDbfs=db(x[34464:36000]))


def controls(entry, name):
    job, _, states = entry
    part = suffix(job, states[29], 29)
    caps = job["capabilities"]
    stop = 196800+57600
    part.update(phonemes=[dict(part["phonemes"][0], endFrame=stop)],
                notes=job["notes"][:-1]+[dict(job["notes"][-1], endFrame=stop)],
                pcm=dict(part["pcm"], frameCount=57600))
    # A long final vowel would normally use automatic entrance timing.
    # Check the pitch oscillator independently of the output resonances.
    original = continuous._vibrato_cents
    traces = []
    for onset in (100, 360):
        values = []

        def observe(*args, **kwargs):
            value = original(*args, **kwargs)
            values.append(value)
            return value

        with patch.object(continuous, "_vibrato_cents", observe):
            render(part, dict(caps, vibratoOnsetMs=onset), PROFILES[name])
        assert not any(values[:48*onset+1]) and any(values[48*onset+1:48*onset+48])
        traces.append(values)
    assert traces[0][23040:] == traces[1][23040:] and any(traces[0][23040:])
    for written in (False, True):
        if written:
            part["pitchCurves"] = [dict(targetNoteId=job["notes"][-1]["id"], interpolation="linear",
                                        points=[dict(frame=196800, value=5), dict(frame=stop, value=20)])]
        a, b = [render(part, dict(caps, vibratoOnsetMs=onset, vibratoDepthPercent=60 if written else 0),
                       PROFILES[name]) for onset in (100, 360)]
        assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]


def verify(root):
    assert (root/"wind.ostf").read_bytes() == wind()
    split = previous(root/"split", 0)
    assert split[0]["capabilities"]["vibratoOnsetMs"] == 160
    assert split[1] == previous(root/"single", 0)[1]
    for k in (2, 3):
        resume(split, "extended", k)
    for v in (0, 1):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    rows = []
    for tag in ("", "-swap"):
        dirs = [root/(label+tag) for label in ("old", "new")]
        mixes = [read_stem(d/"mix.wav") for d in dirs]
        matched(root/f"wind{tag}-ab.wav", mixes)
        matched(root/f"ending{tag}-ab.wav", [list(m[124800:]) for m in mixes])
        for v in (0, 1):
            name = "compact" if bool(tag) == bool(v) else "extended"
            entries = [previous(d, v) for d in dirs]
            (old, raw, points), (job, pcm, states) = entries
            caps = job["capabilities"]
            assert caps["vibratoOnsetMs"] == 160 and caps["engineId"] != old["capabilities"]["engineId"]
            assert {k for k in caps if old["capabilities"].get(k) != caps[k]} == {"engineId", "vibratoOnsetMs"}
            assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
            assert not job["unsupported"] and points[:30] == states[:30]
            assert [s["frame"] for s in states[29:]] == [196800, 229200]
            assert job["pcm"]["startFrame"] == 21600 and len(raw) == len(pcm) == 423360
            assert raw[:2*(175200+7680)] == pcm[:2*(175200+7680)]
            resume(entries[1], name, 29)
            resume(entries[1], name, 30)
            a, b = map(measure, entries)
            assert a["earlySd"] < .1 and .5 < b["earlySd"] < 1.5
            for key in ("meanCents", "peakCents", "entryDbfs", "burstDbfs"):
                assert abs(a[key]-b[key]) < .1
            rows.append(dict(singer=name, voice=v, old=a, new=b))
            if not tag:
                controls(entries[1], name)
    (root/"onset.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, pair)
        held(root, DEPTH+ONSET)
    verify(root)
