"""Vibrato on a short held vowel between two written bends."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_curve_vibrato_exit import (COMPACT, EXTENDED, FLAGS, JOIN, POLICY, PROFILES, encode,
                                      level, pitch_cents, previous, render, run, samples, song, suffix)
from check_vibrato_phase import matched

FLAGS_ON = FLAGS+["--curve-vibrato-entry", "--curve-vibrato-exit", "--vibrato-onset-ms", "100"]


def score(edit=False):
    data = json.loads(song(edit))
    clip = data["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    for items in (clip["notes"], perf["phonemeEvents"]):
        items[-2]["duration"] = 336
        items[-1].update(start=1296, duration=1584)
    perf["pitchCurves"][-1]["points"][0]["at"] = 1296
    return encode(data)


def take(args):
    root, name, label = args
    cmd = COMPACT if name == "compact" else EXTENDED
    policy = json.loads(POLICY)
    row = policy["choices"][0]
    row.update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    for field in ("sourceTicks", "ticks"):
        row["timing"][field][3] = 2256
    flags = FLAGS_ON if label != "dry" else FLAGS_ON+["--vibrato-depth", "0"]
    prior = root/(name+"-new") if label == "edit" else None
    reports = run(score(label in ("edit", "fresh")), root/(name+"-"+label), EXTENDED+JOIN,
                  routes={"voice.lead": cmd+flags}, strict=True, mix=True, ipa_choices=encode(policy),
                  reuse=prior)
    modes = [r["mode"] for r in reports]
    print(name, label, modes, flush=True)
    assert modes == (["full", "reused"] if prior else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    (root/"bend.ostf").write_bytes(score())
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        for label in ("dry", "new", "edit", "fresh"):
            list(pool.map(take, [(root, name, label) for name in ("compact", "extended")]))


def split_probe(part, raw, profile, ms):
    # The 60 BPM portion has 50 frames per tick. Split the first
    # uncurved note while preserving the same unit and attack ID.
    split = deepcopy(part)
    frame = 60000+48*ms
    tick = 1920+48*ms//50
    for key in ("notes", "phonemes"):
        items = split[key]
        left = items[-2]
        right = dict(left, id=left["id"]+".split", startFrame=frame)
        left["endFrame"] = frame
        if key == "notes":
            left["endTick"] = right["startTick"] = tick
        else:
            right["resolvedNoteId"] = right["note_id"] = split["notes"][-2]["id"]
            left["end_tick"] = right["start_tick"] = tick
        items.insert(-1, right)
    caps = split["capabilities"]
    result = render(split, caps, profile)
    assert base64.b64decode(result["audio"]) == raw
    points = result["checkpoints"]
    tail = render(suffix(split, points[1], 1), caps, profile)
    assert base64.b64decode(tail["audio"]) == raw[2*(frame-60000):]
    assert tail["checkpoints"] == points[1:]


def verify_voice(args):
    root, name = args
    profile = PROFILES[name]
    dry, new, edit, fresh = [root/(name+"-"+label) for label in ("dry", "new", "edit", "fresh")]
    assert previous(edit, 0) == previous(fresh, 0)
    lower = previous(edit, 1)
    prior = previous(new, 1)
    assert lower == previous(fresh, 1) and lower[1:] == prior[1:]
    assert {k for k in lower[0] if lower[0][k] != prior[0][k]} == {"sourceSha256", "requestId"}
    assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes() != (new/"mix.wav").read_bytes()
    old, straight, _ = previous(dry, 0)
    job, pcm, states = previous(new, 0)
    assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
    assert job["pcm"]["startFrame"] == 21000 and len(pcm) == len(straight) == 270960
    assert [p["frame"] for p in states] == [21000, 24000, 60000, 76800]
    assert not job["unsupported"] and pcm[:2*43800] == straight[:2*43800]
    caps = job["capabilities"]
    assert caps["vibratoOnsetMs"] == 100 and caps["curveVibratoExit"]
    a, b = [samples(p) for p in (straight, pcm)]
    matched(root/f"{name}-ab.wav", [list(a), list(b)])
    peaks = [max(map(abs, pitch_cents(x, 15000, 79))) for x in (a, b)]
    assert peaks[0] < 1 and 2 < peaks[1] < 6
    # Probe the written bends before and after the uncurved gate.
    for x in (a, b):
        for frame, target in ((48000, 7850), (116400, 7950)):
            peak = max(range(target-20, target+21), key=lambda p: level(x, frame-21000, p/100))
            assert abs(peak-target) <= 5
    part = suffix(job, states[2], 2)
    raw = pcm[2*39000:]
    for ms in (50, 100, 200):
        split_probe(part, raw, profile, ms)
    for onset in (210, 260, 360):
        # At most 140 ms remain. The next authored bend takes priority.
        off = render(part, dict(caps, vibratoOnsetMs=onset), profile)
        assert base64.b64decode(off["audio"]) == straight[2*39000:]
    return dict(singer=name, peakCents=peaks)


def verify(root):
    assert (root/"bend.ostf").read_bytes() == score() and (root/"edit.ostf").read_bytes() == score(True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(verify_voice, [(root, n) for n in ("compact", "extended")]))
    (root/"bend.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
