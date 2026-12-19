"""Check third harmonic balance in a high ni across two singer assignments."""
import base64
import cmath
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import math
from pathlib import Path
import sys

from check_ni_bridge import (OPTIONS, PROFILES, db, encode, generate, matched, prepare,
                             previous, read_stem, render, samples, suffix)


def take(args):
    prepare(args, (*OPTIONS, "--ni-bridge"), ("--ni-balance",))


def contour(x, edge, midi):
    f = 440*2**((midi-69)/12)
    h2, h3, levels = [], [], []
    for t in range(-24, 121, 2):
        i = edge+48*t
        block = x[i-192:i+192]
        window = [v*math.sin(math.pi*k/383)**2 for k, v in enumerate(block)]

        def amplitude(h):
            return abs(sum(v*cmath.exp(-math.tau*1j*h*f*k/48000) for k, v in enumerate(window)))

        base = amplitude(1)
        h2.append(20*math.log10(amplitude(2)/base))
        h3.append(20*math.log10(amplitude(3)/base))
        levels.append(db(block))
    return dict(h2Peak=max(h2), h3Peak=max(h3), h3Edge=h3[12], rmsDbfs=levels,
                maxStep=max(abs(a-b) for a, b in zip(levels, levels[1:])))


def sweep(entries, name, root):
    parts = []
    for job, _, states in entries:
        # Each version must receive its own serialized checkpoint.
        part = deepcopy(suffix(job, states[25], 25))
        part["phonemes"] = part["phonemes"][:2]
        onset, vowel = part["phonemes"]
        note = next(n for n in part["notes"] if n["id"] == onset["resolvedNoteId"])
        part["pcm"]["frameCount"] = vowel["endFrame"]-onset["startFrame"]
        parts.append((part, note))
    rows = []
    for midi in (74, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85):
        clips = []
        for part, note in parts:
            note["midi"] = midi
            result = render(part, part["capabilities"], PROFILES[name])
            clips.append(samples(base64.b64decode(result["audio"])))
        a, b = [contour(x, 4000, midi) for x in clips]
        if midi in (74, 85):
            assert clips[0] == clips[1]
        if 77 <= midi <= 84:
            assert b["h3Peak"] < 0 and b["maxStep"] < 2
        if 79 <= midi <= 83:
            assert b["h2Peak"] < 0
        if midi in (77, 78, 79, 80):
            matched(root/f"ni-{name}-{midi}-ab.wav", [list(x) for x in clips])
        rows.append([midi, a["h3Peak"], b["h3Peak"], b["h2Peak"], b["maxStep"]])
    guarded = []
    for part, note in parts:
        note["midi"] = 80
        part["pitchCurves"].append(dict(targetNoteId=note["id"], interpolation="linear",
            points=[dict(frame=note["startFrame"], value=0), dict(frame=note["endFrame"], value=25)]))
        guarded.append(render(part, part["capabilities"], PROFILES[name])["audio"])
    assert guarded[0] == guarded[1]
    return rows


def compare(args):
    root, swap = args
    tag = "-swap" if swap else ""
    dirs = [root/(label+tag) for label in ("old", "new")]
    matched(root/f"duet{tag}-ab.wav", [read_stem(d/"mix.wav") for d in dirs])
    rows = []
    for v in range(2):
        name = "compact" if swap != bool(v) else "extended"
        entries = [previous(d, v) for d in dirs]
        (old, raw, points), (job, pcm, states) = entries
        caps = job["capabilities"]
        assert not job["unsupported"] and caps["engineId"] != old["capabilities"]["engineId"]
        assert "+close-join/3" in caps["range"]["stateFormat"]
        assert "+close-join/2" in old["capabilities"]["range"]["stateFormat"]
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        assert [p["frame"] for p in points] == [s["frame"] for s in states]
        origin = job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert origin == 24923 and len(x) == len(y) == (355929 if v else 360292)
        assert x[:states[25]["frame"]-origin] == y[:states[25]["frame"]-origin]
        assert max(map(abs, y)) < 32767
        edge = states[26]["frame"]-origin
        a, b = [contour(z, edge, 81-v) for z in (x, y)]
        assert b["h3Peak"] < 0 and b["h2Peak"] < 0 and b["maxStep"] < 1.2
        if name == "compact" and v == 1:
            assert a["h3Edge"] > 2 and b["h3Edge"] < -2
            matched(root/"lower-ab.wav", [list(x), list(y)])
        if name == "extended":
            assert x == y
        for k in (25, 26):
            result = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert result["checkpoints"] == states[k:]
            assert base64.b64decode(result["audio"]) == pcm[2*(states[k]["frame"]-origin):]
        print(name, v, a["h3Edge"], b["h3Edge"], b["maxStep"], flush=True)
        row = dict(singer=name, midi=81-v, old=a, new=b)
        if not v:
            row["sweep"] = sweep(entries, name, root)
        rows.append(row)
    return rows


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(compare, [(root, False), (root, True)]))
    (root/"third.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, take)
    verify(root)
