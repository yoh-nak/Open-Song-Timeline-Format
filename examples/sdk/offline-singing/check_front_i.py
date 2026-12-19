"""Compare the first cycles and body of a high /i/ with both singer assignments."""
import base64
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from check_mi_arrival import pcm_cents, pulse_positions, PROFILES, render, suffix
from check_phrase_v6 import bird, encode, generate, matched, previous, read_stem, samples

BASE = ["--phrase-v6", "--close-support"]


def db(x):
    return 10*math.log10(sum(v*v for v in x)/len(x)/32768**2)


def levels(x):
    quarter = len(x)//4
    return db(x[:480]), db(x[quarter:-quarter])


def sweep(job, states, name):
    # A one-phone renderer probe with fixed incoming state. This is not a
    # transposition of the preceding score or a full musical transition.
    part = suffix(job, states[15], 15)
    part["phonemes"] = part["phonemes"][:1]
    phone = part["phonemes"][0]
    note = next(n for n in part["notes"] if n["id"] == phone["resolvedNoteId"])
    length = part["pcm"]["frameCount"] = phone["endFrame"]-phone["startFrame"]
    result = {}
    for midi in range(68, 78):
        note["midi"] = midi
        waves = []
        for active in (False, True):
            caps = dict(job["capabilities"], frontI=active)
            reply = render(part, caps, PROFILES[name])
            waves.append(samples(base64.b64decode(reply["audio"]))[:length])
        gaps = [body-head for head, body in map(levels, waves)]
        if midi in (68, 77):
            assert waves[0] == waves[1]
        else:
            assert 0 < gaps[1] < gaps[0]
        result[midi] = gaps
    return result


def measure(args):
    root, swap, voice = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(voice) else "extended"
    entries = [previous(root/(label+tag), voice) for label in ("old", "new")]
    (old, raw, points), (job, pcm, states) = entries
    assert not job["unsupported"] and job["capabilities"]["frontI"]
    assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
    assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    assert [s["frame"] for s in states] == [s["frame"] for s in points]
    k, midi, last = (3, 70, 10) if voice else (15, 72, 24)
    event = job["phonemes"][k]
    assert event["symbol"] == "i"
    assert next(n["midi"] for n in job["notes"] if n["id"] == event["resolvedNoteId"]) == midi
    origin = job["pcm"]["startFrame"]
    a, b, c = (states[i]["frame"]-origin for i in (k, k+1, k+2))
    assert origin == 24923 and len(raw) == len(pcm) == 2*360292
    assert raw[:2*a] == pcm[:2*a] and points[:k+1] == states[:k+1]
    end = states[last+1]["frame"]-origin
    assert raw[2*end:] == pcm[2*end:] and points[last+1:] == states[last+1:]
    waves = [samples(data) for data in (raw, pcm)]
    assert all(max(map(abs, x)) < 32767 for x in waves)
    (h0, m0), (h1, m1) = [levels(x[a:b]) for x in waves]
    assert h1 > h0 and 0 < m1-h1 < m0-h0
    following = db(waves[1][b:c])-db(waves[0][b:c])
    assert abs(following) < .06
    pitch = [pcm_cents(x, a+2400, midi) for x in waves]
    assert all(abs(p) < .2 and confidence > .99 for p, confidence in pitch)
    assert pulse_positions(suffix(job, states[k], k), pcm[2*a:], name) == pulse_positions(
        suffix(old, points[k], k), raw[2*a:], name)
    print(name, midi, "gap", m0-h0, m1-h1, "next", following, flush=True)
    return dict(name=name, midi=midi, head=[h0, h1], body=[m0, m1], nextDb=following,
                pitch=pitch, probe={} if voice else sweep(job, states, name))


def verify(root):
    for v in (0, 1):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    for tag in ("", "-swap"):
        folders = [root/(label+tag) for label in ("old", "new")]
        matched(root/f"bird{tag}-ab.wav", [read_stem(p/"mix.wav") for p in folders])
        clips = []
        for folder in folders:
            job, pcm, states = previous(folder, 0)
            edge = states[15]["frame"]-job["pcm"]["startFrame"]
            clip = list(samples(pcm)[edge-14400:edge+14400])
            for i in range(240):
                clip[i] = round(clip[i]*i/240)
                clip[-1-i] = round(clip[-1-i]*i/240)
            clips.append(clip)
        matched(root/f"ire{tag}-ab.wav", clips)
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(measure, [(root, swap, v) for swap in (False, True) for v in (0, 1)]))
    (root/"front-i.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, BASE, BASE+["--front-i"], bird)
    verify(root)
