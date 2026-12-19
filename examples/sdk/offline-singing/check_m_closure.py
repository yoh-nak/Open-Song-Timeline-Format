"""Compare the nasal pole in mi mano across both singer assignments."""
import base64
import cmath
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys

from check_balanced_breath import (PROFILES, db, encode, matched, prepare, previous,
                                   read_stem, render, samples, score, suffix)


def take(args):
    prepare(args, ("--balanced-breath",), ("--m-closure",))


def generate(root):
    root.mkdir(parents=True)
    source = score(False)
    (root/"love.ostf").write_bytes(source)
    edit = json.loads(source)
    clip = edit["tracks"][1]["clips"][0]
    target = clip["vocalPerformances"][0]["phonemeEvents"][25]["noteId"]
    next(n for n in clip["notes"] if n["id"] == target)["pitch"] += 1
    (root/"edit.ostf").write_bytes(encode(edit))
    with ProcessPoolExecutor(max_workers=2) as pool:
        for pair in (("old", "new"), ("old-swap", "new-swap"), ("partial", "fresh")):
            list(pool.map(take, [(root, label) for label in pair]))


def harmonic(x, center):
    # Fit the strongest fundamental in the fixture's E4-to-Bb4 approach
    # and measure the third harmonic with the same 20 ms Hann window.
    window = [v*math.sin(math.pi*i/959)**2 for i, v in enumerate(x[center-480:center+480])]

    def amplitude(hz):
        return abs(sum(v*cmath.exp(-math.tau*1j*hz*i/48000) for i, v in enumerate(window)))

    f = max(range(300, 401), key=amplitude)
    return f, 20*math.log10(amplitude(3*f)/amplitude(f))


def measure(args):
    root, swap = args
    tag = "-swap" if swap else ""
    dirs = [root/(label+tag) for label in ("old", "new")]
    mixes = [read_stem(d/"mix.wav") for d in dirs]
    matched(root/f"duet{tag}-ab.wav", mixes)
    rows = []
    for v in range(2):
        name = "compact" if swap != bool(v) else "extended"
        (old, raw, points), (job, pcm, states) = [previous(d, v) for d in dirs]
        assert not job["unsupported"] and points == states
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        caps = job["capabilities"]
        assert caps["engineId"] != old["capabilities"]["engineId"] and caps["mClosure"]
        assert caps["timing"] == old["capabilities"]["timing"] and caps["timing"]["lookaheadFrames"] >= 7680
        origin = job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert origin == 24923 and len(x) == len(y) == (355929 if v else 360292)
        if v == 0:
            # The next Japanese vowel is contiguous. Fade only the excerpt
            # boundary inside /o/ so the cut does not add a click.
            start = job["phonemes"][25]["startFrame"]-origin
            stop = job["phonemes"][30]["endFrame"]-origin
            clips = []
            for mix in mixes:
                clip = list(mix[start:stop])
                for i in range(480):
                    clip[-1-i] = round(clip[-1-i]*math.sin(math.pi*i/958)**2)
                clips.append(clip)
            matched(root/f"mi-mano{tag}-ab.wav", clips)
        matched(root/f"voice{v}{tag}-ab.wav", [list(x), list(y)])
        cursor = 0
        for k in (2, 13, 25, 27):
            event = job["phonemes"][k]
            a, b = event["startFrame"]-origin, event["endFrame"]-origin
            assert event["symbol"] == "m" and x[cursor:a+144] == y[cursor:a+144]
            cursor = b-1152
            assert abs(db(x[a:b])-db(y[a:b])) < .01 and max(map(abs, y[a:b])) < 32767
            if k in (25, 27):
                center = a+(2000 if k == 25 else 900)
                f, before = harmonic(x, center)
                g, after = harmonic(y, center)
                assert abs(f-g) <= 1
                assert 3 < after-before < 5 if k == 25 else 0 <= after-before < 1.5
                rows.append(dict(voice=v, profile=name, index=k, hz=f, before=before, after=after))
        assert x[cursor:] == y[cursor:]
        part = suffix(job, states[25], 25)
        resumed = render(part, caps, PROFILES[name])
        assert resumed["checkpoints"] == states[25:]
        assert base64.b64decode(resumed["audio"]) == pcm[2*(states[25]["frame"]-origin):]
    print(tag, rows, flush=True)
    return rows


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(measure, [(root, False), (root, True)]))
    (root/"harmonics.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
