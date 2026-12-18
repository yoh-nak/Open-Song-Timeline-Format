"""Repeat はな, ひら and ふわ with a shorter breath before each echo."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile
import wave

from blind_vowels import stimulus
from check_breath_variation import correlation
from check_join import rms
from check_mixed_entries import frequency
from check_palatal_flow import compare, samples
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import encode, singer

WORDS = "はなはなひらひらふわふわ"
IPA = "ha na ha na çi ɾa çi ɾa ɸɯ wa ɸɯ wa".split()
STARTS = (0, 960, 2160, 3120, 4320, 5280)


def flowers():
    song = json.loads(stimulus(72))
    song["song"]["title"] = "はな、はな、ひらひら、ふわふわ"
    song["timeline"]["tempoChanges"][0]["bpm"] = 125
    lyrics = song["lyrics"]
    lyrics["phrases"][0]["text"] = WORDS
    for unit, text, kana, phones in zip(lyrics["units"], WORDS, "ハナハナヒラヒラフワフワ", IPA, strict=True):
        unit.update(text=text, pronunciation=kana,
                    phonetics=[dict(alphabet="ipa", language="ja", symbols=list(phones))])
    for track, melody in zip(song["tracks"], ((65, 64, 69, 67, 67, 62), (57, 55, 60, 58, 58, 53)), strict=True):
        clip = track["clips"][0]
        clip["duration"] = 6240
        perf = clip["vocalPerformances"][0]
        perf["phonemeEvents"] = []
        for i, (note, phones) in enumerate(zip(clip["notes"], IPA, strict=True)):
            word, syllable = divmod(i, 2)
            at = STARTS[word]+480*syllable
            duration = 480 if not syllable or i == 11 else 260
            note.update(start=at, duration=duration, pitch=melody[2*(word//2)+syllable])
            advance = 96 if syllable else 120
            for j, symbol in enumerate(phones):
                perf["phonemeEvents"].append(dict(id=f"{note['id']}.p{j}", noteId=note["id"],
                    unitId=lyrics["units"][i]["id"], alphabet="ipa", symbol=symbol,
                    start=at if j else at-advance, duration=(duration if syllable else 384) if j else advance))
    return encode(song)


def command(name, varied):
    return singer(name)+["--bilabial", "--glide-w", "--short-rest", "--rest-dynamics",
                         "--breath-release", "--gradual-release"] + (["--phrase-air"] if varied else [])


def gap_levels(job, profile, index):
    # Keep the consonant at the same frame and give the preceding vowel a
    # separate phrase, isolating pressure recovery from the phrase envelope.
    left, right, vowel = job["phonemes"][index-1:index+2]
    start = right["startFrame"]
    origin = start-9600
    shape = dict(job["pcm"], startFrame=origin, frameCount=vowel["endFrame"]-origin)
    units = [dict(u, phraseId="prior") if u["id"] == left["unit_id"] else u for u in job["units"]]
    levels = []
    for gap in (20, 50, 100):
        phones = [dict(left, startFrame=origin, endFrame=start-gap*48), right, vowel]
        part = dict(job, units=units, phonemes=phones, pcm=shape)
        result = render(part, job["capabilities"], PROFILES[profile])
        x = samples(base64.b64decode(result["audio"]))
        assert not any(x[9600-gap*48:9600])
        levels.append(rms(x[9600:11760]))
    assert levels[0] == levels[2] and levels[1] < levels[0]
    return 20*math.log10(levels[1]/levels[0])


def verify(root):
    source = flowers()
    (root / "flowers.ostf").write_bytes(source)

    def save(label, data=source, prior=None, varied=True):
        return run(data, root / label, command("compact-wide", varied),
                   routes={"voice.lead": command("extended", varied)}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    save("before", varied=False)
    modes = save("after", prior="before")
    assert [r["mode"] for r in modes] == ["full", "full"]
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, _ = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for field in ("sourceSha256", "units", "notes", "phonemes", "pcm", "pitchCurves"):
            assert old[field] == job[field]
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        assert max(map(abs, y)) < 32767 and not job["unsupported"]
        origin = job["pcm"]["startFrame"]
        rows = {}
        for j, symbol in enumerate(("h", "ç", "ɸ")):
            first, echo = job["phonemes"][8*j:8*j+5:4]
            assert first["symbol"] == echo["symbol"] == symbol
            for k in (8*j, 8*j+4):
                event = job["phonemes"][k]
                assert event["startFrame"] == (960+STARTS[k//4]-120)*24
                assert event["endFrame"]-event["startFrame"] == 2880
                if k:
                    stop = job["phonemes"][k-1]["endFrame"]
                    assert event["startFrame"]-stop == (2400 if k%8 else 8160)
                    assert not any(y[stop-origin:event["startFrame"]-origin])
            a, b = first["startFrame"]-origin, echo["startFrame"]-origin
            correlations = [correlation(z[a:a+2160], z[b:b+2160]) for z in (x, y)]
            levels = [20*math.log10(rms(z[b:b+2160])/rms(z[a:a+2160])) for z in (x, y)]
            note = job["notes"][4*j]
            hz = 440*2**((note["midi"]-69)/12)
            errors = [abs(frequency(y, start+2880+2880, hz)-hz) for start in (a, b)]
            rows[symbol] = dict(correlation=correlations, echoDb=levels, errorsHz=errors)
            rows[symbol]["shortRestDb"] = gap_levels(job, name, 8*j+4)
            print(name, ascii(symbol), rows[symbol], flush=True)
            assert abs(levels[1]) < abs(levels[0])
            assert correlations[0] > .99 and abs(correlations[1]) < .5
            assert max(errors) < .5
            for k in (8*j+4, 8*j+5):
                start = states[k]["frame"]
                offset = start-origin
                shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
                part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
                reply = render(part, job["capabilities"], PROFILES[name])
                assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                assert reply["checkpoints"] == states[k:]
        metrics[name] = rows
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][10]["pitch"] += 2
    changed = encode(edited)
    result = save("partial", changed, "after")
    assert [r["mode"] for r in result] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    mixes = []
    for label in ("before", "after"):
        with wave.open(str(root / label / "mix.wav"), "rb") as stream:
            assert stream.getparams()[:3] == (1, 2, 48000)
            mixes.append(samples(stream.readframes(stream.getnframes())))
    assert len(mixes[0]) == len(mixes[1])
    compare(root / "duet-ab.wav", mixes)
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
