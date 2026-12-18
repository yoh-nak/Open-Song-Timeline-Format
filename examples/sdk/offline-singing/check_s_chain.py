"""Measure five consecutive Japanese s onsets under a tempo change."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from check_brief_slide import short_phrase
from check_join import rms
from check_mixed_curve import SUPPORT
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, OPTIONS
from negotiate import run
from reuse import previous


def song(edit=False):
    score = json.loads(short_phrase())
    lyrics = score["lyrics"]
    text, reading, vowels = ("させさそさ", "サセサソサ", "aeaoa") if edit else ("させすそさ", "サセスソサ", "aeɯoa")
    lyrics["phrases"][0]["text"] = text
    for unit, char, kana, vowel in zip(lyrics["units"], text, reading, vowels, strict=True):
        unit.update(text=char, pronunciation=kana,
                    phonetics=[dict(alphabet="ipa", language="ja", symbols=["s", vowel])])
    for track in score["tracks"]:
        clip = track["clips"][0]
        events = []
        for i, (note, unit, vowel, pitch) in enumerate(zip(
                clip["notes"], lyrics["units"], vowels, (64, 67, 69, 67, 64), strict=True)):
            start = i*720
            note.update(start=start, duration=720, pitch=pitch if track is score["tracks"][0] else pitch-7)
            body = dict(unitId=unit["id"], alphabet="ipa")
            events.append(dict(body, id="s."+note["id"], symbol="s", start=start-120, duration=120))
            events.append(dict(body, id="v."+note["id"], noteId=note["id"], symbol=vowel,
                               start=start, duration=720 if i == 4 else 600))
        perf = clip["vocalPerformances"][0]
        perf.update(phonemeEvents=events, pitchCurves=[])
    return encode(score)


def level(x, cut, ms, width=1):
    start = cut+ms*48
    return 20*math.log10(max(1., rms(x[start:start+width*48]))/32768)


def check(root):
    data = song()
    (root / "chain.ostf").write_bytes(data)
    cmd = BASE+["extended"]+OPTIONS+SUPPORT+["--s-release"]
    lower = BASE+["compact-wide"]+OPTIONS+SUPPORT+["--s-release"]
    def save(label, source=data, prior=None):
        return run(source, root / label, lower, routes={"voice.lead": cmd},
                   strict=True, mix=True, reuse=root / prior if prior else None)

    save("chain")
    edited = song(True)
    (root / "edited.ostf").write_bytes(edited)
    modes = save("partial", edited, "chain")
    print([r["mode"] for r in modes], flush=True)
    assert [r["mode"] for r in modes] == ["partial", "partial"]
    save("fresh", edited)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    results = {}
    for voice, name in enumerate(("extended", "compact-wide")):
        job, pcm, states = previous(root / "chain", voice)
        updated = previous(root / "partial", voice)
        assert updated == previous(root / "fresh", voice)
        assert [s["frame"] for s in states] == [21000, 24000, 39600, 43200, 61200,
                                                 64800, 82800, 86400, 104400, 108000]
        assert [p["symbol"] for p in job["phonemes"]] == list("sasesɯsosa")
        assert updated[0]["phonemes"][5]["symbol"] == "a"
        origin = job["pcm"]["startFrame"]
        cut = states[5]["frame"]-origin
        assert pcm[:2*(cut-288)] == updated[1][:2*(cut-288)]
        assert pcm[2*(cut-288):2*cut] != updated[1][2*(cut-288):2*cut]
        caps = job["capabilities"]
        old = deepcopy(caps)
        assert old.pop("linkedS")
        old["engineId"] = old["engineId"].replace("-linked-", "-")
        profile = PROFILES[name]
        reply = render(job, old, profile)
        assert reply["checkpoints"] == states
        x, y = samples(base64.b64decode(reply["audio"])), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        cursor = 0
        rows = results[name] = []
        for i in (2, 4, 6, 8):
            start = states[i]["frame"]
            offset = start-origin
            assert x[cursor:offset] == y[cursor:offset]
            cursor = offset+336
            low = [min(level(z, offset, t, 3) for t in range(-2, 4)) for z in (x, y)]
            body = [level(z, offset, 0, 50) for z in (x, y)]
            print(name, start, low, body, flush=True)
            assert low[1]-low[0] > 2
            assert abs(body[1]-body[0]) < 1
            rows.append(dict(frame=start, lowDb=low, bodyDb=body))
        assert x[cursor:] == y[cursor:]
        # A break, even one frame, clears the incoming resonance.
        gap = deepcopy(job)
        gap["phonemes"] = gap["phonemes"][:4]
        gap["phonemes"][1]["endFrame"] -= 1
        gap["pcm"]["frameCount"] = gap["phonemes"][-1]["endFrame"]-origin
        assert render(gap, caps, profile)["audio"] == render(gap, old, profile)["audio"]
        for i in (4, 5):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
    (root / "measurements.json").write_bytes(encode(results))

if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
