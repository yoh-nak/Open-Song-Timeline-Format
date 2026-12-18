"""Measure both directions of the sung u i u slide, including the middle restart."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from check_brief_vowel_join import song
from check_high_join import level
from check_join import rms
from check_mixed_curve import SUPPORT
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def phrase(step=0):
    score = json.loads(song())
    lyrics = score["lyrics"]
    lyrics["phrases"][0]["text"] = "す ah su い ou"
    for unit, text, reading, lang, phones in zip(
            lyrics["units"][2:], ("su", "い", "ou"), ("su", "イ", "ou"),
            ("es", "ja", "fr"), ("su", "i", "u"), strict=True):
        unit.update(text=text, pronunciation=reading,
                    phonetics=[dict(alphabet="ipa", language=lang, symbols=list(phones))])
    for track in score["tracks"]:
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        for note, event, start, symbol, midi in zip(clip["notes"][2:], events[-3:],
                (1920, 2240, 2560), "uiu", (81, 79+step, 81), strict=True):
            note.update(start=start, duration=320)
            if track is score["tracks"][0]:
                note["pitch"] = midi
            event.update(start=start, duration=320, symbol=symbol)
    return encode(score)


def measure(x, y, cut, a, b):
    # Peak of the local Hann spectrum in a +/- 80 cent band around the slide.
    result = []
    for ms in (-70, -24, 0, 30, 70):
        center = cut+48*ms
        target = 100*(a if ms < -24 else (a+b)//2 if ms == -24 else b)
        def peak(data):
            return max((level(data, center, c/100), c) for c in range(target-80, target+81, 2))
        before, after = peak(x), peak(y)
        print(ms, target, before, after, flush=True)
        assert abs(after[1]-target) <= 35
        levels = [20*math.log10(rms(z[center-240:center+240])/32768) for z in (x, y)]
        if ms == 0:
            if a > b:
                assert after[0] > before[0]+10
                assert levels[1] > levels[0]+3
            else:
                # The rounded vowel already has a strong fundamental at A5.
                assert abs(after[0]-before[0]) < 1
                assert abs(levels[1]-levels[0]) < 1
        result.append(dict(ms=ms, targetCents=target, before=before, after=after, rmsDb=levels))
    return result


def long_result(job, profile, old, x, y, cuts):
    return [measure(x, y, cut, a, b) for cut, a, b in zip(cuts, (81, 79), (79, 81), strict=True)]


def check(root, source_phrase=phrase, analyze=long_result, baseline="slide"):
    data = source_phrase()
    (root / "slide.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        cmd = BASE+[name]+OPTIONS+SUPPORT+["--vowel-blend", "--syllable-slide"]
        def save(label, source=data, prior=None):
            return run(source, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        assert [p["symbol"] for p in job["phonemes"][4:]] == list("uiu")
        caps = job["capabilities"]
        profile = PROFILES[name]
        old = deepcopy(caps)
        if baseline == "slide":
            assert old.pop("slideHandoff")
        assert old.pop("briefSlide")
        assert old.pop("gradedCloseBlend")
        old["engineId"] = old["engineId"].replace("-slide3", "-"+baseline)
        raw = base64.b64decode(render(job, old, profile)["audio"])
        x, y = samples(raw), samples(pcm)
        assert max(map(abs, y)) < 32767
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        assert x[:states[4]["frame"]-origin] == y[:states[4]["frame"]-origin]
        cuts = [states[i]["frame"]-origin for i in (5, 6)]
        results[name] = analyze(job, profile, old, x, y, cuts)
        for i in (4, 5, 6):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        for opt in (dict(syllableSlide=False), dict(reattackEvents=[p["id"] for p in job["phonemes"][5:]])):
            assert render(job, dict(caps, **opt), profile)["audio"] == render(job, dict(old, **opt), profile)["audio"]
        edited = source_phrase(1)
        modes = save(name+"-partial", edited, name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
