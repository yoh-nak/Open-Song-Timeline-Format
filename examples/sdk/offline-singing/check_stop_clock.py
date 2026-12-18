"""Compare closure, burst and hiss in repeated ぱ, た and か after rests."""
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
from check_sh_clock import repeated
from check_alveolar_t import high_share
from check_voice_choices import encode
from continuous import K_RELEASE, P_RELEASE, PROFILES, T_RELEASE, render
from negotiate import run
from reuse import previous


SPANS = {"p": P_RELEASE, "t": T_RELEASE, "k": K_RELEASE}


def song(step=0):
    score = json.loads(repeated(step=step))
    lyrics = score["lyrics"]
    lyrics["phrases"][0]["text"] = score["song"]["title"] = "あ ぱ た か ぱ"
    for i, (text, reading, symbol) in enumerate(zip("ぱたかぱ", "パタカパ", "ptkp", strict=True), 1):
        unit = lyrics["units"][i]
        unit.update(text=text, pronunciation=reading)
        unit["phonetics"][0]["symbols"] = [symbol, "a"]
        for track in score["tracks"]:
            events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
            events[2*i-1]["symbol"], events[2*i]["symbol"] = symbol, "a"
    return encode(score)


def compare_gates(x, y, starts, symbols):
    end = 0
    for t, symbol in zip(starts, symbols, strict=True):
        release = t+3000-min(1500, SPANS[symbol])
        assert x[end:release] == y[end:release] and not any(y[t:release])
        end = t+3000
        assert x[end-1] == y[end-1]
    assert x[end:] == y[end:]


def metrics(x, starts, span):
    def windows(offset, width):
        return [x[t+3000-offset:t+3000-offset+width] for t in starts]

    def stats(w):
        return dict(correlation=[correlation(a, b) for a, b in combinations(w, 2)],
                    rms=[rms(v) for v in w])

    return dict(burst=stats(windows(span, 192)), air=stats(windows(384, 384)),
                highShare=[high_share(v) for v in windows(span, 240)])


def probes(job, profile, old, starts):
    rows = {}
    part = deepcopy(job)
    part["pitchCurves"] = []
    for note in part["notes"]:
        note["midi"] = 69
    for symbol, duration in SPANS.items():
        for e in part["phonemes"][1::2]:
            e["symbol"] = symbol
        pair = [samples(base64.b64decode(render(part, caps, profile)["audio"]))
                for caps in (old, job["capabilities"])]
        compare_gates(*pair, starts, symbol*4)
        a, b = [metrics(z, starts, min(duration, 1500)) for z in pair]
        for stage in ("burst", "air"):
            assert min(a[stage]["correlation"]) > .99
            assert max(map(abs, b[stage]["correlation"])) < .8
            ratios = [v/u for u, v in zip(a[stage]["rms"], b[stage]["rms"], strict=True)]
            print(symbol, stage, max(map(abs, b[stage]["correlation"])), ratios, flush=True)
            assert min(ratios) > .8 and max(ratios) < 1.25
        rows[symbol] = dict(before=a, after=b)
    assert max(rows["p"]["after"]["highShare"]) < min(rows["t"]["after"]["highShare"])
    return rows


def short_gates(job, profile, old):
    for i in (1, 3, 5):
        part = deepcopy(job)
        lead, vowel = part["phonemes"][i:i+2]
        part.update(phonemes=[lead, vowel], pitchCurves=[])
        cut = vowel["startFrame"]
        vowel.update(endFrame=cut+4800)
        for width in (1, 4, 24, 48, 96, 192, 480, 960, 3000):
            lead.update(startFrame=cut-width)
            part["pcm"].update(startFrame=cut-width, frameCount=width+4800)
            x, y = [samples(base64.b64decode(render(part, caps, profile)["audio"]))
                    for caps in (old, job["capabilities"])]
            assert x[width-1:] == y[width-1:]


def check(root):
    data = song()
    (root / "repeat.ostf").write_bytes(data)
    results = {}
    base = VARIED+["--bilabial-p", "--alveolar-t", "--velar-k", "--friction-clock"]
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
        assert old.pop("stopClock")
        old["engineId"] = old["engineId"].replace("-stopclock", "")
        prior = render(job, old, profile)
        assert prior["checkpoints"] == states
        x, y = samples(base64.b64decode(prior["audio"])), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        starts = [e["frame"]-origin for e in states[1::2]]
        assert [origin+t for t in starts] == [33000, 57000, 81000, 105000]
        assert all(v["frame"]-origin == t+3000 for v, t in zip(states[2::2], starts, strict=True))
        compare_gates(x, y, starts, "ptkp")
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        results[name] = probes(job, profile, old, starts)
        short_gates(job, profile, old)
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
