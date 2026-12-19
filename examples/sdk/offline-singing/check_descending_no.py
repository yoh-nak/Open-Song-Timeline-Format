"""Check a descending pre-note n before o in a two-part phrase."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys

from check_wide_m import (OPTIONS, PROFILES, db, encode, generate, matched, measure,
                          prepare, previous, read_stem, render, samples, suffix, trace)


def take(args):
    prepare(args, (*OPTIONS, "--ni-bridge", "--ni-balance", "--ni-range", "--wide-m"),
            ("--descending-no",))


def controls(job, states, name, before):
    part = deepcopy(suffix(job, states[28], 28))
    part["phonemes"] = part["phonemes"][:3]
    left, nasal, right = part["phonemes"]
    part["pcm"]["frameCount"] = right["endFrame"]-left["startFrame"]
    target = next(n for n in part["notes"] if n["id"] == nasal["resolvedNoteId"])

    def unchanged():
        a, b = [render(part, c, PROFILES[name]) for c in (before, job["capabilities"])]
        assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]

    for pitch in (64, 56, 72):
        target["midi"] = pitch
        unchanged()
    target["midi"] = 60
    right["symbol"] = "a"
    unchanged()
    right["symbol"] = "o"
    part["pitchCurves"].append(dict(targetNoteId=target["id"], interpolation="linear",
        points=[dict(frame=target["startFrame"], value=10), dict(frame=target["endFrame"], value=25)]))
    unchanged()


def compare(args):
    root, tag = args
    dirs = [root/(label+tag) for label in ("old", "new")]
    mixes = [read_stem(d/"mix.wav") for d in dirs]
    matched(root/f"duet{tag}-ab.wav", mixes)
    (_, a, checkpoints), (_, b, revised) = [previous(d, 0) for d in dirs]
    assert a == b and checkpoints == revised
    name = "extended" if tag else "compact"
    entries = [previous(d, 1) for d in dirs]
    (old, raw, points), (job, pcm, states) = entries
    caps = job["capabilities"]
    assert caps["descendingNo"] and caps["engineId"] != old["capabilities"]["engineId"]
    assert not job["unsupported"] and points[:5] == states[:5] and points[11:30] == states[11:30]
    assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
    assert [p["frame"] for p in points] == [s["frame"] for s in states]
    origin = job["pcm"]["startFrame"]
    assert origin == 24923 and len(raw) == len(pcm) == 2*355929
    assert [p["symbol"] for p in job["phonemes"][28:31]] == ["a", "n", "o"]
    assert [s["frame"] for s in states[28:31]] == [291099, 298099, 301099]
    offset = 2*(states[29]["frame"]-origin)
    assert [s["frame"] for s in states[4:7]] == [42692, 46154, 52615]
    first = 2*(42692-origin)
    reset = 2*(states[11]["frame"]-origin)
    assert raw[:first] == pcm[:first] and raw[reset:offset] == pcm[reset:offset]
    assert max(map(abs, samples(pcm))) < 32767
    early = [samples(p[first:]) for p in (raw, pcm)]
    closure = [db(z[:3462]) for z in early]
    assert .8 < closure[0]-closure[1] < 1.5
    assert abs(db(early[0][4462:9923])-db(early[1][4462:9923])) < .15
    result = render(suffix(job, states[29], 29), caps, PROFILES[name])
    assert base64.b64decode(result["audio"]) == pcm[offset:] and result["checkpoints"] == states[29:]
    (x, phases), (y, revised) = [trace(e, name, 28) for e in entries]
    assert phases == revised
    a, b = [measure(z, phases) for z in (x, y)]
    assert b["rmsCents"] < .85*a["rmsCents"] and b["peakCents"] < a["peakCents"]
    assert b["stepDb"] < a["stepDb"] and 0 < a["rmsDbfs"]-b["rmsDbfs"] < 1.5
    assert abs(db(x[11000:20000])-db(y[11000:20000])) < .1
    matched(root/f"lower{tag}-ab.wav", [list(samples(p)) for p in (raw, pcm)])
    print(name, a, b, flush=True)
    controls(job, states, name, old["capabilities"])
    return dict(singer=name, earlyDbfs=closure, old=a, new=b)


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(compare, [(root, ""), (root, "-swap")]))
    (root/"no.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, take, top=86)
    verify(root)
