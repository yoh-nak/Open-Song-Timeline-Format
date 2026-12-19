"""Long and short /i/ after three explicitly timed Japanese consonants."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from blue_sky import engine
from check_mixed_entries import frequency
from check_opening import phrase
from check_palatal_flow import compare, samples
from check_palatal_i_level import FLAGS, excess
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

PHONES = ("kʲ", "t͡ɕ", "ɕ")*2
OPTIONS = FLAGS+["--velar-k", "--palatal-k", "--affricate-tch", "--fricative-sh", "--fricative-level"]
EDGES = (24000, 36000, 48000, 74400, 81600, 88800)


def score(edit=False):
    data = json.loads(phrase())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "きちし"*2
    for unit, text, kana, symbol in zip(lyrics["units"], "きちし"*2, "キチシ"*2, PHONES, strict=True):
        unit.update(text=text, pronunciation=kana)
        unit["phonetics"][0]["symbols"] = [symbol, "i"]
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        if edit and not v:
            clip["notes"][4]["pitch"] += 2
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        for i, symbol in enumerate(PHONES):
            events[2*i]["symbol"] = symbol
            events[2*i+1]["symbol"] = "i"
    return encode(data)


def verify(folder, v, name):
    old, before, prior = previous(folder/"off", v)
    job, after, states = previous(folder/"on", v)
    assert old["pcm"] == job["pcm"] and prior == states and len(after) == 74880*2
    assert job["pcm"]["startFrame"] == 21600 and job["phonemes"] == old["phonemes"]
    x, y = samples(before), samples(after)
    cursor = 0
    for i, frame in enumerate(EDGES):
        index = 2*i+1
        consonant, vowel = job["phonemes"][index-1:index+1]
        assert (consonant["symbol"], vowel["symbol"]) == (PHONES[i], "i")
        assert consonant["endFrame"] == vowel["startFrame"] == states[index]["frame"] == frame
        assert vowel["endFrame"]-frame == (9600 if i < 3 else 4320)
        edge = frame-21600
        assert x[cursor:edge+432] == y[cursor:edge+432]
        if i == 5:
            # The final 90 ms contains a long release, not a stable reference.
            assert x[edge:] == y[edge:]
        else:
            a, b = excess(x[edge:]), excess(y[edge:])
            assert a > .8 and .59 < b < .66
            target = 440*2**((job["notes"][i]["midi"]-69)/12)
            error = 1200*math.log2(frequency(y, edge+1200, target)/target)
            print(name, i, round(a, 3), round(b, 3), round(error, 3), flush=True)
            assert abs(error) < 3
        cursor = edge+2160
        part = suffix(job, states[index], index)
        result = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == after[2*edge:]
        assert result["checkpoints"] == states[index:]
    assert not any(y[36000:49920])
    assert previous(folder/"edit", v) == previous(folder/"fresh", v)


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"ki-chi-shi.ostf").write_bytes(score())
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        for label in ("off", "on", "edit", "fresh"):
            flags = OPTIONS+([] if label == "off" else ["--palatal-i-level"])
            reports = run(score(label in ("edit", "fresh")), folder/label, engine("compact")+flags,
                          routes={"voice.lower": engine("extended")+flags}, strict=True, mix=True,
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
