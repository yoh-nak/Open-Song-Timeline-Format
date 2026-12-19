"""Measure sustained vowels before a short written rest and a nasal pickup."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_phrase_v5 import (NEW, PROFILES, cents, level, matched, previous, pulse_positions,
                             read_stem, render, samples, score as original, suffix, take)
from check_phrase_v2 import encode

CLOSE = NEW+["--close-phrases"]


def score(edit):
    data = json.loads(original(edit))
    for track in data["tracks"]:
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        for k, gap in ((10, 8), (24, 24)):
            event = events[k]
            note = next(n for n in clip["notes"] if n["id"] == event["noteId"])
            duration = events[k+1]["start"]-gap-event["start"]
            event["duration"] = note["duration"] = duration
    return encode(data)


def prepare(args):
    root, label = args
    flags = NEW if label.startswith("old") else CLOSE
    modes = take(score(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score(False))
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ("old", "new", "old-swap", "new-swap", "fresh")
        list(pool.map(prepare, [(root, label) for label in labels]))
    modes = take(score(True), root/"partial", CLOSE, False, root/"new")
    assert modes == ["partial", "reused"]


def sweep(job, states, name):
    # Move only the end of the vowel. The consonant clock stays fixed.
    part = deepcopy(suffix(job, states[10], 10))
    part["phonemes"] = part["phonemes"][:2]
    event, pickup = part["phonemes"]
    note = next(n for n in part["notes"] if n["id"] == event["resolvedNoteId"])
    origin = part["pcm"]["startFrame"]
    part["pcm"]["frameCount"] = pickup["endFrame"]-origin
    caps = job["capabilities"]
    results = {}
    for gap in (0, 1, 2879, 2880, 2881, 12000):
        end = event["endFrame"] = note["endFrame"] = pickup["startFrame"]-gap
        b = end-origin
        data = base64.b64decode(render(part, caps, PROFILES[name])["audio"])
        x = samples(data)
        assert not any(x[b:b+gap])
        if gap == 0 or gap >= 2880:
            reference = render(part, dict(caps, closePhrases=False), PROFILES[name])
            assert base64.b64decode(reference["audio"]) == data
        if gap != 12000:
            phase = pulse_positions(part, data, name)
            results[gap] = cents(phase, b-480, note["midi"]), level(x, b-432)
    print(name, "frames, cents at -10 ms, level at -9 ms",
          [(g, round(p, 3), round(d, 3)) for g, (p, d) in results.items()], flush=True)
    for a, b in ((0, 1), (2879, 2880), (2880, 2881)):
        assert abs(results[a][0]-results[b][0]) < .05
        assert abs(results[a][1]-results[b][1]) < (2.5 if not a else .1)


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert not job["unsupported"] and job["capabilities"]["closePhrases"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    origin = job["pcm"]["startFrame"]
    x, y = samples(raw), samples(pcm)
    cursor = 0
    for k, gap in ((10, 285), (24, 1000)):
        b = job["phonemes"][k]["endFrame"]-origin
        assert states[k+1]["frame"]-origin == b+gap
        assert not any(y[b-1:b+gap])
        assert x[cursor:b-10560] == y[cursor:b-10560]
        cursor = b+gap
        drops = [level(z, b-2880)-level(z, b-432) for z in (x, y)]
        print(name, v, gap, "drop dB", *(round(d, 3) for d in drops), flush=True)
        assert abs(drops[1]) < 2 and drops[0] > 5
    assert x[cursor:] == y[cursor:]
    offset = states[24]["frame"]-origin
    reply = render(suffix(job, states[24], 24), job["capabilities"], PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
    assert reply["checkpoints"] == states[24:]
    if not v:
        sweep(job, states, name)
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        matched(root/f"{name}-full.wav", mixes)
        matched(root/f"{name}-lead.wav", [list(x), list(y)])
        # Keep both short rests in context with the nasal pickups.
        clips = [[], []]
        for k in (10, 24):
            b = job["phonemes"][k]["endFrame"]-origin
            for clip, stem in zip(clips, (x, y)):
                excerpt = list(stem[b-24000:b+14400])
                for i in range(240):
                    excerpt[i] = round(excerpt[i]*i/240)
                    excerpt[-1-i] = round(excerpt[-1-i]*i/240)
                if clip:
                    clip.extend([0]*12000)
                clip.extend(excerpt)
        matched(root/f"{name}-rests.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
