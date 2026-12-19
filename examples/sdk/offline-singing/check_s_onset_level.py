"""Measure the /s/ and initial /e/ separately in a bilingual duet."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_join import rms
from check_mapping import COMPACT, EXTENDED
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_release import BASE, song
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

EDGE = 76800-21600
FLAGS = BASE+["--mid-front-opening"]


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    source = song()
    (root / "wave.ostf").write_bytes(source)
    data = json.loads(source)
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    edited = encode(data)
    (root / "edit.ostf").write_bytes(edited)
    for name, cmd in (("compact", COMPACT), ("extended", EXTENDED)):
        for tag, prior in (("-old", None), ("", "-old"), ("-edit", ""), ("-fresh", None)):
            flags = FLAGS+([] if tag == "-old" else ["--s-onset-level"])
            reports = run(edited if tag in ("-edit", "-fresh") else source, root / (name+tag),
                          cmd+flags, strict=True, mix=True,
                          reuse=root / (name+prior) if prior is not None else None)
            modes = [r["mode"] for r in reports]
            print(name, tag, modes, flush=True)
            assert modes == (["partial", "reused"] if tag == "-edit" else ["full", "full"])


def rise(x):
    return 20*math.log10(rms(x[EDGE+240:EDGE+480])/rms(x[EDGE:EDGE+240]))



def probes(job, states, old, profile):
    # Engine-level probes only. Keep the incoming s and its checkpoint.
    part = suffix(job, states[12], 12)
    assert part["phonemes"][0]["symbol"] == "s"
    cap = job["capabilities"]

    def pair(request):
        return [samples(base64.b64decode(render(request, c, profile)["audio"])) for c in (old, cap)]

    changed = 0
    for symbol in "aeiou":
        for midi in (50, 62, 69, 76):
            request = deepcopy(part)
            vowel = request["phonemes"][1]
            vowel["symbol"] = symbol
            note = next(n for n in request["notes"] if n["id"] == vowel["resolvedNoteId"])
            note["midi"] = midi
            x, y = pair(request)
            edge = vowel["startFrame"]-request["pcm"]["startFrame"]
            assert x[:edge+1] == y[:edge+1] and x[edge+288:] == y[edge+288:]
            a, b = x[edge:edge+480], y[edge:edge+480]
            assert max(map(abs, b)) <= max(map(abs, a))
            if x != y:
                changed += 1
                assert rms(b[240:])/rms(b[:240]) < rms(a[240:])/rms(a[:240])
    assert changed >= 18
    print("changed probes", changed, "of 20", flush=True)
    for case in ("gap", "curve", "short", "private"):
        request = deepcopy(part)
        vowel = request["phonemes"][1]
        if case == "gap":
            request["phonemes"][0]["endFrame"] -= 1
        elif case == "curve":
            request["pitchCurves"] = [dict(targetNoteId=vowel["resolvedNoteId"], interpolation="linear",
                                           points=[dict(frame=vowel["startFrame"], value=0),
                                                   dict(frame=vowel["endFrame"], value=25)])]
        elif case == "short":
            vowel["endFrame"] = vowel["startFrame"]+960
        else:
            vowel["namespace"] = "private"
        x, y = pair(request)
        assert x == y, case


def verify(root):
    assert (root / "wave.ostf").read_bytes() == song()
    for name in ("compact", "extended"):
        old, new = root / (name+"-old"), root / name
        edit, fresh = root / (name+"-edit"), root / (name+"-fresh")
        for voice in (0, 1):
            before, plain, inputs = previous(old, voice)
            job, pcm, states = previous(new, voice)
            assert states == inputs
            assert job["pcm"] == before["pcm"] and job["pcm"]["startFrame"] == 21600
            assert job["phonemes"] == before["phonemes"] and job["phonemes"][-1]["startFrame"] == 76800
            assert job["capabilities"]["engineId"] != before["capabilities"]["engineId"]
            assert job["capabilities"]["timing"]["lookaheadFrames"] == (
                before["capabilities"]["timing"]["lookaheadFrames"]+480)
            x, y = samples(plain), samples(pcm)
            assert len(x) == len(y) == 65280
            assert x[:EDGE+1] == y[:EDGE+1] and x[EDGE+288:] == y[EDGE+288:]
            assert max(map(abs, x[EDGE:EDGE+480])) == max(map(abs, y[EDGE:EDGE+480]))
            assert 0 < rise(y) < rise(x)-2
            print(name, voice, rise(x), rise(y), flush=True)
            profile = PROFILES[name]
            resume = render(suffix(job, states[13], 13), job["capabilities"], profile)
            assert base64.b64decode(resume["audio"]) == pcm[2*EDGE:]
            assert resume["checkpoints"] == states[13:]
            assert previous(edit, voice) == previous(fresh, voice)
            if voice == 0:
                probes(job, states, before["capabilities"], profile)
        assert (edit / "mix.wav").read_bytes() == (fresh / "mix.wav").read_bytes()
        assert (edit / "mix.wav").read_bytes() != (new / "mix.wav").read_bytes()
        for stem, filename in (("lead", "0.wav"), ("lower", "1.wav"), ("duet", "mix.wav")):
            compare(root / (name+"-"+stem+".wav"), [read_stem(folder / filename) for folder in (old, new)])


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
