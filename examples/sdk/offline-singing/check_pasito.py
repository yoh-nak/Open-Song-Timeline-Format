"""Measure short vowels under authored bends across a Japanese/Spanish handoff."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from blue_sky import engine
from check_ki_chi_shi import OPTIONS
from check_little_star import STARTS, rise, stars
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, _air_curve_weight, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

SPANISH = ("pa", "si", "to", "a", "pa", "so")
BASE = OPTIONS+["--palatal-i-level", "--short-air-level"]


def song(edit=False):
    data = json.loads(stars())
    data["timeline"]["tempoChanges"] = [dict(at=0, bpm=120), dict(at=2520, bpm=100)]
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "きみと、pasito a paso"
    for unit, ipa in zip(lyrics["units"][3:], SPANISH, strict=True):
        unit.update(text=ipa, pronunciation=ipa,
                    phonetics=[dict(language="es", alphabet="ipa", symbols=list(ipa))])
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        events = perf["phonemeEvents"][:6]
        for i, ipa in enumerate(SPANISH, 3):
            note = clip["notes"][i]
            if i > 3 and len(ipa) == 2:
                events[-1]["duration"] -= 96
            for k, symbol in enumerate(ipa):
                lead = len(ipa) == 2 and k == 0
                events.append(dict(id=note["id"]+f".p{k}", unitId=f"sky.u{i}", noteId=note["id"],
                                   alphabet="ipa", symbol=symbol, start=STARTS[i]-(96 if lead else 0),
                                   duration=96 if lead else note["duration"]))
            if i in (3, 5, 7):
                depth = 45 if edit and i == 7 and not v else (30 if not v else -25)
                perf["pitchCurves"].append(dict(id=note["id"]+".bend", targetNoteId=note["id"],
                    unit="cents", interpolation="linear", points=[
                        dict(at=STARTS[i]+offset, value=value)
                        for offset, value in ((0, 0), (192, depth), (264, 0))]))
        perf["phonemeEvents"] = events
    return encode(data)


def guards():
    def weight(depth, at=0, end=0, interpolation="linear", last=7920):
        curve = dict(interpolation=interpolation, points=[
            dict(frame=at, value=0), dict(frame=5760, value=depth), dict(frame=last, value=end)])
        return _air_curve_weight(curve, 0, 7920)

    assert weight(-35) == 1 and 0 < weight(45) < 1 and weight(60) == 0
    assert weight(20, at=1) == weight(20, end=1) == weight(20, last=7921) == 0
    assert weight(20, interpolation="step") == 0


def pitch_path(phases, start, midi, depth, first):
    # The 75 ms rest is silent and consumes no glottal cycles. At 960 PPQ
    # the first 120 ticks of the first bend precede the tempo change.
    origin = start-3600
    hz = 440*2**((midi-69)/12)
    worst = 0.
    for frame in range(7320 if first else 7920):
        ticks = (min(frame, 3000)/25+max(0, frame-3000)/30) if first else frame/30
        expected = depth*min(ticks/192, (264-ticks)/72)
        i = origin+frame
        actual = 1200*math.log2((phases[i]-phases[i-1])%1*48000/hz)
        worst = max(worst, abs(expected-actual))
    assert worst < .001, worst
    return worst


def verify(root, name, v):
    old, before, checkpoints = previous(root/"off", v)
    job, after, states = previous(root/"on", v)
    assert old["pcm"] == job["pcm"] and states == checkpoints
    assert old["pitchCurves"] == job["pitchCurves"] and old["phonemes"] == job["phonemes"]
    assert job["pcm"]["startFrame"] == 21600 and len(after) == 124680*2
    languages = {u["id"]: u["phonetics"][0]["language"] for u in job["units"]}
    assert [languages[p["unit_id"]] for p in job["phonemes"]] == ["ja"]*6+["es"]*11
    x, y = samples(before), samples(after)
    assert not any(y[32400:36000])
    phases = pulse_positions(job, after, name)
    assert phases == pulse_positions(old, before, name)
    depth = -25 if v else 30
    first = job["pitchCurves"][0]["points"][1]
    assert first["frame"] == 63000 and first["derived"] and first["value"] == depth*120/192
    cursor = 0
    for event, note, frame in ((7, 3, 60000), (11, 5, 81000), (14, 7, 109800)):
        start = frame-21600
        assert states[event]["frame"] == frame
        assert x[cursor:start+576] == y[cursor:start+576]
        cursor = start+3360
        a, b = rise(x, start), rise(y, start)
        error = pitch_path(phases, start, job["notes"][note]["midi"], depth, note == 3)
        print(name, frame, round(a, 3), round(b, 3), "cents", round(error, 6), flush=True)
        if event == 7 and not v:
            assert a == b and a < .7 and x[start:cursor] == y[start:cursor]
        else:
            assert .7 < b < .8 and b < a-.25
        part = suffix(job, states[event], event)
        result = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == after[2*start:]
        assert result["checkpoints"] == states[event:]
    assert x[cursor:] == y[cursor:]
    assert previous(root/"edit", v) == previous(root/"fresh", v)


def switch(root):
    flags = BASE+["--bent-air-level"]
    # Reverse the singers without changing the authored notes or bends.
    reports = run(song(), root/"switch", engine("extended")+flags,
                  routes={"voice.lower": engine("compact")+flags}, strict=True, mix=True,
                  reuse=root/"on")
    assert [r["mode"] for r in reports] == ["full", "full"]
    for v, name in enumerate(("extended", "compact")):
        old, before, _ = previous(root/"on", v)
        job, after, states = previous(root/"switch", v)
        assert before != after and len(before) == len(after)
        for key in ("pcm", "notes", "units", "alignments", "phonemes", "pitchCurves", "tempos"):
            assert old[key] == job[key]
        phases = pulse_positions(job, after, name)
        for event, note in ((7, 3), (11, 5), (14, 7)):
            pitch_path(phases, states[event]["frame"]-21600, job["notes"][note]["midi"],
                       -25 if v else 30, note == 3)
    compare(root/"singers.wav", [read_stem(root/k/"mix.wav") for k in ("on", "switch")])


def check(output):
    guards()
    output.mkdir(parents=True, exist_ok=False)
    (output/"pasito.ostf").write_bytes(song())
    with TemporaryDirectory() as temp:
        root = Path(temp)
        for label in ("off", "on", "edit", "fresh"):
            flags = BASE+([] if label == "off" else ["--bent-air-level"])
            reports = run(song(label in ("edit", "fresh")), root/label, engine("compact")+flags,
                          routes={"voice.lower": engine("extended")+flags}, strict=True, mix=True,
                          reuse=root/"on" if label == "edit" else None)
            modes = [r["mode"] for r in reports]
            print(label, modes, flush=True)
            assert modes == (["partial", "reused"] if label == "edit" else ["full", "full"])
        for v, name in enumerate(("compact", "extended")):
            verify(root, name, v)
        assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
        assert (root/"edit/mix.wav").read_bytes() != (root/"on/mix.wav").read_bytes()
        switch(root)
        (output/"singers.wav").write_bytes((root/"singers.wav").read_bytes())
        for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(output/(label+".wav"), [read_stem(root/k/filename) for k in ("off", "on")])


if __name__ == "__main__":
    check(Path(sys.argv[1]))
