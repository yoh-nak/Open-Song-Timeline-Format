"""Check repeated /ɕ/ turbulence without changing the vowel or resume data."""
import base64
from copy import deepcopy
from itertools import combinations
import json
from pathlib import Path
import sys
import tempfile

from check_breath_variation import VARIED, correlation
from check_join import rms
from check_palatal_flow import compare, samples
from check_shi_entry import song
from check_sibilant import band_share
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def repeated(shorten=0, step=0):
    score = json.loads(song(step))
    lyrics = score["lyrics"]
    lyrics["phrases"][0]["text"] = score["song"]["title"] = "あ し し し し"
    for unit in lyrics["units"][1:]:
        unit.update(text="し", pronunciation="シ")
        unit["phonetics"][0].update(language="ja", symbols=["ɕ", "i"])
    for i, track in enumerate(score["tracks"]):
        perf = track["clips"][0]["vocalPerformances"][0]
        for n, e in enumerate(perf["phonemeEvents"][1::2]):
            width = 120 if n == 0 else 60
            if n == 3 and i == 0:
                width -= shorten
            e.update(symbol="ɕ", start=e["start"]+e["duration"]-width, duration=width)
    return encode(score)


def windows(x, starts):
    return [x[t+1020:t+1980] for t in starts]


def stats(w):
    return dict(correlation=[correlation(a, b) for a, b in combinations(w, 2)],
                highShare=[band_share(a) for a in w], rms=[rms(a) for a in w])


def check(root):
    data = repeated()
    (root / "repeat.ostf").write_bytes(data)
    results = {}
    base = VARIED+["--long-breath", "--close-support", "--fricative-sh",
                   "--fricative-level", "--friction-clock"]
    for name in ("extended", "compact-wide"):
        profile = PROFILES[name]
        cmd = [name if token == "extended" else token for token in base]

        def save(label, source=data, prior=None):
            return run(source, root / label, base, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        caps = job["capabilities"]
        old = dict(caps)
        assert old.pop("shFrictionClock")
        old["engineId"] = old["engineId"].replace("-frictionclock2", "-frictionclock")
        prior = render(job, old, profile)
        assert prior["checkpoints"] == states
        x, y = samples(base64.b64decode(prior["audio"])), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        starts = [e["frame"]-origin for e in states[1::2]]
        assert [origin+t for t in starts] == [33000, 57000, 81000, 105000]
        end = 0
        for t, vowel in zip(starts, states[2::2], strict=True):
            assert t+3000 == vowel["frame"]-origin
            assert x[end:t] == y[end:t]
            end = t+3000
        assert x[end:] == y[end:]
        a, b = stats(windows(x, starts)), stats(windows(y, starts))
        assert min(a["correlation"]) > .99 and max(map(abs, b["correlation"])) < .25
        assert all(.3 < h < .72 for h in b["highShare"])
        assert all(.65 < v/u < 1.5 for u, v in zip(a["rms"], b["rms"], strict=True))
        lower, low, _ = previous(root / name, 1)
        assert lower["pcm"]["startFrame"] == origin
        cross = [correlation(u, v) for u, v in zip(windows(y, starts), windows(samples(low), starts), strict=True)]
        print(name, a, b, cross, flush=True)
        assert max(map(abs, cross)) < .3
        control = deepcopy(job)
        for event in control["phonemes"][1::2]:
            event["symbol"] = "s"
        plain, timed = [render(control, c, profile) for c in (old, caps)]
        assert plain["engineId"] != timed["engineId"]
        assert dict(plain, engineId=caps["engineId"]) == timed
        s = stats(windows(samples(base64.b64decode(timed["audio"])), starts))
        assert min(s["highShare"]) > max(b["highShare"])+.15
        results[name] = dict(before=a, after=b, otherVoice=cross, s=s)
        for i in (5, 7, 8):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        # Moving a boundary invalidates checkpoint alignment for this voice.
        modes = save(name+"-retimed", repeated(1), name)
        assert [r["mode"] for r in modes] == ["full", "reused"]
        retimed, adjusted, _ = previous(root / (name+"-retimed"), 0)
        assert retimed["phonemes"][-2]["startFrame"] == 105050
        # The changed rest can reshape the previous vowel's release.
        safe = starts[-1]-caps["timing"]["lookaheadFrames"]
        assert safe > 0 and adjusted[:2*safe] == pcm[:2*safe]
        # Same absolute samples in the steady hiss, despite a different onset.
        t = starts[-1]+1020
        assert correlation(samples(adjusted)[t:t+960], y[t:t+960]) > .99
        edited = repeated(step=-50)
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
