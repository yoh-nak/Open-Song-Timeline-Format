"""Check the rising /e i/ in six fully transposed Japanese/Spanish duets."""
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys

from check_high_i import (OLD, db, encode, matched, onset, pcm_cents, previous, pulse_positions,
                          read_stem, samples, suffix, take, transpose)
from check_mi_arrival import PROFILES, render

BASE = OLD+["--upper-i"]
PAIRS = [(k, swap) for k in (3, 4, 5) for swap in (False, True)]


def prepare(args):
    root, shift, swap, label = args
    folder = root/f"{shift}{'-swap' if swap else ''}"
    prior = folder/"new" if label == "partial" else None
    flags = BASE if label == "old" else BASE+["--ei-bridge"]
    modes = take(transpose(shift, label in ("partial", "fresh")), folder/label, flags, swap, prior)
    assert modes == (["partial", "reused"] if prior else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    for shift in (3, 4, 5):
        (root/f"bird-{shift}.ostf").write_bytes(transpose(shift))
    (root/"edit-5.ostf").write_bytes(transpose(5, True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        tasks = [(root, k, swap, label) for k, swap in PAIRS for label in ("old", "new")]
        list(pool.map(prepare, tasks))
        list(pool.map(prepare, [(root, 5, False, label) for label in ("partial", "fresh")]))


def measure(args):
    root, k, swap = args
    folder = root/f"{k}{'-swap' if swap else ''}"
    name = "compact" if swap else "extended"
    paths = [folder/label for label in ("old", "new")]
    (old, raw, points), (job, pcm, states) = [previous(path, 0) for path in paths]
    assert {key for key in old if old[key] != job[key]} == {"capabilities", "requestId"}
    before, after = old["capabilities"], job["capabilities"]
    assert before["timing"] == after["timing"] and before["engineId"] != after["engineId"]
    assert after["range"]["stateFormat"] == before["range"]["stateFormat"]+"+ei-bridge/1"
    assert not job["unsupported"] and job["pcm"]["startFrame"] == 24923
    assert len(raw) == len(pcm) == 2*360292
    assert [s["frame"] for s in points] == [s["frame"] for s in states]
    assert [p["symbol"] for p in job["phonemes"][14:17]] == ["e", "i", "ɾ"]
    assert states[15]["frame"] == 167766
    assert previous(paths[0], 1)[1:] == previous(paths[1], 1)[1:]
    a, b = [states[i]["frame"]-24923 for i in (15, 16)]
    x, y = samples(raw), samples(pcm)
    assert x[:a-1440] == y[:a-1440] and x[a+768:] == y[a+768:]
    assert points[:15] == states[:15] and points[16:] == states[16:]
    assert max(map(abs, y)) < 32767
    assert all(abs(l) <= abs(r) and l*r >= 0 for l, r in zip(x, y, strict=True))
    left, right = [onset(t, a, b) for t in (x, y)]
    if k == 3 and swap:
        assert raw == pcm and points == states
    else:
        assert points[15] != states[15]
        assert right["rise"] < left["rise"] and right["gap"] < left["gap"]
    pitch, confidence = pcm_cents(y, a+2400, 72+k)
    assert abs(pitch) < .2 and confidence > .98
    if k == 5:
        # Check the new checkpoint code on a render starting exactly at /i/.
        part = suffix(job, states[15], 15)
        assert pulse_positions(part, pcm[2*a:], name) == pulse_positions(
            suffix(old, points[15], 15), raw[2*a:], name)
        for fault in ("wrong vowel", "short gate"):
            invalid = deepcopy(part)
            event = invalid["phonemes"][0]
            if fault == "wrong vowel":
                event["symbol"] = "a"
            else:
                event["endFrame"] = event["startFrame"]+59*48
            try:
                render(invalid, after, PROFILES[name])
            except ValueError as exc:
                assert "checkpoint" in str(exc)
                if fault == "short gate":
                    assert str(exc) == "invalid high i bridge checkpoint"
            else:
                raise AssertionError(f"accepted /i/ support with {fault}")
    matched(folder/"duet-ab.wav", [read_stem(path/"mix.wav") for path in paths])
    clips = []
    for data in (x, y):
        clip = list(data[a-12000:a+12000])
        for i in range(240):
            clip[i] = round(clip[i]*i/240)
            clip[-1-i] = round(clip[-1-i]*i/240)
        clips.append(clip)
    matched(folder/"join-ab.wav", clips)
    return dict(singer=name, midi=72+k, before=left, after=right, pitch=pitch)


def verify(root):
    for shift in (3, 4, 5):
        assert (root/f"bird-{shift}.ostf").read_bytes() == transpose(shift)
    assert (root/"edit-5.ostf").read_bytes() == transpose(5, True)
    for voice in (0, 1):
        assert previous(root/"5/partial", voice) == previous(root/"5/fresh", voice)
    assert (root/"5/partial/mix.wav").read_bytes() == (root/"5/fresh/mix.wav").read_bytes()
    assert (root/"5/new/mix.wav").read_bytes() != (root/"5/fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(measure, [(root, k, swap) for k, swap in PAIRS]))
    (root/"ei-bridge.json").write_bytes(encode(rows))
    for key in ("gap", "rise", "boundary"):
        print(key, [max(abs(r[version][key]) for r in rows) for version in ("before", "after")])


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
