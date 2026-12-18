"""Compare closure, burst and hiss in repeated ち and つ after rests."""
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
from check_sh_clock import repeated, stats
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def song(step=0):
    score = json.loads(repeated(step=step))
    lyrics = score["lyrics"]
    lyrics["phrases"][0]["text"] = score["song"]["title"] = "あ ち ち つ つ"
    for i, unit in enumerate(lyrics["units"][1:], 1):
        text, reading, phones = ("ち", "チ", ["t͡ɕ", "i"]) if i <= 2 else ("つ", "ツ", ["t͡s", "ɯ"])
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = phones
        for track in score["tracks"]:
            events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
            events[2*i-1]["symbol"], events[2*i]["symbol"] = phones
    return encode(score)


def windows(x, starts, offset, width):
    return [x[t+offset:t+offset+width] for t in starts]


def metrics(x, starts):
    burst = windows(x, starts, 1000, 192)
    return dict(burst=[correlation(a, b) for a, b in combinations(burst, 2)],
                burstRms=[rms(a) for a in burst], hiss=stats(windows(x, starts, 1500, 960)))


def compare_gates(x, y, starts):
    end = 0
    for t in starts:
        assert x[end:t+1000] == y[end:t+1000]
        assert not any(y[t:t+1000])
        end = t+3000
    assert x[end:] == y[end:]


def preroll(job, profile, old):
    for i in (1, 5):
        def probe(width, caps):
            part = deepcopy(job)
            lead, vowel = part["phonemes"][i:i+2]
            lead.update(startFrame=-width, endFrame=0)
            vowel.update(startFrame=0, endFrame=7200)
            part.update(pitchCurves=[], phonemes=[lead, vowel],
                        pcm=dict(part["pcm"], startFrame=-width, frameCount=width+7200))
            part["notes"][(i+1)//2].update(startFrame=0, endFrame=7200)
            return samples(base64.b64decode(render(part, caps, profile)["audio"]))

        caps = job["capabilities"]
        for width in (1, 48, 479, 1200, 6000):
            x, y = probe(width, old), probe(width, caps)
            closure = width-min(3648, max(1, width*2//3))
            assert x[:closure] == y[:closure] and x[width:] == y[width:]
        # Both releases are capped at 76 ms and start at frame -3648.
        a, b = probe(5999, caps), probe(6000, caps)
        assert correlation(a[3200:4160], b[3201:4161]) > .999


def check(root):
    data = song()
    (root / "repeat.ostf").write_bytes(data)
    results = {}
    base = VARIED+["--affricate-ts", "--affricate-tch", "--friction-clock"]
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
        assert old.pop("affricateClock")
        old["engineId"] = old["engineId"].replace("-affclock", "")
        preroll(job, profile, old)
        prior = render(job, old, profile)
        assert prior["checkpoints"] == states
        x, y = samples(base64.b64decode(prior["audio"])), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        starts = [e["frame"]-origin for e in states[1::2]]
        assert [origin+t for t in starts] == [33000, 57000, 81000, 105000]
        assert all(v["frame"]-origin == t+3000 for v, t in zip(states[2::2], starts, strict=True))
        compare_gates(x, y, starts)
        lower, low, _ = previous(root / name, 1)
        assert lower["pcm"]["startFrame"] == origin
        cross = [correlation(a, b) for a, b in zip(windows(y, starts, 1500, 960),
                                                    windows(samples(low), starts, 1500, 960), strict=True)]
        assert max(map(abs, cross)) < .3
        row = results[name] = dict(otherVoice=cross)
        for symbol, vowel in (("t͡ɕ", "i"), ("t͡s", "ɯ")):
            part = deepcopy(job)
            for c, v in zip(part["phonemes"][1::2], part["phonemes"][2::2], strict=True):
                c["symbol"], v["symbol"] = symbol, vowel
            pair = [samples(base64.b64decode(render(part, config, profile)["audio"]))
                    for config in (old, caps)]
            compare_gates(*pair, starts)
            a, b = [metrics(z, starts) for z in pair]
            assert min(a["burst"]) > .99 and min(a["hiss"]["correlation"]) > .99
            assert max(map(abs, b["burst"])) < .5 and max(map(abs, b["hiss"]["correlation"])) < .25
            for before, after in ((a["burstRms"], b["burstRms"]), (a["hiss"]["rms"], b["hiss"]["rms"])):
                assert all(.65 < v/u < 1.5 for u, v in zip(before, after, strict=True))
            row[symbol] = dict(before=a, after=b)
            print(name, ascii(symbol), b["burst"], b["hiss"]["correlation"], flush=True)
        assert min(row["t͡s"]["after"]["hiss"]["highShare"]) > max(
            row["t͡ɕ"]["after"]["hiss"]["highShare"])+.15
        for i in (3, 6, 7, 8):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        edited = song(-50)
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
