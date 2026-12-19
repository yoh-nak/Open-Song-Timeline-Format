"""Compare high ni and mi under the same note and incoming phonation."""
import base64
import cmath
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_balanced_breath import (PROFILES, db, encode, matched, prepare, previous,
                                   read_stem, render, samples, score, suffix)


def take(args):
    prepare(args, ("--balanced-breath", "--m-closure"), ("--n-fundamental",))


def scores(top):
    data = json.loads(score(False))
    lyrics = data["lyrics"]
    lyrics["phrases"][-1]["text"] = "ni mano、あの愛"
    data["song"]["title"] = "。".join(p["text"] for p in lyrics["phrases"])
    unit = lyrics["units"][-7]
    unit.update(text="ni", pronunciation="ni")
    unit["phonetics"][0]["symbols"] = ["n", "i"]
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        onset = clip["vocalPerformances"][0]["phonemeEvents"][25]
        assert onset["unitId"] == unit["id"]
        onset["symbol"] = "n"
        note = next(n for n in clip["notes"] if n["id"] == onset["noteId"])
        note["pitch"] = top-v
    source = encode(data)
    note["pitch"] = top+1
    return source, encode(data)


def generate(root, render_pair=take, *, top=81):
    root.mkdir(parents=True)
    source, edit = scores(top)
    (root/"love.ostf").write_bytes(source)
    (root/"edit.ostf").write_bytes(edit)
    with ProcessPoolExecutor(max_workers=2) as pool:
        for pair in (("old", "new"), ("old-swap", "new-swap"), ("partial", "fresh")):
            list(pool.map(render_pair, [(root, label) for label in pair]))


def measure_h2(x, midi):
    block = x[960:2400]
    window = [v*math.sin(math.pi*i/1439)**2 for i, v in enumerate(block)]
    def amplitude(hz):
        return abs(sum(v*cmath.exp(-math.tau*1j*hz*i/48000) for i,v in enumerate(window)))
    nominal = 440*2**((midi-69)/12)
    f = max(range(round(nominal*.91), round(nominal*1.05)), key=amplitude)
    return f, 20*math.log10(amplitude(2*f)/amplitude(f))


def probes(root, name, job, states, before):
    # Hold the incoming state fixed. A short isolated syllable is a renderer
    # probe, not a second score with rewritten phonetic annotations.
    part = deepcopy(suffix(job, states[25], 25))
    part["phonemes"] = part["phonemes"][:2]
    onset, vowel = part["phonemes"]
    note = next(n for n in part["notes"] if n["id"] == onset["resolvedNoteId"])
    part["pcm"]["frameCount"] = vowel["endFrame"]-onset["startFrame"]
    rows = []
    for midi in (64, 76, 79, 80, 81, 82, 83, 84):
        note["midi"] = midi
        pair = []
        for symbol in "mn":
            onset["symbol"] = symbol
            a, b = [samples(base64.b64decode(render(part, caps, PROFILES[name])["audio"]))
                    for caps in (before, job["capabilities"])]
            assert len(a) == len(b) and a[:144] == b[:144] and a[2848:] == b[2848:]
            if symbol == "m" or midi <= 76:
                assert a == b
            if midi >= 80 and symbol == "n":
                f, old = measure_h2(a, midi)
                g, new = measure_h2(b, midi)
                assert abs(f-g) <= 1 and new < 0 and new < old
                assert abs(db(a[:4000])-db(b[:4000])) < .2
                rows.append(dict(midi=midi, hz=f, old=old, new=new))
            if midi == 81 and symbol == "n":
                matched(root/f"ni-{name}-ab.wav", [list(a), list(b)])
            pair.append(list(b))
        if midi in (64, 81):
            matched(root/f"mi-ni-{name}-{midi}.wav", pair)
    return rows


def measure(args):
    root, swap = args
    tag = "-swap" if swap else ""
    dirs = [root/(label+tag) for label in ("old", "new")]
    matched(root/f"duet{tag}-ab.wav", [read_stem(d/"mix.wav") for d in dirs])
    rows = []
    for v in range(2):
        name = "compact" if swap != bool(v) else "extended"
        (old, raw, points), (job, pcm, states) = [previous(d, v) for d in dirs]
        assert points == states and not job["unsupported"]
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        caps = job["capabilities"]
        assert caps["nFundamental"] and caps["engineId"] != old["capabilities"]["engineId"]
        assert caps["timing"] == old["capabilities"]["timing"] and caps["timing"]["lookaheadFrames"] >= 7680
        assert job["pcm"]["startFrame"] == 24923
        a = states[25]["frame"]-24923
        x, y = samples(raw), samples(pcm)
        assert len(x) == len(y) == (355929 if v else 360292)
        assert x[:a+144] == y[:a+144] and x[a+2848:] == y[a+2848:]
        assert max(map(abs, y)) < 32767
        matched(root/f"voice{v}{tag}-ab.wav", [list(x), list(y)])
        f, left = measure_h2(x[a:], 81-v)
        g, right = measure_h2(y[a:], 81-v)
        delta = db(y[a:a+4000])-db(x[a:a+4000])
        assert f == g and left > 0 > right and abs(delta) < .1
        part = suffix(job, states[25], 25)
        result = render(part, caps, PROFILES[name])
        assert result["checkpoints"] == states[25:] and base64.b64decode(result["audio"]) == pcm[2*a:]
        row = dict(profile=name, midi=81-v, hz=f, old=left, new=right, deltaDb=delta)
        print(row, flush=True)
        if v == 0:
            row["probes"] = probes(root, name, job, states, old["capabilities"])
        rows.append(row)
    return rows


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(measure, [(root, False), (root, True)]))
    (root/"harmonics.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
