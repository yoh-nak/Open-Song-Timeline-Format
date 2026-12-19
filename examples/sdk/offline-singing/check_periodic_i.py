"""Short C5 /i/ with eight consonant attacks and two bilingual melodies."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import random
import struct
import sys

from check_long_breath import db
from check_manabi import distance
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_vida import TRIAL as BASE, save, vida
from check_waves import mix
from continuous import PROFILES, _support_brief_i, render
from reuse import previous
from wind_song import encode, lead_choices

TRIAL = BASE+["--periodic-i"]


def melody(title, final=62):
    data = json.loads(vida(final))
    data["tracks"][0]["clips"][0]["notes"][1]["pitch"] = 72
    if title == "kimi":
        lyrics = data["lyrics"]
        data["song"]["title"] = lyrics["phrases"][0]["text"] = "きみと vida"
        for i, ipa in enumerate(("ki", "mi", "to")):
            lyrics["units"][i].update(text="きみと"[i], pronunciation="キミト"[i],
                                      phonetics=[dict(language="ja", alphabet="ipa", symbols=list(ipa))])
            for track in data["tracks"]:
                events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
                for j, symbol in enumerate(ipa):
                    events[2*i+j]["symbol"] = symbol
    return encode(data)


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    for title in ("hibiku", "kimi"):
        data = melody(title)
        (root / (title+".ostf")).write_bytes(data)
        if title == "hibiku":
            (root / "hibiku.json").write_bytes(lead_choices(data))
        for label, flags in (("base", BASE), ("trial", TRIAL)):
            prefix = title+"-"+label
            for name in ("extended", "compact"):
                prior = prefix+"-extended" if name == "compact" else None
                modes = save(root, prefix+"-"+name, name, flags, prior, data)
                assert modes == ["full", "reused" if prior else "full"]
    for label, prior in (("edit", "kimi-trial-compact"), ("fresh", None)):
        modes = save(root, label, "compact", TRIAL, prior, melody("kimi", 64))
        assert modes == (["partial", "reused"] if prior else ["full"]*2)


def controls():
    rng = random.Random(5)
    step = math.tau*523.251/48000
    for kind in ("silence", "dc", "noise", "harmonic", "note", "peak", "low"):
        x = [round(1800*math.sin(step*k*(4 if kind == "harmonic" else 1))) for k in range(1700)]
        if kind in ("silence", "dc"):
            x = [0 if kind == "silence" else 900]*1700
        if kind == "noise":
            x = [rng.randint(-2000, 2000) for _ in x]
        if kind == "peak":
            x[1250] = -32768
        raw = struct.pack("<1700h", *x)
        audio = bytearray(raw)
        _support_brief_i(audio, 0, 1700, 1., hz=440 if kind == "low" else 523.251, after_b=False)
        assert (audio != raw) == (kind == "note"), kind


def probe(job, states, name, old):
    rows = {}
    for symbol in ("b", "d", "ɡ", "m", "n", "k", "s", "ç"):
        part = deepcopy(suffix(job, states[1], 1))
        part["phonemes"] = part["phonemes"][:4]
        part["phonemes"][1]["symbol"] = symbol
        part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-part["pcm"]["startFrame"]
        def pair():
            return [samples(base64.b64decode(render(part, caps, PROFILES[name])["audio"]))
                    for caps in (old, job["capabilities"])]
        x, y = pair()
        assert x[:12001] == y[:12001] and x[13699:] == y[13699:]
        levels = [db(z, 12000, 1700) for z in (x, y)]
        assert 0 < levels[1]-levels[0] <= 8.5 and max(map(abs, y)) < 32767
        rows[symbol] = levels
        if symbol in ("b", "m"):
            part["pitchCurves"] = [dict(id="held", targetNoteId=job["notes"][1]["id"],
                                         interpolation="step", points=[dict(frame=36000, value=8)])]
            a, b = pair()
            assert a == b
    return rows


def timing_cases(root):
    # Share the longest of the opening probes. All three configurations
    # should produce the same /mi/ when no /b/ precedes the high vowel.
    for reserved, omit in ((0, ("--brief-b-support", "--b-opening")), (60, ("--brief-b-support",))):
        flags = [arg for arg in BASE if arg not in omit]
        label = f"timing-{reserved}"
        save(root, label, "compact", flags, data=melody("kimi"))
        save(root, label+"-trial", "compact", flags+["--periodic-i"], label, melody("kimi"))
        before = previous(root / label, 0)[0]["capabilities"]["timing"]
        job, pcm, _ = previous(root / (label+"-trial"), 0)
        assert job["capabilities"]["timing"]["lookaheadFrames"]-before["lookaheadFrames"] == 48*(80-reserved)
        assert pcm == previous(root / "kimi-trial-compact", 0)[1]


def verify(root):
    controls()
    results = {}
    for i in (0, 1):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert mix(root / "edit") == mix(root / "fresh")
    for title in ("hibiku", "kimi"):
        assert melody(title) == (root / (title+".ostf")).read_bytes()
        for name in ("extended", "compact"):
            folders = [root / (title+"-"+mode+"-"+name) for mode in ("base", "trial")]
            old, raw, prior = previous(folders[0], 0)
            job, pcm, states = previous(folders[1], 0)
            assert previous(folders[0], 1)[1] == previous(folders[1], 1)[1]
            for key in ("sourceSha256", "phonemes", "pcm", "pitchCurves", "tempos", "notes", "units"):
                assert job[key] == old[key]
            assert prior == states and states[3]["frame"] == 36000 and states[4]["frame"] == 37700
            assert source_phases(old, name, raw) == source_phases(job, name, pcm)
            assert job["capabilities"]["timing"] == old["capabilities"]["timing"]
            assert raw[:26802] == pcm[:26802] and raw[30198:] == pcm[30198:]
            x, y = samples(raw), samples(pcm)
            levels = [db(z, 13400, 1700) for z in (x, y)]
            delta = distance(x[13400:], y[13400:], 440*2**.25, 1700)
            assert levels[0] < levels[1] and -17 < levels[1] < -15 and delta < .001
            report = json.loads((folders[1] / "0.report.json").read_bytes())
            if title == "hibiku":
                assert report["ipaCandidates"][0]["candidateRank"] == (2 if name == "compact" else 1)
            else:
                assert not report.get("ipaCandidates")
            languages = {u["id"]: u["phonetics"][0]["language"] for u in job["units"]}
            assert [languages[p["unit_id"]] for p in job["phonemes"]] == ["ja"]*6+["es"]*4
            for k in (2, 3, 4):
                part = suffix(job, states[k], k)
                reply = render(part, job["capabilities"], PROFILES[name])
                assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-22600):]
                assert reply["checkpoints"] == states[k:]
            label = title+"-"+name
            results[label] = dict(levels=levels, spectralChange=delta)
            if title == "hibiku":
                results[label]["probes"] = probe(job, states, name, old["capabilities"])
            print(label, levels, delta, flush=True)
            compare(root / (label+".wav"), (x, y))
            if name == "compact":
                compare(root / (title+"-duet.wav"), [mix(f) for f in folders])
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prepare(root)
    verify(root)
    timing_cases(root)
