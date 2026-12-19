"""Test high ni where the fundamental exceeds the original 1050 Hz ceiling."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys

from check_ni_balance import (OPTIONS, PROFILES, contour, db, encode, generate, matched, prepare,
                              previous, read_stem, render, samples, suffix)


def take(args):
    prepare(args, (*OPTIONS, "--ni-bridge", "--ni-balance"), ("--ni-range",))


def measure(x, edge, midi):
    result = contour(x, edge, midi)
    # Include the weak nasal onset, not just the final 24 ms near the vowel.
    levels = [db(x[i-192:i+192]) for i in range(edge-78*48, edge+120*48+1, 96)]
    result["wideStep"] = max(abs(a-b) for a, b in zip(levels, levels[1:]))
    return result


def sweep(job, states, name, before, root):
    part = deepcopy(suffix(job, states[25], 25))
    part["phonemes"] = part["phonemes"][:2]
    onset, vowel = part["phonemes"]
    note = next(n for n in part["notes"] if n["id"] == onset["resolvedNoteId"])
    part["pcm"]["frameCount"] = vowel["endFrame"]-onset["startFrame"]
    rows = []
    for midi in (80, 83, 84, 85, 86, 87, 88, 89, 93):
        note["midi"] = midi
        x, y = [samples(base64.b64decode(render(part, caps, PROFILES[name])["audio"]))
                for caps in (before, job["capabilities"])]
        if midi in (80, 83, 93):
            assert x == y
        a, b = [measure(z, 4000, midi) for z in (x, y)]
        if 84 <= midi <= 89:
            assert b["h2Peak"] < 0 and b["h3Peak"] < 0
        if midi == 85:
            matched(root/f"ni-{name}-85-ab.wav", [list(x), list(y)])
        rows.append([midi, a["wideStep"], b["wideStep"], b["h2Peak"], b["h3Peak"]])
    note["midi"] = 85
    part["pitchCurves"].append(dict(targetNoteId=note["id"], interpolation="linear",
        points=[dict(frame=note["startFrame"], value=0), dict(frame=note["endFrame"], value=25)]))
    guarded = [render(part, caps, PROFILES[name]) for caps in (before, job["capabilities"])]
    assert guarded[0]["audio"] == guarded[1]["audio"]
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
        caps = job["capabilities"]
        assert caps["niRange"] and caps["engineId"] != old["capabilities"]["engineId"]
        assert not job["unsupported"] and points[:26] == states[:26]
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        assert [p["frame"] for p in points] == [s["frame"] for s in states]
        origin = job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert origin == 24923 and len(x) == len(y) == (355929 if v else 360292)
        edge = states[26]["frame"]-origin
        assert x[:edge-4000] == y[:edge-4000] and max(map(abs, y)) < 32767
        matched(root/f"voice{v}{tag}-ab.wav", [list(x), list(y)])
        a, b = [measure(z, edge, 86-v) for z in (x, y)]
        print(name, v, a["wideStep"], b["wideStep"], b["h2Peak"], b["h3Peak"], flush=True)
        assert a["wideStep"] > 3 and b["wideStep"] < 1.6
        assert b["h2Peak"] < 0 and b["h3Peak"] < 0
        for k in (25, 26):
            result = render(suffix(job, states[k], k), caps, PROFILES[name])
            assert result["checkpoints"] == states[k:]
            assert base64.b64decode(result["audio"]) == pcm[2*(states[k]["frame"]-origin):]
        row = dict(singer=name, midi=86-v, old=a, new=b)
        if not v:
            row["sweep"] = sweep(job, states, name, old["capabilities"], root)
        rows.append(row)
    return rows


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(compare, [(root, False), (root, True)]))
    (root/"range.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, take, top=86)
    verify(root)
