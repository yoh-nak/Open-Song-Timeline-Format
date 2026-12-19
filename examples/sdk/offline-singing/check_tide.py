"""Long JA/ES duet across a tempo change, a breath and a final tap."""
import base64
import json
import math
from pathlib import Path
import sys
import wave

from check_long_breath import db
from check_mixed_entries import frequency
from check_stop_ending import suffix
from continuous import PROFILES, render
from check_palatal_flow import compare, samples
from check_ruri import TRIAL, choices, command, encode, sea
from negotiate import run
from reuse import previous


def tide(final=64, gap_ticks=264):
    data = json.loads(sea(final))
    for track in data["tracks"]:
        clip = track["clips"][0]
        notes = clip["notes"]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        extension = 1440+264-gap_ticks
        notes[-2]["duration"] += extension
        events[-4]["duration"] += extension
        notes[-1].update(start=3240, duration=1440)
        events[-3]["start"] = 3144
        events[-2].update(start=3240, duration=1392)
        events[-1]["start"] = 4632
    return encode(data)


def save(root, label, flags, prior=None, final=64, gap_ticks=264):
    def route(profile, voice):
        return command(profile, TRIAL + ["--tap-bridge", "--evolving-vibrato",
                       "--rest-dynamics", "--long-breath", "--breath-release",
                       "--carry-vowel", voice+".1.p1", voice+".2.p0"] + flags)
    reports = run(tide(final, gap_ticks), root / label, route("compact-wide", "lower"),
                  routes={"voice.lead": route("compact", "lead")}, strict=True, mix=True,
                  voice_choices={"voice.lead": choices()}, reuse=root / prior if prior else None)
    print(label, [r["mode"] for r in reports], flush=True)

    return [r["mode"] for r in reports]


def mix(folder):
    with wave.open(str(folder / "mix.wav"), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, 226680)
        return samples(stream.readframes(226680))


def verify(root):
    rows = []
    for i, name in enumerate(("compact", "compact-wide")):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
        old, raw, _ = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        assert old["pcm"] == job["pcm"] and job["pcm"]["startFrame"] == 19800
        assert old["phonemes"] == job["phonemes"]
        tail = job["capabilities"]["timing"]["tailFrames"]
        assert tail == 480 and raw[-2*tail:] == pcm[-2*tail:]
        x, y = samples(raw)[:-tail], samples(pcm)[:-tail]
        assert len(x) == len(y) == 226200
        assert not any(y[156000-19800:169200-19800])
        assert x[:-230*48] == y[:-230*48] and x[-288:] == y[-288:] and any(y[-288:])
        def level(z, ms):
            return db(z, len(z)-ms*48, 960)
        levels = [[level(z, ms) for ms in (180, 120, 80, 60)] for z in (x, y)]
        assert 2.4 < levels[0][2]-levels[1][2] < 2.6
        assert 2.4 < levels[0][3]-levels[1][3] < 2.6
        target = 440*2**((job["notes"][-1]["midi"]-69)/12)
        cents = 1200*math.log2(frequency(y, len(y)-7200, target)/frequency(x, len(x)-7200, target))
        assert abs(cents) < 1
        caps = job["capabilities"]
        for index in (len(states)-2, len(states)-1):
            part = suffix(job, states[index], index)
            response = render(part, caps, PROFILES[name])
            offset = states[index]["frame"]-19800
            assert base64.b64decode(response["audio"]) == pcm[2*offset:]
            assert response["checkpoints"] == states[index:]
        assert job["phonemes"][-4]["unit_id"] != job["phonemes"][-1]["unit_id"]
        for j in (old, job):
            j["phonemes"][-1]["unit_id"] = j["phonemes"][-4]["unit_id"]
        assert render(old, old["capabilities"], PROFILES[name])["audio"] == render(job, caps, PROFILES[name])["audio"]
        rows.append(dict(profile=name, levels=levels, centsChange=cents))
        print(rows[-1], flush=True)
    assert mix(root / "edit") == mix(root / "fresh")
    compare(root / "tide.wav", [mix(root / label) for label in ("before", "after")])
    (root / "results.json").write_bytes(encode(rows))


def check(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "tide.ostf").write_bytes(tide())
    (root / "lead.json").write_bytes(choices())
    flags = ["--tap-ending"]
    save(root, "before", [])
    modes = save(root, "after", flags, "before")
    assert modes == ["full", "full"]
    modes = save(root, "edit", flags, "after", 65)
    assert modes == ["partial", "reused"]
    save(root, "fresh", flags, final=65)
    verify(root)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
