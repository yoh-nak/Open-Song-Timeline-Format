"""Compare the /çi/ in a Japanese duet and verify a lower-part pitch edit."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import struct
import wave
from tempfile import TemporaryDirectory

from blue_sky import engine, score
from check_bilingual_gaps import db
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous

FLAGS = ["--phrase-v1", "--palatal-h", "--palatal-opening", "--palatal-flow",
         "--settle-entry", "--air-handoff", "--palatal-rise", "--phrase-air",
         "--jet-balance", "--syllable-balance", "--tap-approach", "--tap-bridge",
         "--close-support", "--short-close-support"]


def sky(edit=False):
    data = json.loads(score())
    data["lyrics"]["units"][8]["phonetics"][0]["symbols"][0] = "ç"
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["vocalPerformances"][0]["phonemeEvents"][15]["symbol"] = "ç"
    if edit:
        data["tracks"][1]["clips"][0]["notes"][8]["pitch"] = 64
    return encode(data)


def excess(x):
    return db(x[576:1440])-db(x[2160:3600])


def sweep(job, points):
    # Isolate the release, vowel and following tap from the saved /ç/ state.
    part = deepcopy(suffix(job, points[15], 15))
    part["phonemes"] = part["phonemes"][:3]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-part["pcm"]["startFrame"]
    for midi in (55, 57, 60, 62, 64, 67, 69, 72):
        part["notes"][8]["midi"] = midi
        pair = []
        for enabled in (False, True):
            caps = dict(job["capabilities"], palatalILevel=enabled)
            reply = render(part, caps, PROFILES["extended"])
            pair.append(samples(base64.b64decode(reply["audio"])))
        x, y = pair
        assert x[:3312] == y[:3312] and x[5040:] == y[5040:]
        a, b = excess(x[2880:]), excess(y[2880:])
        print(midi, round(a, 3), round(b, 3), flush=True)
        if midi <= 64:
            assert a > 1 and .59 < b < .65
        else:
            assert x == y


def focus(path, x, y, edge):
    """Repeat both versions at one gain, with fades outside the target."""
    ms = 48
    with wave.open(str(path), "wb") as stream:
        stream.setparams((1, 2, 48000, 0, "NONE", "NONE"))
        for take in (x, y, x, y):
            segment = take[edge-150*ms:edge+300*ms]
            assert len(segment) == 450*ms
            values = [round(v*min(1., i/(10*ms), (len(segment)-1-i)/(10*ms)))
                      for i, v in enumerate(segment)]
            assert values[150*ms:240*ms] == list(take[edge:edge+90*ms])
            stream.writeframes(struct.pack(f"<{len(values)}h", *values))
            stream.writeframes(bytes(2*300*ms))


def verify(folder, output):
    for v, name in enumerate(("compact", "extended")):
        old, raw, prior = previous(folder/"before", v)
        job, pcm, states = previous(folder/"after", v)
        assert old["pcm"] == job["pcm"] and old["pitchCurves"] == job["pitchCurves"]
        assert prior == states and len(pcm) == 211680*2
        assert [p["symbol"] for p in job["phonemes"][15:18]] == ["ç", "i", "ɾ"]
        assert [s["frame"] for s in states[15:18]] == [100320, 103200, 107520]
        assert [t["bpm"] for t in job["tempos"]] == [120, 100, 80]
        edge = 103200-job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert x[:edge+432] == y[:edge+432] and x[edge+2160:] == y[edge+2160:]
        target = 440*2**((job["notes"][8]["midi"]-69)/12)
        cents = 1200*math.log2(frequency(y, edge+1440, target)/target)
        print(name, round(excess(x[edge:]), 3), round(excess(y[edge:]), 3), round(cents, 3), flush=True)
        assert abs(cents) < 2
        if v:
            assert excess(x[edge:]) > 1.8 and .59 < excess(y[edge:]) < .65
            sweep(job, states)
            focus(output/"focus.wav", x, y, edge)
        else:
            assert raw == pcm
        part = suffix(job, states[16], 16)
        answer = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(answer["audio"]) == pcm[2*edge:]
        assert answer["checkpoints"] == states[16:]
        assert previous(folder/"edit", v) == previous(folder/"fresh", v)
    assert (folder/"edit/mix.wav").read_bytes() == (folder/"fresh/mix.wav").read_bytes()
    assert (folder/"edit/mix.wav").read_bytes() != (folder/"after/mix.wav").read_bytes()
    for label, filename in (("lower", "1.wav"), ("duet", "mix.wav")):
        compare(output/(label+".wav"), [read_stem(folder/k/filename) for k in ("before", "after")])


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    (output/"sky-chi.ostf").write_bytes(sky())
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        for label in ("before", "after", "edit", "fresh"):
            flags = FLAGS+([] if label == "before" else ["--palatal-i-level"])
            reports = run(sky(label in ("edit", "fresh")), folder/label, engine("compact")+flags,
                          routes={"voice.lower": engine("extended")+flags}, strict=True, mix=True,
                          reuse=folder/"after" if label == "edit" else None)
            modes = [r["mode"] for r in reports]
            print(label, modes, flush=True)
            assert modes == (["reused", "partial"] if label == "edit" else ["full", "full"])
        verify(folder, output)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
