"""Repeated short taps crossing a tempo change, with octave harmony."""
import base64
import json
import math
import struct
import wave
from pathlib import Path
import sys

from check_long_breath import db
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_short_tap import SMOOTH, encode, stream
from check_stop_ending import suffix
from check_tap_curve import bent
from continuous import PROFILES, _tap_approach, render
from negotiate import run
from reuse import previous

BASE = SMOOTH + ["--tap-release"]


def song(fourth=64):
    data = json.loads(stream("ららららら", "ラララララ", ("ɾa",)*5, (56, 24, 20, 24, 16, 0)))
    lead, lower = (track["clips"][0] for track in data["tracks"])
    lead["notes"][3]["pitch"] = fourth
    lead["notes"][2]["pitch"] = 67
    lower["notes"][2]["pitch"] = 55
    vowels = lower["vocalPerformances"][0]["phonemeEvents"]
    events = []
    for i, vowel in enumerate(vowels):
        tap, body = lead["vocalPerformances"][0]["phonemeEvents"][2*i:2*i+2]
        events.append(dict(vowel, id=f"lower.attack.{i}", symbol="ɾ",
                           start=tap["start"], duration=tap["duration"]))
        events.append(dict(vowel, duration=body["duration"]))
    lower["vocalPerformances"][0]["phonemeEvents"] = events
    return encode(data)


def save(root, label, flags, data, prior=None):
    low = ["compact-wide" if arg == "extended" else arg for arg in flags]
    return run(data, root / label, low, routes={"voice.lead": flags}, strict=True, mix=True,
               reuse=root / prior if prior else None)


TRIAL = BASE + ["--tap-approach"]


def prepare(root):
    (root / "repeat.ostf").write_bytes(song())
    (root / "edit.ostf").write_bytes(song(66))
    for label, flags, data, prior in (("base", BASE, song(), None),
                                       ("new", TRIAL, song(), "base"),
                                       ("partial", TRIAL, song(66), "new"),
                                       ("fresh", TRIAL, song(66), None)):
        reports = save(root, label, flags, data, prior)
        print(label, [(r["mode"], r.get("resumedAt")) for r in reports], flush=True)


def curve_control(root):
    data = bent(song(), step_lead=24)
    for label, flags in (("curve-base", BASE), ("curve-new", TRIAL)):
        save(root, label, flags+["--tap-curve"], data)
    old = previous(root / "curve-base", 0)
    job, pcm, states = previous(root / "curve-new", 0)
    assert job["pitchCurves"] and pcm == old[1]
    req = suffix(job, states[4], 4)
    reply = render(req, job["capabilities"], PROFILES["extended"])
    assert base64.b64decode(reply["audio"]) == pcm[2*(states[4]["frame"]-job["pcm"]["startFrame"]):]
    assert reply["checkpoints"] == states[4:]


def controls():
    pcm = struct.pack("<2112h", *([1000]*1728+[4000]*384))
    def cut(width, length=2112):
        return _tap_approach(pcm, 2112, length, width)
    assert cut(288) == cut(2112) == cut(600, 1536) == 0
    assert cut(576) == cut(1344) == 250
    series = [cut(k) for k in range(287, 2114)]
    assert max(abs(a-b) for a, b in zip(series, series[1:])) <= 2
    assert not _tap_approach(bytes(len(pcm)), 2112, 2112, 600)


def verify(root):
    controls()
    rows = {}
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, _ = previous(root / "base", i)
        job, pcm, states = previous(root / "new", i)
        assert previous(root / "partial", i) == previous(root / "fresh", i)
        report = json.loads((root / f"partial/{i}.report.json").read_bytes())
        assert report["mode"] == ("reused" if i else "partial")
        if not i:
            assert report["resumedAt"] == 24000 and report["verifiedOverlapFrames"] == 6672
        for key in ("pcm", "notes", "phonemes", "tempos", "pitchCurves", "sourceSha256"):
            assert old[key] == job[key]
        caps = job["capabilities"]
        assert caps["range"]["stateFormat"].endswith("+tap-approach/1")
        assert caps["timing"]["lookaheadFrames"] == old["capabilities"]["timing"]["lookaheadFrames"]+768
        origin = job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        compare(root / f"{name}.wav", (x, y))
        rows[name] = []
        allowed = set()
        for k in (2, 4, 6, 8):
            tap = job["phonemes"][k]
            a, b = tap["startFrame"]-origin, tap["endFrame"]-origin
            assert tap["symbol"] == "ɾ" and b-a == (600, 1000, 1200, 800)[k//2-1]
            before, after = [db(z, a-384, 384)-db(z, a-1536, 768) for z in (x, y)]
            if before <= 1:
                assert x[a-768:b] == y[a-768:b]
            else:
                assert 0 < after < before
            assert abs(y[a]-y[a-1]) <= abs(x[a]-x[a-1])+1
            allowed.update(range(a-768, a+192))
            midi = job["notes"][k//2]["midi"]
            target = 440*2**((midi-69)/12)
            cents = 1200*math.log2(frequency(y, b+960, target)/target)
            assert abs(cents) < 5
            rows[name].append(dict(frame=a+origin, before=before, after=after, cents=cents))
            if before > 1:
                req = suffix(job, states[k], k)
                reply = render(req, caps, PROFILES[name])
                assert base64.b64decode(reply["audio"]) == pcm[2*a:]
                assert reply["checkpoints"] == states[k:]
        assert x != y and all(a == b or k in allowed for k, (a, b) in enumerate(zip(x, y)))
        print(name, rows[name], flush=True)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    pair = []
    for label in ("base", "new"):
        with wave.open(str(root / label / "mix.wav"), "rb") as stream:
            pair.append(samples(stream.readframes(stream.getnframes())))
    compare(root / "duet.wav", pair)
    (root / "results.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    prepare(root)
    curve_control(root)
    verify(root)
