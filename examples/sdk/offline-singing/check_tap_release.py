"""Condition a tap release on the following sung vowel in a staggered JA/ES duet."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import struct
import sys

from blind_phrase import take
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_staggered_preview import encode, sing, song
from check_stop_ending import suffix
from continuous import PROFILES, _ease_tap_release, render
from reuse import previous

TRIAL = "--tap-release"


def score(vowel):
    data = json.loads(song(True))
    lyrics = data["lyrics"]
    text = lyrics["phrases"][0]["text"].replace("Pira", "Pir"+vowel)
    lyrics["phrases"][0]["text"] = data["song"]["title"] = text
    unit = lyrics["units"][15]
    unit.update(text="r"+vowel, pronunciation="r"+vowel)
    unit["phonetics"][0]["symbols"] = ["ɾ", vowel]
    for track in data["tracks"]:
        phone = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][26]
        assert phone["unitId"] == unit["id"]
        phone["symbol"] = vowel
    return encode(data)


def prepare(root):
    for vowel in "ao":
        (root / f"pir{vowel}.ostf").write_bytes(score(vowel))
    for label, vowel, prior in (("base", "a", None), ("revised", "a", root / "base"),
                                ("partial", "o", root / "revised"), ("fresh", "o", None)):
        reports = sing(score(vowel), root / label, "extended", label != "base", prior, trial=TRIAL)
        print(label, [(r["mode"], r.get("resumedAt")) for r in reports], flush=True)


def opening(x, edge):
    body = db(x, edge+960, 1440)
    onset = db(x, edge, 576)
    level = db(x, edge-288, 288)
    return dict(level=level, body=body, onset=onset, excess=level-max(onset, body))


def sweep(job, states, name):
    req = deepcopy(suffix(job, states[25], 25))
    tap, vowel = req["phonemes"][:2]
    edge = vowel["startFrame"]-tap["startFrame"]
    rows = {}
    for symbol in ("a", "i", "u", "e", "o", "curve", "namespace", "brief"):
        part = deepcopy(req)
        right = part["phonemes"][1]
        if symbol == "curve":
            part["pitchCurves"].append(dict(part["pitchCurves"][0], targetNoteId=right["resolvedNoteId"],
                                            points=[dict(frame=right["startFrame"], value=10)]))
        elif symbol == "namespace":
            right["namespace"] = "private"
        elif symbol == "brief":
            right["endFrame"] = right["startFrame"]+2400
        else:
            right["symbol"] = symbol
        pair = [render(part, dict(job["capabilities"], tapRelease=enabled), PROFILES[name])
                for enabled in (False, True)]
        assert pair[0]["checkpoints"] == pair[1]["checkpoints"]
        x, y = [samples(base64.b64decode(r["audio"])) for r in pair]
        assert x[:edge-480] == y[:edge-480] and x[edge:] == y[edge:]
        if symbol in ("curve", "namespace", "brief"):
            assert x == y
            continue
        a, b = opening(x, edge), opening(y, edge)
        if a["excess"] <= .55:
            assert x == y
        else:
            assert 0 <= b["excess"] <= a["excess"]+.001
        rows[symbol] = [a["excess"], b["excess"]]
    return rows


def controls():
    # One frame across either duration threshold must not switch on a full cut.
    raw = struct.pack("<3840h", *([8000]*480+[4000]*3360))
    for tap, vowel in ((34, 70), (44, 50), (44, 70)):
        pair = []
        for delta in (-1, 0, 1):
            x = bytearray(raw)
            _ease_tap_release(x, 480, vowel*48+delta, tap*48+delta)
            pair.append(x)
            assert x[960:] == raw[960:]
        assert max(abs(x-y) for x, y in zip(samples(pair[0]), samples(pair[2]))) <= 1
        assert (pair[1] == raw) == (tap == 34 or vowel == 50)


def verify(root):
    controls()
    for part in ("lead", "lower", "duet"):
        compare(root / f"{part}.wav", [take(root / label, part) for label in ("base", "revised")])
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    results = {}
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, prior = previous(root / "base", i)
        job, pcm, states = previous(root / "revised", i)
        assert old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
        assert job["capabilities"]["timing"]["lookaheadFrames"] == old["capabilities"]["timing"]["lookaheadFrames"]+2880
        assert prior == states
        edited = previous(root / "partial", i)
        assert edited == previous(root / "fresh", i)
        report = json.loads((root / f"partial/{i}.report.json").read_bytes())
        assert report["mode"] == "partial" and report["resumedAt"] == 124800
        x, y = samples(raw), samples(pcm)
        origin = job["pcm"]["startFrame"]
        edges = [job["phonemes"][k]["endFrame"]-origin for k in (9, 25)]
        assert x != y and all(a == b or any(e-480 <= k < e for e in edges)
                              for k, (a, b) in enumerate(zip(x, y)))
        rows = [[opening(z, e) for z in (x, y)] for e in edges]
        assert rows[1][1]["excess"] < rows[1][0]["excess"]-.5
        for k in (25, 26):
            part = suffix(job, states[k], k)
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-origin):]
            assert reply["checkpoints"] == states[k:]
        print(name, rows, flush=True)
        results[name] = dict(taps=rows, probes=sweep(job, states, name))
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    prepare(root)
    verify(root)
