"""Pitch edits on either side of a tempo change inside two different /n/ leads."""
import hashlib
import json
import math
import secrets
import wave
from pathlib import Path
import sys

from check_back_crossing import NAME, blind, check_pack, check_page, page, samples
from check_low_no import trace
from check_nasal_interval import encode, engine, excerpt, interval, previous, run, same


def score(lead, lower):
    data = json.loads(interval(8200 if lead else 8150, 7600))
    tempo = data["timeline"]["tempoChanges"][3]
    assert tempo == {"at": 5448, "bpm": 200}
    tempo["at"] = 5424
    curves = data["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curves.insert(1, dict(id="lower.bend.11", targetNoteId="lower.11",
                          unit="cents", interpolation="linear", points=[
                              dict(at=4488, value=-65 if lower else 0),
                              dict(at=4512, value=25 if lower else 0),
                              dict(at=4876, value=0), dict(at=5264, value=0)]))
    return encode(data)


def render_edits(root):
    root.mkdir(parents=True)
    for name, lead, lower, prior in (
            ("base", False, False, None),
            ("both", True, True, "base"),
            ("lead", True, False, "base"),
            ("lower", False, True, "base"),
            ("lead-first", True, True, "lead"),
            ("lower-first", True, True, "lower"),
            ("fresh", True, True, None)):
        data = score(lead, lower)
        (root/f"{name}.ostf").write_bytes(data)
        reports = run(data, root/name, engine(True), strict=True, mix=True,
                      reuse=root/prior if prior else None)
        print(name, [r["mode"] for r in reports], flush=True)


def read(folder, part):
    # Compare the two edits alone and in context. Preserve both consonant leads.
    label, mode = folder.name.split("-")
    source = ("lead" if label == "added" else "base") if mode == "base" else label
    if source == "added":
        source = "both"
    name = {"lead": "0", "lower": "1", "duet": "mix"}[part]
    with wave.open(str(folder.parent.parent/source/f"{name}.wav"), "rb") as stream:
        assert (stream.getframerate(), stream.getnchannels(), stream.getsampwidth()) == (48000, 1, 2)
        stream.setpos(141120-25920)
        return samples(stream.readframes(177480-141120))


def check_phase(folder, i, edited):
    job, pcm, states = previous(folder, i)
    n, vowel = job["phonemes"][22:24]
    assert (n["symbol"], vowel["symbol"]) == ("n", "ɯ")
    # 960 PPQ: 30 frames/tick before the change, 15 thereafter.
    start = 159480-(5424-n["start_tick"])*30
    assert n["startFrame"] == start == (158520, 157320)[i]
    assert n["endFrame"] == vowel["startFrame"] == 159480+24*15
    assert job["notes"][11]["startFrame"] == 159840
    if not i:
        knot = job["pitchCurves"][0]["points"][2]
        assert knot["derived"] and (knot["at"], knot["frame"]) == (4464, 159480)
        assert abs(knot["value"]-(0 if edited else -50*24/56)) < 1e-9
    phase = trace(job, states, 22, NAME, pcm)

    def cents(frame):
        k = frame-start
        hz = (phase[k]-phase[k-1]) % 1 * 48000
        return 6900+1200*math.log2(hz/440)

    departure = 6000 if i else (8200 if edited else 8150)
    arrival = (6335 if edited else 6400) if i else 7600
    for frame in range(start+1, 159841):
        t = (frame-start)/(159840-start)
        target = departure+(arrival-departure)*t*t*(3-2*t)
        assert abs(cents(frame)-target) < .001
    if i:
        for k in range(361):
            assert abs(cents(159840+k)-(arrival+(.25*k if edited else 0))) < .001
    return dict(start=start, atChange=cents(159480), arrival=cents(159840), later=cents(160200))


def verify(root):
    modes = {"base": ("full", "full"), "both": ("partial", "partial"),
             "lead": ("partial", "reused"), "lower": ("reused", "partial"),
             "fresh": ("full", "full")}
    modes.update({"lead-first": modes["lower"], "lower-first": modes["lead"]})
    for name, expected in modes.items():
        actual = tuple(json.loads((root/name/f"{i}.report.json").read_bytes())["mode"] for i in (0, 1))
        assert actual == expected
        digest = hashlib.sha256((root/f"{name}.ostf").read_bytes()).hexdigest()
        for i in (0, 1):
            assert previous(root/name, i)[0]["sourceSha256"] == digest
    for name in ("both", "lead-first", "lower-first"):
        same(root/name, root/"fresh")
        assert (root/f"{name}.ostf").read_bytes() == score(True, True)
    result = []
    for i in (0, 1):
        for single, target in (("lead", "base" if i else "both"), ("lower", "both" if i else "base")):
            a, x, s = previous(root/single, i)
            b, y, r = previous(root/target, i)
            assert x == y and s == r
            assert a.keys() == b.keys()
            assert {k for k in a if a[k] != b[k]} == {"sourceSha256", "requestId"}
        before, after = [check_phase(root/name, i, name == "both") for name in ("base", "both")]
        result.append(dict(before=before, after=after))
        print(i, before, after, flush=True)
        # Join independently resumed clips at the tempo boundary and vowel.
        edges = (158700, 159480, 159840, 160201)
        parts = [excerpt(root/"both", i, a, b, engine(True))[0] for a,b in zip(edges, edges[1:])]
        whole = previous(root/"fresh", i)[1]
        assert b"".join(parts) == whole[2*(edges[0]-25920):2*(edges[-1]-25920)]
    mix = json.loads((root/"both"/"mix.json").read_bytes())
    assert mix["pcm"] == dict(startFrame=25920, frameCount=278280, rateHz=48000,
                              channels=1, format="s16le")
    assert mix["bodyFrameCount"] == 277800 and mix["divisor"] == 2
    with wave.open(str(root/"both"/"mix.wav"), "rb") as stream:
        assert stream.getnframes() == 278280
        mixed = samples(stream.readframes(278280))
    voices = [samples(previous(root/"both", i)[1]) for i in (0, 1)]
    assert all((a+b)//2 == m for a,b,m in zip(*voices, mixed, strict=True))
    (root/"clock.json").write_bytes(encode(dict(modes=modes, pitch=result, pcm=mix["pcm"])))
    cases = [("lead", "lead"), ("lower", "lower"), ("both", "duet"), ("added", "duet")]
    pack = root/"comparison"
    pack.mkdir()
    blind(pack, secrets.randbits(63), cases=cases, reader=read)
    page(pack, cases, frames=36360)
    check_pack(pack, cases, reader=read, frames=36360)
    check_page(pack, cases, frames=36360)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_edits(root)
    verify(root)
