"""Sing 瑠璃色の mar with a voice-local alternative for Japanese /ɯ/."""
import base64
import hashlib
import json
import math
import struct
import wave
from pathlib import Path
import sys

from check_tap_entry import BASE, TRIAL, encode, score
from check_long_breath import db
from check_mixed_entries import frequency
from check_stop_ending import suffix
from continuous import PROFILES, _bridge_tap, render
from check_palatal_flow import compare, samples
from negotiate import UnsupportedPhonemes, run
from reuse import previous


def sea(final=64):
    data = json.loads(score())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "瑠璃いろの mar"
    lyrics["units"].append(dict(id="sea", phraseId=lyrics["phrases"][0]["id"]))
    specs = (("瑠", "ル", "ɾɯ"), ("璃", "リ", "ɾi"), ("い", "イ", "i"),
             ("ろ", "ロ", "ɾo"), ("の", "ノ", "no"), ("mar", "mar", "maɾ"))
    for unit, (text, pronunciation, ipa) in zip(lyrics["units"], specs, strict=True):
        unit.update(text=text, pronunciation=pronunciation,
                    phonetics=[dict(language="es" if text == "mar" else "ja",
                                    alphabet="ipa", symbols=list(ipa))])
    lyrics["units"][0]["phonetics"].append(dict(language="ja", alphabet="ipa", symbols=["ɾ", "u"]))
    for i, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        voice = perf["voiceId"]
        name = track["id"]
        note_id = name+".sea"
        clip["notes"].append(dict(id=note_id))
        lyrics["alignments"].append(dict(id="link."+note_id, voiceId=voice, noteIds=[note_id], unitIds=["sea"]))
        events = perf["phonemeEvents"] = []
        gates = ((0, 360, 168), (360, 240, 84), (600, 240, 0), (840, 240, 48),
                 (1080, 360, 72), (1560, 600, 96))
        pitches = (64, 67, 69, 67, 65, final) if not i else (52, 55, 57, 55, 53, 52)
        for k, (unit, note, gate, midi) in enumerate(zip(lyrics["units"], clip["notes"], gates, pitches, strict=True)):
            at, length, advance = gate
            note.update(start=at, duration=length, pitch=midi)
            end = at+length
            if k+1 < len(gates):
                end = min(end, gates[k+1][0]-gates[k+1][2])
            edges = ([at-advance] if advance else [])+[at]+([end-48] if k == 5 else [])+[end]
            for j, symbol in enumerate(unit["phonetics"][0]["symbols"]):
                events.append(dict(id=f"{name}.{k}.p{j}", unitId=unit["id"], noteId=note["id"],
                                   alphabet="ipa", symbol=symbol, start=edges[j], duration=edges[j+1]-edges[j]))
    return encode(data)


def choices():
    return encode(dict(format="ipa-choice/5", choices=[dict(
        voiceId="voice.lead", unitId="unit.sa", language="ja", eventIds=["lead.0.p0", "lead.0.p1"],
        sourceSymbols=["ɾ", "ɯ"], candidates=[["ɾ", "ɯ"], ["ɾ", "u"]])]))


def command(name, flags):
    return [name if arg == "extended" else arg for arg in flags]


def sing(root, label, name, flags=TRIAL, prior=None, data=None):
    return run(data or sea(), root / label, command("compact-wide", flags),
               routes={"voice.lead": command(name, flags)}, strict=True, mix=True,
               voice_choices={"voice.lead": choices()}, reuse=root / prior if prior else None)


def held(root, label, name, bridge, prior=None, final=64):
    flags = TRIAL + (["--tap-bridge"] if bridge else [])
    def route(profile, voice):
        return command(profile, flags)+["--carry-vowel", voice+".1.p1", voice+".2.p0"]
    return run(sea(final), root / label, route("compact-wide", "lower"),
               routes={"voice.lead": route(name, "lead")}, strict=True, mix=True,
               voice_choices={"voice.lead": choices()}, reuse=root / prior if prior else None)


def bridge_cases(root):
    for label, name, prior, final in (("bridge-extended", "extended", None, 64),
                                      ("bridge-compact", "compact", "bridge-extended", 64),
                                      ("bridge-partial", "compact", "bridge-compact", 65),
                                      ("bridge-fresh", "compact", None, 65)):
        reports = held(root, label, name, True, prior, final)
        print(label, [r["mode"] for r in reports], flush=True)


def prepare(root):
    data = sea()
    (root / "ruri.ostf").write_bytes(data)
    (root / "edit.ostf").write_bytes(sea(65))
    (root / "lead.json").write_bytes(choices())
    try:
        run(data, root / "blocked", command("compact-wide", TRIAL),
            routes={"voice.lead": command("compact", TRIAL)}, strict=True, mix=True)
    except UnsupportedPhonemes as err:
        assert err.report["blockedVoiceCount"] == 1 and not (root / "blocked").exists()
        (root / "blocked.json").write_bytes(encode(err.report))
    else:
        raise AssertionError("unsupported vowel silently accepted")
    for label, name, flags, prior in (("base", "extended", BASE, None),
                                       ("native", "extended", TRIAL, "base"),
                                       ("switch", "compact", TRIAL, "native"),
                                       ("restore", "extended", TRIAL, "switch"),
                                       ("partial", "compact", TRIAL, "switch"),
                                       ("fresh", "compact", TRIAL, None)):
        reports = sing(root, label, name, flags, prior,
                       sea(65) if label in ("partial", "fresh") else data)
        print(label, [r["mode"] for r in reports], flush=True)
    for name in ("extended", "compact"):
        held(root, "held-"+name, name, False)
    bridge_cases(root)


