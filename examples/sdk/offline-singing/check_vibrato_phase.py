"""Separate automatic vibrato in a Japanese/French duet without moving notes."""
import json
import math
from pathlib import Path
from statistics import correlation, mean, pstdev
import sys

from check_phrase_v7 import (db, encode, frequency, generate, matched, previous,
                             read_stem, samples, take, wind)
from check_z_opening import resume
from check_evolving_vibrato import BASE, EVOLVE, EXTENDED, POLICY, score, single
from check_phrase_v2 import capabilities
from check_stop_ending import suffix
from continuous import PROFILES, render
from negotiate import run


def pair(args):
    take(args, common_flags=["--z-entry", "--z-opening"], compare_flags=[],
         lower_flags=["--vibrato-phase", "-60"])


def held(root, extra=()):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    for label, data in (("split", score()), ("single", single())):
        run(data, root/label, EXTENDED+BASE, strict=True, mix=True,
            routes={"voice.lead": EXTENDED+EVOLVE+["--vibrato-phase", "90", *extra]},
            ipa_choices=encode(policy) if label == "split" else None)


def contour(entry):
    job, pcm, _ = entry
    hz = 440*2**((job["notes"][-1]["midi"]-69)/12)
    x = samples(pcm)[175200:]
    return [1200*math.log2(frequency(x, i, hz)/hz) for i in range(12960, 29300, 480)]


def comparisons(root):
    assert (root/"wind.ostf").read_bytes() == wind()
    assert capabilities(EXTENDED+EVOLVE) == capabilities(EXTENDED+EVOLVE+["--vibrato-phase", "0"])
    split = previous(root/"split", 0)
    assert split[0]["capabilities"]["vibratoPhaseDegrees"] == 90
    assert split[1] == previous(root/"single", 0)[1]
    for index in (2, 3):
        resume(split, "extended", index)
    for v in (0, 1):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    for tag in ("", "-swap"):
        dirs = [root/(k+tag) for k in ("old", "new")]
        lead = previous(dirs[0], 0)
        assert lead == previous(dirs[1], 0)
        entries = [previous(d, 1) for d in dirs]
        (old, raw, points), (job, pcm, states) = entries
        assert job["capabilities"]["vibratoPhaseDegrees"] == -60
        assert job["capabilities"]["engineId"] != old["capabilities"]["engineId"]
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        assert not job["unsupported"] and points[:30] == states[:30]
        assert [s["frame"] for s in states[29:]] == [196800, 229200]
        assert job["pcm"]["startFrame"] == 21600 and len(raw) == len(pcm) == 423360
        assert raw[:2*187680] == pcm[:2*187680]
        name = "compact" if tag else "extended"
        for k in (29, 30):
            resume(entries[1], name, k)
        # An authored curve replaces pitch vibrato even on a long vowel.
        part = suffix(job, states[29], 29)
        part["pitchCurves"] = [dict(targetNoteId=job["notes"][-1]["id"], interpolation="linear",
                                    points=[dict(frame=196800, value=5), dict(frame=232800, value=20)])]
        a, b = [render(part, j["capabilities"], PROFILES[name]) for j in (old, job)]
        assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]
        melody = contour(lead)
        curves = list(map(contour, entries))
        x, y = [samples(p)[175200:] for p in (raw, pcm)]
        assert abs(db(x[34464:36000])-db(y[34464:36000])) < .05
        assert abs(db(x[12000:31800])-db(y[12000:31800])) < .05
        mixes = [read_stem(d/"mix.wav") for d in dirs]
        matched(root/f"wind{tag}-ab.wav", mixes)
        matched(root/f"ending{tag}-ab.wav", [list(m[146400-21600:]) for m in mixes])
        yield name, melody, curves, entries


def verify(root):
    rows = []
    for name, melody, curves, _ in comparisons(root):
        corr = [correlation(melody, c) for c in curves]
        assert corr[0] > .9 and abs(corr[1]) < .2
        assert abs(mean(curves[1])) < 1.5 and abs(pstdev(curves[0])-pstdev(curves[1])) < .2
        rows.append(dict(lower=name, correlation=corr, meanCents=list(map(mean, curves)),
                         pitchSdCents=list(map(pstdev, curves))))
    (root/"phase.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, pair)
        held(root)
    verify(root)
