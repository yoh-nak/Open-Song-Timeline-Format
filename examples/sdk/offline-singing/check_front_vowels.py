"""Compare the /i e/ in 波へ、青い空 in two singer assignments."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_vowel_contrast import (FLAGS, ON, PROFILES, encode, matched, previous, pulse_positions,
                                  read_stem, render, samples, source, spectrum, suffix, take)


def score(edit):
    data = json.loads(source(False, True))
    lyrics = data["lyrics"]
    lyrics["phrases"][1]["text"] = "なみへ、あおいそら"
    unit = deepcopy(lyrics["units"][9])
    unit.update(id="unit.he.line1", text="へ", pronunciation="え")
    unit["phonetics"][0]["symbols"] = ["e"]
    lyrics["units"].insert(9, unit)
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        note = clip["notes"][9]
        original = deepcopy(note)
        note.update(id=track["id"]+".he.line1", duration=160)
        if edit and not v:
            note["pitch"] -= 1
        original["start"] += 160
        original["duration"] -= 160
        clip["notes"].insert(10, original)
        perf["noteIds"].insert(9, note["id"])
        phones = perf["phonemeEvents"]
        a = phones[15]
        e = dict(a, id=note["id"]+".e", unitId=unit["id"], noteId=note["id"], symbol="e", duration=160)
        a["start"] += 160
        a["duration"] -= 160
        phones.insert(15, e)
        links = lyrics["alignments"]
        index = next(i for i, link in enumerate(links) if link["noteIds"] == [original["id"]])
        links.insert(index, dict(id="link."+note["id"], voiceId=perf["voiceId"],
                                 noteIds=[note["id"]], unitIds=[unit["id"]]))
    return encode(data)


def prepare(args):
    root, label = args
    flags = FLAGS if label.startswith("old") else ON
    modes = take(score(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score(False))
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ("old", "new", "old-swap", "new-swap", "fresh")
        list(pool.map(prepare, [(root, label) for label in labels]))
    modes = take(score(True), root/"partial", ON, False, root/"new")
    assert modes == ["partial", "reused"]


def reverse_probe(job, states, name):
    probe = deepcopy(suffix(job, states[13], 13))
    probe["phonemes"] = probe["phonemes"][:3]
    probe["pcm"]["frameCount"] = probe["phonemes"][-1]["endFrame"]-probe["pcm"]["startFrame"]
    probe["phonemes"][1]["symbol"] = "e"
    probe["phonemes"][2]["symbol"] = "i"
    for midi in (60, 64, 67, 69, 72):
        probe["notes"][8]["midi"] = midi
        pair = [render(probe, dict(job["capabilities"], eHarmonics=enabled), PROFILES[name])
                for enabled in (False, True)]
        assert pair[0]["audio"] == pair[1]["audio"]


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert not job["unsupported"] and points == states
    assert job["capabilities"]["eHarmonics"]
    assert job["capabilities"]["timing"]["lookaheadFrames"] >= 15360
    reverse_probe(job, states, name)
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert [phone["symbol"] for phone in job["phonemes"][13:17]] == ["m", "i", "e", "a"]
    origin = job["pcm"]["startFrame"]
    start, a, b = (states[k]["frame"]-origin for k in (14, 15, 16))
    x, y = samples(raw), samples(pcm)
    part = suffix(job, states[15], 15)
    legacy = render(part, dict(job["capabilities"], eHarmonics=False), PROFILES[name])
    z = samples(base64.b64decode(legacy["audio"]))
    assert legacy["checkpoints"] == states[15:]
    assert z[:576] == y[a:a+576] and z[b-a-576:] == y[b-576:]
    assert x[start:a+576] == y[start:a+576] and x[b-576:] == y[b-576:]
    assert max(map(abs, y[a:b])) < 32767
    first = spectrum(y, (start+a)//2)
    distances = [math.dist(first, spectrum(data, (b-a)//2)) for data in (x[a:], z, y[a:])]
    delta = 10*math.log10(sum(t*t for t in y[a:b])/sum(t*t for t in x[a:b]))
    print(name, v, "off, fixed, tuned", *(round(d, 3) for d in distances), "dB", round(delta, 3), flush=True)
    assert distances[2] > max(distances[:2]) and abs(delta) < .2
    assert pulse_positions(part, pcm[2*a:], name) == pulse_positions(
        suffix(old, states[15], 15), raw[2*a:], name)
    if not v:
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        matched(root/f"{name}-full.wav", mixes)
        left = states[11]["frame"]-origin
        right = job["phonemes"][22]["endFrame"]-origin
        clips = [list(y[left:a])+list(t[:right-a]) for t in (z, y[a:])]
        for clip in clips:
            for i in range(240):
                clip[i] = round(clip[i]*i/240)
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"{name}-lead.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