def mix(folder):
    with wave.open(str(folder / "mix.wav"), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, 100680)
        return samples(stream.readframes(100680))


def controls():
    for ms in (8, 12, 16, 22, 40, 52, 60):
        n = ms*48
        raw = struct.pack(f"<{n+288}h", *([8000]*(n+288)))
        for body, scale in ((8000**2, 1), (0, 1), (3000**2, 0), (3000**2, 1)):
            x = bytearray(raw)
            _bridge_tap(x, 0, n, body, scale)
            assert (x != raw) == (8 < ms < 60 and body == 3000**2 and scale == 1)
            assert x[:2] == raw[:2] and x[-2:] == raw[-2:]


def verify(root):
    controls()
    data = (root / "ruri.ostf").read_bytes()
    assert data == sea()
    digest = hashlib.sha256(data).hexdigest()
    blocked = json.loads((root / "blocked.json").read_bytes())
    assert blocked["sourceSha256"] == digest and blocked["unsupportedEventCount"] == 1
    assert blocked["voices"][0]["unsupported"] == [
        dict(eventId="lead.0.p1", alphabet="ipa", symbol="ɯ")]
    results = {}
    for left, right in (("native", "restore"), ("partial", "fresh"), ("bridge-partial", "bridge-fresh")):
        for i in (0, 1):
            assert previous(root / left, i) == previous(root / right, i)
        assert mix(root / left) == mix(root / right)
    for label in ("switch", "restore", "bridge-compact", "partial", "bridge-partial"):
        modes = [json.loads((root / label / f"{i}.report.json").read_bytes())["mode"] for i in (0, 1)]
        assert modes == ["partial" if label.endswith("partial") else "full", "reused"]
    for left, right in (("native", "switch"), ("bridge-extended", "bridge-compact")):
        assert previous(root / left, 1)[1] == previous(root / right, 1)[1]
    for name, label, i in (("extended", "native", 0), ("compact", "switch", 0),
                           ("compact-wide", "switch", 1)):
        singer = "extended" if name == "extended" else "compact"
        plain, hold, bridge = [root / s for s in (label, "held-"+singer, "bridge-"+singer)]
        jobs = [previous(folder, i) for folder in (plain, hold, bridge)]
        job, pcm, states = jobs[-1]
        assert all(j["sourceSha256"] == digest and j["notes"] == job["notes"]
                   and j["phonemes"] == job["phonemes"] and j["pcm"] == job["pcm"] for j, _, _ in jobs)
        assert job["pcm"]["startFrame"] == 19800
        assert job["capabilities"]["timing"]["lookaheadFrames"] == jobs[1][0]["capabilities"]["timing"]["lookaheadFrames"]+2880
        assert job["capabilities"]["range"]["stateFormat"].endswith("+tap-bridge/1")
        phones = job["phonemes"]
        expected = "ɾuɾiiɾonomaɾ" if name == "compact" else "ɾɯɾiiɾonomaɾ"
        assert "".join(p["symbol"] for p in phones) == expected
        assert [p["startFrame"] for p in phones] == [19800, 24000, 30900, 33000, 42000, 51600,
                                                       54000, 62400, 66000, 85200, 90000, 117600]
        if not i:
            report = json.loads((bridge / "0.report.json").read_bytes())
            decision = report["ipaDecisions"][1]
            assert decision["source"] == "ɯ" and decision["requested"] == expected[1]
            assert decision["candidateRank"] == (2 if name == "compact" else 1)
            assert report["ipaDecisions"][-1]["language"] == "es"
        x, y, z = [samples(raw) for _, raw, _ in jobs]
        boundary, tap = 42000-19800, 51600-19800
        steps = [abs(db(v, boundary-960, 960)-db(v, boundary, 960)) for v in (x, y)]
        assert steps[1] < steps[0]
        assert y[:tap] == z[:tap] and y[tap+1344:] == z[tap+1344:]
        rise = [db(v, tap+672, 384)-db(v, tap-1536, 768) for v in (y, z)]
        if not i:
            assert rise[0]-rise[1] > 2
            # An authored trajectory on the departing vowel takes priority.
            curve = dict(id="fixed", targetNoteId=job["notes"][2]["id"],
                         interpolation="step", points=[dict(frame=42000, value=8)])
            guarded = [render(dict(j, pitchCurves=[curve]), j["capabilities"], PROFILES[name])
                       for j, _, _ in jobs[1:]]
            assert guarded[0]["audio"] == guarded[1]["audio"]
        pitches = []
        for k in (1, 2):
            note = job["notes"][k]
            target = 440*2**((note["midi"]-69)/12)
            measured = frequency(z, note["startFrame"]-19800+2400, target)
            pitches.append(1200*math.log2(measured/target))
        assert max(map(abs, pitches)) < 5
        req = suffix(job, states[5], 5)
        response = render(req, job["capabilities"], PROFILES[name])
        assert base64.b64decode(response["audio"]) == pcm[2*tap:]
        assert response["checkpoints"] == states[5:]
        results[name] = dict(step=steps, rise=rise, cents=pitches)
        print(name, results[name], flush=True)
        if not i:
            compare(root / f"{name}-join.wav", (x, y))
            compare(root / f"{name}-tap.wav", (y, z))
    compare(root / "singers.wav", [mix(root / ("bridge-"+p)) for p in ("extended", "compact")])
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    prepare(root)
    verify(root)
