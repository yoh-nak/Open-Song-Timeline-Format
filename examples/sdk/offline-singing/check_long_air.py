"""Compare long incoming aspiration on /ha/ and /ho/ across a bilingual duet."""
import base64
import json
from pathlib import Path
from statistics import mean
import sys
from unittest.mock import patch

import first_hearing
from check_held_release import PROFILES, compare, db, previous, read_stem, render, samples, suffix
from first_hearing import command, encode, run, score


def prepare(output):
    output.mkdir(parents=True, exist_ok=False)
    for i in (2, 4):
        data = score(i)
        (output/f"{i}.ostf").write_bytes(data)
        for name in ("compact", "extended"):
            cmd = command(name)+["--phrase-contour"]
            off, on = [output/f"{i}-{name}-{flag}" for flag in ("off", "on")]
            run(data, off, cmd, strict=True, mix=True)
            reports = run(data, on, cmd+["--long-air-blend"], strict=True, mix=True, reuse=off)
            assert [r["mode"] for r in reports] == ["full", "full"]
            print(i, name, flush=True)


def edit_check(output):
    phrases = first_hearing.PHRASES.copy()
    phrases[4] = ("ことのは", "ko to no ha", "mi ma pa", "mi ma pa")
    with patch.object(first_hearing, "PHRASES", phrases):
        original = score(4)
    cmd = command("extended")+["--phrase-contour", "--long-air-blend"]
    initial = output/"initial"
    run(original, initial, cmd, strict=True, mix=True)
    data = json.loads(original)
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    partial, fresh = output/"partial", output/"fresh"
    reports = run(encode(data), partial, cmd, strict=True, mix=True, reuse=initial)
    print([r["mode"] for r in reports], flush=True)
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    run(encode(data), fresh, cmd, strict=True, mix=True)
    for voice in (0, 1):
        assert previous(partial, voice) == previous(fresh, voice)
    assert (partial/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()


def levels(x, j):
    ref = db(x[j+2400:j+4320])
    bins = [db(x[j+t:j+t+480])-ref for t in range(-480, 1440, 480)]
    return dict(bins=bins, largest=max(abs(b-a) for a, b in zip(bins, bins[1:])), ref=ref)


def guard(output):
    job, _, states = previous(output/"fresh", 0)
    part = suffix(job, states[13], 13)
    note = job["notes"][-1]
    assert job["phonemes"][12]["symbol"] == "h"
    curve = dict(targetNoteId=note["id"], interpolation="linear",
                 points=[dict(frame=note["startFrame"], value=-30),
                         dict(frame=note["endFrame"], value=15)])
    caps = job["capabilities"]
    for request in (dict(part, pitchCurves=[curve]),
                    dict(part, phonemes=[dict(part["phonemes"][0], namespace="private")])):
        a, b = [render(request, config, PROFILES["extended"])
                for config in (dict(caps, longAirBlend=False), caps)]
        assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]


def verify(output):
    guard(output)
    rows = []
    for i, k in ((2, 1), (4, 7)):
        assert (output/f"{i}.ostf").read_bytes() == score(i)
        for name in ("compact", "extended"):
            off, on = [output/f"{i}-{name}-{flag}" for flag in ("off", "on")]
            for voice in (0, 1):
                old, raw, earlier = previous(off, voice)
                job, pcm, states = previous(on, voice)
                assert old["pcm"] == job["pcm"] and old["phonemes"] == job["phonemes"]
                assert [t["bpm"] for t in job["tempos"]] == [120, 100]
                assert job["phonemes"][k-1]["symbol"] == "h"
                j = job["phonemes"][k]["startFrame"]-job["pcm"]["startFrame"]
                assert len(raw) == len(pcm) and raw[:2*j] == pcm[:2*j] and raw != pcm
                assert earlier[:k+1] == states[:k+1]
                part = suffix(job, states[k], k)
                caps = job["capabilities"]
                reply = render(part, caps, PROFILES[name])
                assert base64.b64decode(reply["audio"]) == pcm[2*j:]
                assert reply["checkpoints"] == states[k:]
                x, y = samples(raw), samples(pcm)
                assert max(map(abs, y)) < 32767
                a, b = levels(x, j), levels(y, j)
                assert abs(a["ref"]-b["ref"]) < .5
                assert b["bins"][0] < b["bins"][1] < 0
                rows.append(dict(score=i, profile=name, voice=voice, off=a, on=b))
                compare(output/f"{i}-{name}-{voice}.wav", (x, y))
            compare(output/f"{i}-{name}-duet.wav", [read_stem(p/"mix.wav") for p in (off, on)])
    assert mean(r["on"]["largest"] for r in rows) < mean(r["off"]["largest"] for r in rows)
    print("mean largest", [mean(r[k]["largest"] for r in rows) for k in ("off", "on")])
    print("smaller", sum(r["on"]["largest"] < r["off"]["largest"] for r in rows))
    (output/"levels.json").write_bytes(encode(rows))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    prepare(folder)
    edit_check(folder)
    verify(folder)
