"""Spanish me iré into Japanese あのそら, with two voice assignments."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_front_vowels import (ON, PROFILES, encode, matched, previous, pulse_positions,
                                read_stem, render, samples, score as original, suffix, take)
from check_s_attack_balance import level


def score(edit):
    data = json.loads(original(False))
    lyrics = data["lyrics"]
    lyrics["phrases"][1]["text"] = "no me iré、あのそら"
    words = ("no", "me", "i", "ré", "あ", "の", "そ", "ら")
    phones = ("no", "me", "i", "ɾe", "a", "no", "so", "ɾa")
    for k, unit in enumerate(lyrics["units"][7:15]):
        unit.update(text=words[k], pronunciation=words[k])
        unit["phonetics"][0].update(language="es" if k < 4 else "ja", symbols=list(phones[k]))
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        if edit and not v:
            clip["notes"][8]["pitch"] += 1
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        for k, symbol in ((12, "o"), (14, "e"), (15, "i"), (16, "e"), (17, "a"), (18, "o")):
            events[k]["symbol"] = symbol
        for k, symbol, ticks in ((18, "n", 72), (16, "ɾ", 40)):
            events[k-1]["duration"] -= ticks
            vowel = events[k]
            events.insert(k, dict(vowel, id=vowel["id"]+".onset", symbol=symbol,
                                  start=vowel["start"]-ticks, duration=ticks))
    return encode(data)


BALANCED = ON+["--ei-level"]


def prepare(args):
    root, label = args
    flags = ON if label.startswith("old") else BALANCED
    modes = take(score(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score(False))
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ("old", "new", "old-swap", "new-swap", "fresh")
        list(pool.map(prepare, [(root, label) for label in labels]))
    modes = take(score(True), root/"partial", BALANCED, False, root/"new")
    assert modes == ["partial", "reused"]


def dip(x, edge):
    return level(x, edge-75*48)-min(level(x, edge+t*48) for t in range(-20, 41))


def sweep(job, states, name):
    probe = deepcopy(suffix(job, states[14], 14))
    probe["phonemes"] = probe["phonemes"][:3]
    probe["pcm"]["frameCount"] = probe["phonemes"][-1]["endFrame"]-probe["pcm"]["startFrame"]
    edge = states[15]["frame"]-states[14]["frame"]
    changed = 0
    for midi in range(67, 80):
        probe["notes"][9]["midi"] = midi
        pair = []
        for enabled in (False, True):
            caps = dict(job["capabilities"], eiLevel=enabled)
            reply = render(probe, caps, PROFILES[name])
            pair.append(samples(base64.b64decode(reply["audio"])))
        x, y = pair
        if x == y:
            continue
        changed += 1
        assert midi > 67 and dip(y, edge) < dip(x, edge)
        peak = max(level(y, edge+i*48) for i in range(-30, 80))-level(y, edge-75*48)
        assert peak < .5 and max(map(abs, y)) < 32767, (name, midi, peak)
    print(name, changed, "changed of 13", flush=True)
    assert changed


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert job["capabilities"]["eiLevel"] and not job["unsupported"]
    assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    units = {u["id"]: u for u in job["units"]}
    for k, word, lang in ((14, "me", "es"), (15, "i", "es"), (17, "ré", "es"), (18, "あ", "ja")):
        event = job["phonemes"][k]
        unit = units[event["unit_id"]]
        assert unit["text"] == unit["pronunciation"] == word
        assert unit["phonetics"][0]["language"] == lang
        assert event["symbol"] in unit["phonetics"][0]["symbols"]
    origin = job["pcm"]["startFrame"]
    edge, stop = (states[k]["frame"]-origin for k in (15, 16))
    x, y = samples(raw), samples(pcm)
    assert points[:15] == states[:15] and points[16:] == states[16:]
    assert x[:edge-1440] == y[:edge-1440] and x[stop:] == y[stop:]
    if v:
        assert raw == pcm and points == states
    else:
        assert points[15] != states[15] and dip(y, edge) < dip(x, edge)-2
        sweep(job, states, name)
        assert max(map(abs, y[edge-1440:stop])) < 32767
        print(name, "lead dip", *(round(dip(z, edge), 3) for z in (x, y)), flush=True)
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        print(name, "mix dip", *(round(dip(z, edge), 3) for z in mixes), flush=True)
        matched(root/f"{name}-full.wav", mixes)
        left, right = states[11]["frame"]-origin, states[18]["frame"]-origin
        clips = [list(t[left:right]) for t in (x, y)]
        for clip in clips:
            for i in range(240):
                clip[i] = round(clip[i]*i/240)
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"{name}-lead.wav", clips)
    phases = [pulse_positions(suffix(j, marks[14], 14), data[2*(marks[14]["frame"]-origin):], name)
              for j, marks, data in ((old, points, raw), (job, states, pcm))]
    assert phases[0] == phases[1]
    reply = render(suffix(job, states[15], 15), job["capabilities"], PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
    assert reply["checkpoints"] == states[15:]


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
