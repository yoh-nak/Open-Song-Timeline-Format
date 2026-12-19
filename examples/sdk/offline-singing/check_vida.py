"""Sing ひびく vida across a short vowel at a language boundary."""
import base64
from copy import deepcopy
import json
import struct
from pathlib import Path
import sys

from check_long_breath import db
from check_manabi import BASE, distance, reference
from check_nasal_support import source_phases
from check_short_tap import stream
from check_waves import aligned_duet, mix
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, _support_brief_i, render
from negotiate import run
from reuse import previous
from wind_song import encode, lead_choices


def vida(final=62):
    score = json.loads(stream("ひびくビダ", "ヒビクビダ", ("çi", "bi", "kɯ", "bi", "da"),
                              (56, 48, 86, 90, 84, 0)))
    lyrics = score["lyrics"]
    score["song"]["title"] = lyrics["phrases"][0]["text"] = "ひびく vida"
    lyrics["units"][2]["phonetics"].append(dict(language="ja", alphabet="ipa", symbols=["k", "u"]))
    for unit, text, sound in zip(lyrics["units"][3:], ("vi", "da"), ("bi", "da"), strict=True):
        unit.update(text=text, pronunciation=sound)
        unit["phonetics"][0]["language"] = "es"
    return aligned_duet(score, final)


FLAGS = BASE+["--palatal-h", "--stop-vowel-core"]


def save(root, label, name, flags=FLAGS, prior=None, data=None):
    def route(profile):
        return [profile if arg == "extended" else arg for arg in flags]
    source = data or vida()
    choices = lead_choices(source)
    policy = {"voice.lead": choices} if json.loads(choices)["choices"] else None
    reports = run(source, root / label, route("compact-wide"), strict=True, mix=True,
                  routes={"voice.lead": route(name)}, voice_choices=policy,
                  reuse=root / prior if prior else None)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    return modes


TRIAL = FLAGS+["--brief-b-support"]


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    data = vida()
    (root / "vida.ostf").write_bytes(data)
    (root / "lead.json").write_bytes(lead_choices(data))
    (root / "edit.ostf").write_bytes(vida(64))
    for mode, flags in (("base", FLAGS), ("trial", TRIAL)):
        for name in ("extended", "compact"):
            prior = "extended-"+mode if name == "compact" else None
            modes = save(root, name+"-"+mode, name, flags, prior)
            assert modes == ["full", "reused" if prior else "full"]
    for label, prior in (("edit", "compact-trial"), ("fresh", None)):
        modes = save(root, label, "compact", TRIAL, prior, vida(64))
        assert modes == (["partial", "reused"] if prior else ["full"]*2)


def controls():
    for ms, level, changed in ((16, 1000, False), (35, 0, False), (35, 8500, False),
                               (35, 1000, True), (80, 1000, False)):
        x = bytearray(struct.pack("<h", level)*(48*ms))
        raw = bytes(x)
        _support_brief_i(x, 0, ms*48, 1.)
        assert (x != raw) == changed and x[:2] == raw[:2] and x[-2:] == raw[-2:]
    x = bytearray(struct.pack("<h", 1000)*1700)
    struct.pack_into("<h", x, 2800, -32768)
    raw = bytes(x)
    _support_brief_i(x, 0, 1700, 1.)
    assert x == raw


def sweep(job, states, old, name):
    levels = {}
    for midi in (55, 64, 67, 69, 71, 72, 76, None):
        part = deepcopy(suffix(job, states[2], 2))
        part["phonemes"] = part["phonemes"][:3]
        part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-part["pcm"]["startFrame"]
        if midi is None:
            part["pitchCurves"] = [dict(id="bend", targetNoteId=job["notes"][1]["id"],
                                        interpolation="step", points=[dict(frame=36000, value=8)])]
        else:
            part["notes"][1]["midi"] = midi
        x, y = [samples(base64.b64decode(render(part, caps, PROFILES[name])["audio"]))
                for caps in (old, job["capabilities"])]
        assert x[:1201] == y[:1201] and x[2899:] == y[2899:]
        if midi is None:
            assert x == y
            continue
        levels[midi] = [db(z, 1200, 1700) for z in (x, y)]
        gain = levels[midi][1]-levels[midi][0]
        assert 0 <= gain <= 5.01 and max(map(abs, y)) < 32767
        if midi >= 69:
            assert gain > 2
    return levels


def verify(root):
    controls()
    assert vida() == (root / "vida.ostf").read_bytes()
    for i in (0, 1):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert mix(root / "edit") == mix(root / "fresh")
    for mode in ("base", "trial"):
        assert previous(root / ("extended-"+mode), 1) == previous(root / ("compact-"+mode), 1)
    results = {}
    for name, i in (("extended", 0), ("compact", 0), ("compact-wide", 1)):
        voice = "extended" if i else name
        old, raw, _ = previous(root / (voice+"-base"), i)
        folder = root / (voice+"-trial")
        job, pcm, states = previous(folder, i)
        for key in ("sourceSha256", "pcm", "notes", "phonemes", "tempos", "pitchCurves", "units"):
            assert job[key] == old[key]
        caps = job["capabilities"]
        assert caps["timing"]["lookaheadFrames"]-old["capabilities"]["timing"]["lookaheadFrames"] == 960
        assert caps["range"] == old["capabilities"]["range"]
        assert [s["frame"] for s in states] == [
            22600, 24000, 34800, 36000, 37700, 42000, 43500, 48000, 49800, 54000]
        assert job["phonemes"][5]["symbol"] == ("u" if name == "compact" else "ɯ")
        if not i:
            report = json.loads((folder / "0.report.json").read_bytes())
            assert report["ipaCandidates"][0]["candidateRank"] == (2 if name == "compact" else 1)
            assert report["ipaDecisions"][6]["language"] == "es"
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        x, y = samples(raw), samples(pcm)
        assert x[:13401] == y[:13401] and x[15099:] == y[15099:]
        levels = [db(z, 13400, 1700) for z in (x, y)]
        change = distance(x[13400:], y[13400:], 220 if i else 440, 1700)
        assert change < .001 and (raw == pcm if i else 2.5 < levels[1]-levels[0] < 5)
        errors = []
        for k in (3, 5, 7):
            part = suffix(job, states[k], k)
            offset = states[k]["frame"]-22600
            reply = render(part, caps, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
            if k == 3:
                continue
            # Isolate the preceding stop-vowel-core change at each checkpoint.
            control = render(part, dict(caps, stopVowelCore=False), PROFILES[name])
            held = reference(job, states, name, k)
            width = states[k+1]["frame"]-states[k]["frame"]
            hz = 440*2**((job["notes"][k//2]["midi"]-69)/12)
            pair = [distance(z, held, hz, width) for z in
                    (samples(base64.b64decode(control["audio"])), y[offset:])]
            assert pair[1] < pair[0]
            errors.append(pair)
        results[name] = dict(levels=levels, change=change, distances=errors)
        if not i:
            results[name]["sweep"] = sweep(job, states, old["capabilities"], name)
            compare(root / (name+".wav"), (x, y))
        print(name, levels, change, flush=True)
    compare(root / "duet.wav", [mix(root / ("compact-"+m)) for m in ("base", "trial")])
    compare(root / "singers.wav", [mix(root / (v+"-trial")) for v in ("extended", "compact")])
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prepare(root)
    verify(root)
