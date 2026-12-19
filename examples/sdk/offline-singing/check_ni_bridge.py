"""Measure high ni from the nasal core to the vowel across a checkpoint."""
import base64
import cmath
from copy import deepcopy
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from check_n_fundamental import (PROFILES, db, encode, generate, matched, prepare,
                                 previous, read_stem, render, samples, suffix)

OPTIONS = ("--balanced-breath", "--m-closure", "--n-fundamental", "--close-support", "--close-join")


def take(args):
    prepare(args, OPTIONS, ("--ni-bridge",))


def measure(x, edge, midi):
    f = 440*2**((midi-69)/12)
    ratios, levels = [], []
    for t in range(-48, 25, 2):
        i = edge+48*t
        block = x[i-192:i+192]
        window = [v*math.sin(math.pi*k/383)**2 for k, v in enumerate(block)]
        def amplitude(h):
            return abs(sum(v*cmath.exp(-math.tau*1j*h*f*k/48000) for k, v in enumerate(window)))
        ratios.append(20*math.log10(amplitude(2)/amplitude(1)))
        levels.append(db(block))
    return dict(peak=max(ratios), edge=ratios[24], maxStep=max(abs(b-a) for a, b in zip(levels, levels[1:])),
                h2OverH1=ratios, rmsDbfs=levels)


def sweep(job, states, name, before):
    part = deepcopy(suffix(job, states[25], 25))
    part["phonemes"] = part["phonemes"][:2]
    onset, vowel = part["phonemes"]
    note = next(n for n in part["notes"] if n["id"] == onset["resolvedNoteId"])
    part["pcm"]["frameCount"] = vowel["endFrame"]-onset["startFrame"]
    rows = []
    for midi in range(77, 86):
        note["midi"] = midi
        x, y = [samples(base64.b64decode(render(part, caps, PROFILES[name])["audio"]))
                for caps in (before, job["capabilities"])]
        a, b = [measure(z, 4000, midi)["peak"] for z in (x, y)]
        if midi in (77, 85):
            assert x == y
        else:
            assert b < a and (b < 0 or midi in (78, 84))
        rows.append([midi, a, b])
    note["midi"] = 81
    part["pitchCurves"].append(dict(targetNoteId=note["id"], interpolation="linear",
        points=[dict(frame=vowel["startFrame"], value=0), dict(frame=vowel["endFrame"], value=25)]))
    a, b = [render(part, caps, PROFILES[name]) for caps in (before, job["capabilities"])]
    assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]
    return rows


def compare(args):
    root, swap = args
    tag = "-swap" if swap else ""
    dirs = [root/(label+tag) for label in ("old", "new")]
    matched(root/f"duet{tag}-ab.wav", [read_stem(d/"mix.wav") for d in dirs])
    rows = []
    for v in range(2):
        name = "compact" if swap != bool(v) else "extended"
        (old, raw, points), (job, pcm, states) = [previous(d, v) for d in dirs]
        assert not job["unsupported"] and points[:26] == states[:26] and points[26] != states[26]
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        caps = job["capabilities"]
        assert caps["niBridge"] and caps["engineId"] != old["capabilities"]["engineId"]
        assert caps["timing"] == old["capabilities"]["timing"] and caps["timing"]["lookaheadFrames"] >= 13920
        origin = job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert origin == 24923 and len(x) == len(y) == (355929 if v else 360292)
        edge = states[26]["frame"]-origin
        assert x[:edge-4000] == y[:edge-4000] and max(map(abs, y)) < 32767
        matched(root/f"voice{v}{tag}-ab.wav", [list(x), list(y)])
        clips = []
        for z in (x, y):
            clip = list(z[edge-4000:edge+7000])
            for i in range(480):
                clip[-1-i] = round(clip[-1-i]*math.sin(math.pi*i/958)**2)
            clips.append(clip)
        matched(root/f"ni{v}{tag}-ab.wav", clips)
        a, b = [measure(z, edge, 81-v) for z in (x, y)]
        assert a["peak"] > 12 and b["peak"] < 0 and b["maxStep"] < 1.2
        print(name, v, a["peak"], b["peak"], b["maxStep"], flush=True)
        for k in (25, 26):
            result = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert result["checkpoints"] == states[k:]
            assert base64.b64decode(result["audio"]) == pcm[2*(states[k]["frame"]-origin):]
        row = dict(singer=name, midi=81-v, old=a, new=b)
        if not v:
            row["sweep"] = sweep(job, states, name, old["capabilities"])
        rows.append(row)
    return rows


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(compare, [(root, False), (root, True)]))
    (root/"transition.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, take)
    verify(root)
