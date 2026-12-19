"""Probe the vowel-to-tap approach, including one-frame changes at 28 ms."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_tap_arrival import (ON, PROFILES, level, matched, previous, pulse_positions,
                               read_stem, render, samples, score as original, suffix, take)
from check_phrase_v2 import encode

LINKED = ON+["--tap-approach"]


def score(edit):
    data = json.loads(original(False))
    if edit:
        events = data["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        events[15]["duration"] += 8
        events[16]["start"] += 8
        events[16]["duration"] -= 8
    return encode(data)


def prepare(args):
    root, label = args
    flags = ON if label.startswith("old") else LINKED
    modes = take(score(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score(False))
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ("old", "new", "old-swap", "new-swap", "fresh")
        list(pool.map(prepare, [(root, label) for label in labels]))
    # Moving a phoneme boundary invalidates the edited stem's checkpoints.
    modes = take(score(True), root/"retimed", LINKED, False, root/"new")
    assert modes == ["full", "reused"]
    pitch = original(True)
    (root/"pitch.ostf").write_bytes(pitch)
    modes = take(pitch, root/"partial", LINKED, False, root/"new")
    assert modes == ["partial", "reused"]
    modes = take(pitch, root/"pitch-fresh", LINKED, False)
    assert modes == ["full", "full"]


def rise(x, start, end):
    return max(level(x, t) for t in range(start-576, max(start, end-912), 48))-level(x, start-1152)


def sweep(job, states, name):
    probe = deepcopy(suffix(job, states[15], 15))
    events = probe["phonemes"] = probe["phonemes"][:3]
    origin = probe["pcm"]["startFrame"]
    probe["pcm"]["frameCount"] = events[-1]["endFrame"]-origin
    end = events[2]["startFrame"]-origin
    results = {}
    for length in (864, 1152, 1343, 1344, 1345, 1440, 1536, 1667, 1728, 1920, 2112, 2400, 2880):
        start = end-length
        events[0]["endFrame"] = events[1]["startFrame"] = start+origin
        reply = render(probe, job["capabilities"], PROFILES[name])
        x = samples(base64.b64decode(reply["audio"]))
        results[length] = (level(x, end), rise(x, start, end))
        assert max(map(abs, x)) < 32767
    step = max(abs(results[k][0]-results[k-1][0]) for k in (1344, 1345))
    print(name, "28 ms maximum one-frame change", round(step, 5), flush=True)
    assert step < .03
    return results


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert not job["unsupported"]
    assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"retimed", v) == previous(root/"fresh", v)
    assert previous(root/"partial", v) == previous(root/"pitch-fresh", v)
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    edited = previous(root/"retimed", v)[0]
    assert job["notes"] == edited["notes"] and job["pitchCurves"] == edited["pitchCurves"]
    if not v:
        assert edited["phonemes"][16]["startFrame"] > job["phonemes"][16]["startFrame"]
        assert edited["phonemes"][16]["endFrame"] == job["phonemes"][16]["endFrame"]
    origin = job["pcm"]["startFrame"]
    start, end = (states[k]["frame"]-origin for k in (16, 17))
    x, y = samples(raw), samples(pcm)
    assert x[:start-768] == y[:start-768] and x[end-912:] == y[end-912:]
    if v:
        assert raw == pcm
    else:
        print(name, "lead rise", *(round(rise(z, start, end), 3) for z in (x, y)), flush=True)
        assert rise(y, start, end) < rise(x, start, end)-2
        before, after = sweep(old, points, name), sweep(job, states, name)
        assert all(after[k][1] <= before[k][1] for k in before)
        assert all(after[k] == before[k] for k in before if k >= 2112)
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        print(name, "duet rise", *(round(rise(z, start, end), 3) for z in mixes), flush=True)
        matched(root/f"{name}-full.wav", mixes)
        left, right = states[11]["frame"]-origin, job["phonemes"][24]["endFrame"]-origin
        clips = [list(z[left:right]) for z in (x, y)]
        for clip in clips:
            for i in range(240):
                clip[i] = round(clip[i]*i/240)
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"{name}-lead.wav", clips)
    offset = states[15]["frame"]-origin
    assert pulse_positions(suffix(old, points[15], 15), raw[2*offset:], name) == pulse_positions(
        suffix(job, states[15], 15), pcm[2*offset:], name)
    reply = render(suffix(job, states[16], 16), job["capabilities"], PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm[2*start:]
    assert reply["checkpoints"] == states[16:]


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    for edit, reference in (("retimed", "fresh"), ("partial", "pitch-fresh")):
        mix = (target/edit/"mix.wav").read_bytes()
        assert mix == (target/reference/"mix.wav").read_bytes()
        assert mix != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
