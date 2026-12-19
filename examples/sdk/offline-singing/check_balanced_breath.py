"""Render a Japanese/Spanish duet ending on 愛 and probe the release across pitches."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_aligned_breath import (BASE, COMPACT, EXTENDED, PROFILES, db, encode, matched, previous,
                                  read_stem, render, run, samples, suffix, transpose)


def score(edit):
    data = json.loads(transpose(0))
    lyrics = data["lyrics"]
    lyrics["phrases"][-1]["text"] = "mi mano、あの愛"
    data["song"]["title"] = "。".join(p["text"] for p in lyrics["phrases"])
    unit = lyrics["units"][-1]
    unit.update(text="い", pronunciation="い")
    unit["phonetics"][0]["symbols"] = ["i"]
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        event = clip["vocalPerformances"][0]["phonemeEvents"][-1]
        event["symbol"] = "i"
        if v:
            clip["notes"][-1]["duration"] = event["duration"] = 864
            if edit:
                clip["notes"][-1]["pitch"] += 1
    return encode(data)


def prepare(args, before=(), extra=("--balanced-breath",)):
    root, label = args
    lead, lower = (COMPACT, EXTENDED) if label.endswith("-swap") else (EXTENDED, COMPACT)
    flags = BASE+["--breath-fade", *before]
    if not label.startswith("old"):
        flags += extra
    prior = root/"new" if label == "partial" else None
    source = (root/("edit.ostf" if label in ("partial", "fresh") else "love.ostf")).read_bytes()
    reports = run(source, root/label, lower+flags, routes={"voice.lead": lead+flags},
                  strict=True, mix=True, reuse=prior, voice_ends=True)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    assert modes == (["reused", "partial"] if prior else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    (root/"love.ostf").write_bytes(score(False))
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        for pair in (("old", "new"), ("old-swap", "new-swap"), ("partial", "fresh")):
            list(pool.map(prepare, [(root, label) for label in pair]))


def levels(x):
    body = db(x[-14880:-10080])
    return [body, db(x[-960:-480])-body, db(x[-480:])-body]


def check_pair(x, y):
    assert len(x) == len(y) and x[:-2160] == y[:-2160] and y[-1] == 0
    assert all(abs(q) <= abs(p) and p*q >= 0 for p, q in zip(x[-2160:], y[-2160:]))
    a, b = levels(x), levels(y)
    if a[1] <= -26:
        assert x == y
    else:
        assert 0 < a[1]-b[1] <= 3.01 and b[2] < a[2]
    return dict(before=a, after=b)


def measure(args):
    root, tag, name = args
    dirs = [root/(label+tag) for label in ("old", "new")]
    matched(root/f"duet{tag}-ab.wav", [read_stem(d/"mix.wav") for d in dirs])
    lines = []
    for v in range(2):
        (old, raw, points), (job, pcm, states) = [previous(d, v) for d in dirs]
        assert not job["unsupported"] and points == states
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        assert job["capabilities"]["engineId"] != old["capabilities"]["engineId"]
        assert job["capabilities"]["balancedBreath"] and job["pcm"]["startFrame"] == 24923
        x, y = samples(raw), samples(pcm)
        assert len(x) == (355929 if v else 360292)
        matched(root/f"voice{v}{tag}-ab.wav", [list(x), list(y)])
        lines.append(check_pair(x, y))
    # The lower voice ends before its companion. Resume with its original
    # incoming state and vary only the last target note and vowel.
    part = deepcopy(suffix(job, states[-1], 35))
    phone = part["phonemes"][0]
    note = next(n for n in part["notes"] if n["id"] == phone["resolvedNoteId"])
    assert note["midi"] == 62 and phone["symbol"] == "i"
    rows = []
    for midi in (57, 62, 67, 72):
        note["midi"] = midi
        for symbol in "ai":
            phone["symbol"] = symbol
            results = [render(part, j["capabilities"], PROFILES[name]) for j in (old, job)]
            left, right = [base64.b64decode(r["audio"]) for r in results]
            assert all(r["checkpoints"] == states[-1:] for r in results)
            if midi == 62 and symbol == "i":
                offset = 2*(states[-1]["frame"]-24923)
                assert left == raw[offset:] and right == pcm[offset:]
            row = check_pair(samples(left), samples(right))
            rows.append(dict(midi=midi, vowel=symbol, **row))
    note["midi"] = 62
    part["pitchCurves"].append(dict(targetNoteId=note["id"], interpolation="linear",
        points=[dict(frame=phone["startFrame"], value=0), dict(frame=phone["endFrame"], value=25)]))
    a, b = [render(part, j["capabilities"], PROFILES[name]) for j in (old, job)]
    assert a["audio"] == b["audio"]
    print(name, lines, sum(r["before"] != r["after"] for r in rows), flush=True)
    return dict(lower=name, lines=lines, probes=rows)


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(measure, [(root, "", "compact"), (root, "-swap", "extended")]))
    (root/"balance.json").write_bytes(encode(dict(columns=["bodyDbfs", "last10RelativeDb", "tailRelativeDb"],
                                                results=results)))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
