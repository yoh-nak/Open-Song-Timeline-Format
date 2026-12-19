"""A Japanese duet with an explicitly linked /i/ across two notes."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from blue_sky import engine, score
from check_bilingual_gaps import db
from check_ki_chi_shi import OPTIONS
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

TEXT = "きみとちいさなほし"
IPA = ("kʲi", "mi", "to", "t͡ɕi", "i", "sa", "na", "ho", "ɕi")
STARTS = (0, 360, 720, 1440, 1800, 2160, 2520, 3120, 3480, 4320)
PITCHES = ((64, 67, 69, 72, 69, 67, 64, 62, 64),
           (55, 59, 60, 64, 60, 59, 55, 53, 55))


def stars(edit=False):
    data = json.loads(score())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = TEXT
    lyrics["units"] = lyrics["units"][:9]
    lyrics["alignments"] = [link for link in lyrics["alignments"]
                            if link["unitIds"][0] in {u["id"] for u in lyrics["units"]}]
    for unit, text, kana, ipa in zip(lyrics["units"], TEXT, "キミトチイサナホシ", IPA, strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = [ipa[:-1], ipa[-1]] if len(ipa)>1 else [ipa]
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        clip.update(duration=STARTS[-1], notes=clip["notes"][:9])
        perf = clip["vocalPerformances"][0]
        perf.update(pitchCurves=[], phonemeEvents=[])
        for i, (note, ipa) in enumerate(zip(clip["notes"], IPA, strict=True)):
            a, b = STARTS[i:i+2]
            if i == 2:
                b -= 240
            note.update(start=a, duration=b-a, pitch=PITCHES[v][i]+(2 if edit and not v and i == 7 else 0))
            events = perf["phonemeEvents"]
            if i and i != 3 and len(ipa)>1:
                events[-1]["duration"] -= 96
            for k, symbol in enumerate(lyrics["units"][i]["phonetics"][0]["symbols"]):
                consonant = not k and len(ipa)>1
                events.append(dict(id=note["id"]+f".p{k}", unitId=f"sky.u{i}", noteId=note["id"],
                                   alphabet="ipa", symbol=symbol, start=a-96 if consonant else a,
                                   duration=96 if consonant else b-a))
    return encode(data)


def command(v):
    voice = ("lead", "lower")[v]
    return engine(("compact", "extended")[v])+OPTIONS+[
        "--palatal-i-level", "--carry-vowel", voice+".n3.p1", voice+".n4.p0"]


def rise(x, start):
    return db(x[start+720:start+1920])-db(x[start+3360:start+5040])


def verify(folder, v, name):
    control, before, old = previous(folder/"off", v)
    job, after, states = previous(folder/"on", v)
    assert control["pcm"] == job["pcm"] and len(after) == 125280*2
    assert control["phonemes"] == job["phonemes"] and old == states
    assert job["pcm"]["startFrame"] == 21600
    assert job["capabilities"]["timing"]["lookaheadFrames"] == (
        control["capabilities"]["timing"]["lookaheadFrames"]+5040)
    x, y = samples(before), samples(after)
    assert not any(y[32400:36000])
    cursor = 0
    for index, start in ((5, 20400), (10, 60000), (14, 88800)):
        assert states[index]["frame"] == start+21600
        assert x[cursor:start+576] == y[cursor:start+576]
        cursor = start+3360
        a, b = rise(x, start), rise(y, start)
        print(name, index, round(a, 3), round(b, 3), flush=True)
        assert .7 < b < .8 and b < a-.1
        part = suffix(job, states[index], index)
        answer = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(answer["audio"]) == after[start*2:]
        assert answer["checkpoints"] == states[index:]
    assert x[cursor:] == y[cursor:]
    phases = pulse_positions(job, after, name)
    # Subtract the 75 ms silent gap from the glottal clock.
    boundary = 49200-3600
    pitch = 440*2**((PITCHES[v][3]-69)/12)
    path = [1200*math.log2((phases[i]-phases[i-1])%1*48000/pitch)
            for i in (boundary-2304, boundary-1152, boundary)]
    delta = 100*(PITCHES[v][4]-PITCHES[v][3])
    print(name, "glide", [round(z, 2) for z in path], flush=True)
    assert max(abs(z-ref) for z, ref in zip(path, (0, delta/2, delta))) < 1
    errors = []
    for i, note in enumerate(job["notes"]):
        start = note["startFrame"]-21600
        target = 440*2**((PITCHES[v][i]-69)/12)
        errors.append(abs(1200*math.log2(frequency(y, start+1680, target)/target)))
    print(name, "max cents", round(max(errors), 3), flush=True)
    assert len(errors) == 9 and max(errors) < 2
    assert previous(folder/"edit", v) == previous(folder/"fresh", v)


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"stars.ostf").write_bytes(stars())
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        for label in ("off", "on", "edit", "fresh"):
            flags = [] if label == "off" else ["--short-air-level"]
            reports = run(stars(label in ("edit", "fresh")), folder/label, command(0)+flags,
                          routes={"voice.lower": command(1)+flags}, strict=True, mix=True,
                          reuse=folder/"on" if label == "edit" else None)
            modes = [r["mode"] for r in reports]
            print(label, modes, flush=True)
            assert modes == (["partial", "reused"] if label == "edit" else ["full", "full"])
        for v, name in enumerate(("compact", "extended")):
            verify(folder, v, name)
        assert (folder/"edit/mix.wav").read_bytes() == (folder/"fresh/mix.wav").read_bytes()
        assert (folder/"edit/mix.wav").read_bytes() != (folder/"on/mix.wav").read_bytes()
        for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(output/(label+".wav"), [read_stem(folder/k/filename) for k in ("off", "on")])


if __name__ == "__main__":
    check(Path(sys.argv[1]))
