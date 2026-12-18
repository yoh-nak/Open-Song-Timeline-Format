"""Measure voicing from ɴ through the pre-note ɡ of おんがくを."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

import continuous
from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_mora_nasal import MORA
from check_mora_release import forever
from check_voice_choices import encode
from negotiate import run
from reuse import previous

STOPS = MORA + ["--velar-k", "--velar-g", "--alveolar-d", "--bilabial-b"]


def music():
    score = json.loads(forever())
    score["song"]["title"] = score["lyrics"]["phrases"][0]["text"] = "おんがくを"
    for unit, text, kana, ipa in zip(score["lyrics"]["units"], "おんがくを", "オンガクオ",
                                     ("o", "ɴ", "ɡa", "ku", "o"), strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = list(ipa)
    for index, track in enumerate(score["tracks"]):
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for event, symbol in zip(events, "oɴauo", strict=True):
            event["symbol"] = symbol
        if not index:
            events[2]["duration"] -= 120
            for i, phone in ((3, "k"), (2, "ɡ")):
                events.insert(i, dict(events[i], id=f"stop.{i}", start=events[i]["start"]-120,
                                      duration=120, symbol=phone))
    return encode(score)


def clock(job, profile, symbol="ɡ", guard=None):
    # Read glottal phase directly so the noisy burst cannot bias the F0 estimate.
    left, stop, vowel = job["phonemes"][1:4]
    edge = stop["startFrame"]
    start = edge-4800
    phones = [dict(left, startFrame=start), dict(stop, symbol=symbol),
              dict(vowel, endFrame=vowel["startFrame"]+2400)]
    shape = dict(job["pcm"], startFrame=start, frameCount=phones[-1]["endFrame"]-start)
    curves = list(job["pitchCurves"])
    if guard == "gap":
        phones[0]["endFrame"] -= 1
    elif guard == "short":
        phones[0]["endFrame"] = phones[1]["startFrame"] = stop["endFrame"]-480
    elif guard in ("left", "right"):
        note = left if guard == "left" else stop
        curves.append(dict(curves[0], id="probe", targetNoteId=note["resolvedNoteId"],
                           points=[dict(frame=start, value=25, at=0)]))
    trial = dict(job, phonemes=phones, pcm=shape, pitchCurves=curves)
    phases = []
    pulse = continuous.glottal_pulse

    def observe(phase, *args):
        phases.append(phase)
        return pulse(phase, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        continuous.render(trial, job["capabilities"], profile)
    if guard:
        return phases
    hz = [((phases[i]-phases[i-1]) % 1)*48000 for i in range(4799, 10801)]
    return [hz[i] for i in (0, 1, 2161, 4321, 6001)]


def verify(root):
    data = music()
    (root / "music.ostf").write_bytes(data)

    def save(label, engine, prior=None, source=data):
        return run(source, root / label, MORA, routes={"voice.lead": engine}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    metrics = {}
    prior = None
    for name in ("extended", "compact"):
        profile = continuous.PROFILES[name]
        cmd = STOPS.copy()
        cmd[cmd.index("extended")] = name
        old = name+"-step"
        modes = save(old, cmd, prior)
        if prior:
            assert [r["mode"] for r in modes] == ["full", "reused"]
        cmd.append("--mora-stop")
        modes = save(name, cmd, old)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        a, b = matched(root, (old, name)).values()
        job, pcm, states = previous(root / name, 0)
        control = previous(root / old, 0)[0]
        for key in ("sourceSha256", "units", "pitchCurves", "notes", "phonemes", "tempos", "pcm"):
            assert job[key] == control[key]
        lower = previous(root / name, 1)
        assert lower == previous(root / "extended-step", 1)
        assert lower[0]["phonemes"][2]["startFrame"] == 108000
        nasal, stop, vowel = job["phonemes"][1:4]
        assert (nasal["endFrame"], stop["startFrame"], stop["endFrame"], vowel["startFrame"]) == (
            102000, 102000, 108000, 108000)
        split = 102000-job["pcm"]["startFrame"]
        assert len(base64.b64decode(states[2]["state"])) == 1+len(base64.b64decode(
            previous(root / old, 0)[2][2]["state"]))
        assert a[:split] == b[:split] and max(map(abs, b)) < 32767
        values = dict(sourceHz=[clock(j, profile) for j in (control, job)],
                      edgeStep=[abs(x[split]-x[split-1]) for x in (a, b)],
                      firstRms=[rms(x[split:split+240]) for x in (a, b)],
                      lastRms=rms(b[split-240:split]),
                      closureRms=rms(b[split+960:split+3840]),
                      burstRms=rms(b[split+5184:split+5424]),
                      vowelHz=pitch(b, split+10800, 2400))
        print(name, values, flush=True)
        metrics[name] = values
        assert values["edgeStep"][1] < .2*values["edgeStep"][0]
        assert abs(values["firstRms"][1]/values["lastRms"]-1) < .06
        assert values["firstRms"][1] < .9*values["firstRms"][0]
        before, after = values["sourceHz"]
        assert before[1]-before[0] > 20 and abs(after[1]-after[0]) < .001
        assert abs(after[2]-math.sqrt(after[0]*after[-1])) < .01
        assert abs(after[3]-392) < .1 and abs(values["vowelHz"]-392) < .6
        assert values["closureRms"] > 200 and values["burstRms"] > 500
        if name == "extended":
            for symbol in ("d", "b"):
                assert clock(job, profile, symbol) == after
            for guard in ("gap", "short", "left", "right"):
                assert clock(control, profile, guard=guard) == clock(job, profile, guard=guard)
        for i in (2, 3):
            frame = states[i]["frame"]
            offset = frame-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=frame, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            result = continuous.render(part, job["capabilities"], profile)
            assert base64.b64decode(result["audio"]) == pcm[2*offset:]
            assert result["checkpoints"] == states[i:]
        prior = name
    edited = json.loads(data)
    edited["tracks"][0]["clips"][0]["notes"][2]["pitch"] -= 3
    changed = encode(edited)
    modes = save("partial", cmd, prior, changed)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, source=changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified stop pitch, curve guards, two singers, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
