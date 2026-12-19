"""Measure the response of a voiced m during a fast descending glide."""
import base64
import cmath
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_ni_range import (OPTIONS, PROFILES, db, encode, generate, matched, prepare,
                            previous, read_stem, render, samples, suffix)


def take(args):
    prepare(args, (*OPTIONS, "--ni-bridge", "--ni-balance", "--ni-range"), ("--wide-m",))


def trace(entry, name, index=26):
    job, pcm, states = entry
    part = suffix(job, states[index], index)
    phases = []
    pulse = continuous.glottal_pulse

    def observe(t, *args):
        phases.append(t)
        return pulse(t, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        result = render(part, job["capabilities"], PROFILES[name])
    offset = states[index]["frame"]-job["pcm"]["startFrame"]
    raw = pcm[2*offset:]
    assert base64.b64decode(result["audio"]) == raw and result["checkpoints"] == states[index:]
    return samples(raw), phases[:11000]


def measure(x, phases, start=7000, stop=10000):
    # Project onto the moving fundamental instead of assuming constant pitch
    # within a 19-semitone descent. A changing phase lag is not a note error.
    def fundamental(center):
        return sum(x[i]*math.cos(math.pi*(i-center)/384)**2*cmath.exp(-math.tau*1j*phases[i])
                   for i in range(center-192, center+192))

    offsets, levels = [], []
    for i in range(start, stop+1, 48):
        cycles = sum((phases[k]-phases[k-1]) % 1 for k in range(i-47, i+49))
        drift = cmath.phase(fundamental(i+48)/fundamental(i-48))/math.tau
        offsets.append(1200*math.log2(1+drift/cycles))
        levels.append(db(x[i-192:i+192]))
    return dict(rmsCents=math.sqrt(sum(v*v for v in offsets)/len(offsets)),
                peakCents=max(map(abs, offsets)), rmsDbfs=db(x[start:stop]),
                stepDb=max(abs(b-a) for a, b in zip(levels, levels[2:])))


def controls(job, states, name, before):
    part = deepcopy(suffix(job, states[26], 26))
    part["phonemes"] = part["phonemes"][:3]
    left, nasal, right = part["phonemes"]
    part["pcm"]["frameCount"] = right["endFrame"]-left["startFrame"]
    notes = {n["id"]: n for n in part["notes"]}
    source = notes[left["resolvedNoteId"]]
    target = notes[nasal["resolvedNoteId"]]
    for interval in (12, 15, 19, 25, -2):
        target["midi"] = source["midi"]-interval
        a, b = [render(part, caps, PROFILES[name]) for caps in (before, job["capabilities"])]
        assert (a["audio"] == b["audio"]) == (interval in (12, 25, -2))
    target["midi"] = source["midi"]-19
    for symbol in ("i", "u"):
        right["symbol"] = symbol
        a, b = [render(part, caps, PROFILES[name]) for caps in (before, job["capabilities"])]
        assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]
    right["symbol"] = "a"
    source["midi"], target["midi"] = 72, 53
    a, b = [render(part, caps, PROFILES[name]) for caps in (before, job["capabilities"])]
    assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]
    source["midi"], target["midi"] = 86, 67
    part["pitchCurves"].append(dict(targetNoteId=target["id"], interpolation="linear",
        points=[dict(frame=target["startFrame"], value=10), dict(frame=target["endFrame"], value=25)]))
    a, b = [render(part, caps, PROFILES[name]) for caps in (before, job["capabilities"])]
    assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]


def compare(args):
    root, swap = args
    tag = "-swap" if swap else ""
    dirs = [root/(label+tag) for label in ("old", "new")]
    mixes = [read_stem(d/"mix.wav") for d in dirs]
    matched(root/f"duet{tag}-ab.wav", mixes)
    rows = []
    for v in range(2):
        name = "compact" if swap != bool(v) else "extended"
        entries = [previous(d, v) for d in dirs]
        (old, raw, points), (job, pcm, states) = entries
        caps = job["capabilities"]
        assert caps["wideM"] and caps["engineId"] != old["capabilities"]["engineId"]
        assert not job["unsupported"] and points[:28] == states[:28]
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        assert [p["frame"] for p in points] == [s["frame"] for s in states]
        origin = job["pcm"]["startFrame"]
        assert origin == 24923 and len(raw) == len(pcm) == 2*(355929 if v else 360292)
        assert [p["symbol"] for p in job["phonemes"][26:29]] == ["i", "m", "a"]
        assert [s["frame"] for s in states[26:29]] == [281099, 288099, 291099]
        offset = 2*(states[27]["frame"]-origin)
        assert raw[:offset] == pcm[:offset] and max(map(abs, samples(pcm))) < 32767
        result = render(suffix(job, states[27], 27), caps, PROFILES[name])
        assert base64.b64decode(result["audio"]) == pcm[offset:] and result["checkpoints"] == states[27:]
        (x, phases), (y, revised) = [trace(e, name) for e in entries]
        assert phases == revised
        a, b = [measure(z, phases) for z in (x, y)]
        assert b["rmsCents"] < .8*a["rmsCents"] and b["peakCents"] < a["peakCents"]
        assert b["stepDb"] < a["stepDb"] and abs(b["rmsDbfs"]-a["rmsDbfs"]) < 1.2
        matched(root/f"voice{v}{tag}-ab.wav", [list(samples(p)) for p in (raw, pcm)])
        print(name, v, a, b, flush=True)
        if not v:
            clips = []
            for mix in mixes:
                clip = list(mix[states[25]["frame"]-origin:states[31]["frame"]-origin])
                for i in range(480):
                    clip[-1-i] = round(clip[-1-i]*math.sin(math.pi*i/958)**2)
                clips.append(clip)
            matched(root/f"ni-mano{tag}-ab.wav", clips)
            controls(job, states, name, old["capabilities"])
        rows.append(dict(singer=name, voice=v, old=a, new=b))
    return rows


def verify(root):
    for v in range(2):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(compare, [(root, False), (root, True)]))
    (root/"descent.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, take, top=86)
    verify(root)
