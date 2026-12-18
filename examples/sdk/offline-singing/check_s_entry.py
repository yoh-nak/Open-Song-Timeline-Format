"""Check /s/ pre-roll and the first cycles of high vowels in a bilingual scale."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_breath_variation import VARIED
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_voiced_entry import entry, scale
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def phrase(step=0):
    score = json.loads(scale(step))
    lyrics = score["lyrics"]
    score["song"]["title"] = lyrics["phrases"][0]["text"] = "あ sí sí sí sí"
    for unit in lyrics["units"][1:]:
        unit.update(text="sí", pronunciation="si")
        unit["phonetics"][0].update(language="es", symbols=["s", "i"])
    for track in score["tracks"]:
        events = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
        for i in range(4, 0, -1):
            vowel = events[i]
            width = 48 if i == 1 else 60
            events.insert(i, dict(vowel, id="s."+vowel["id"], symbol="s",
                                  start=vowel["start"]-width, duration=width))
    return encode(score)


def sweep(job, profile, old):
    rows = []
    for symbol in "aiuy":
        for midi in (57, 69, 81):
            for width in (8, 24, 60):
                part = deepcopy(job)
                left, right = part["phonemes"][3:5]
                cut = right["startFrame"]
                origin = cut-width*48
                left.update(startFrame=origin, endFrame=cut)
                right.update(symbol=symbol, endFrame=cut+7200)
                part["notes"][2].update(midi=midi, endFrame=cut+7200)
                part.update(phonemes=[left, right], pcm=dict(job["pcm"], startFrame=origin,
                                                           frameCount=cut+7200-origin))
                x, y = [samples(base64.b64decode(render(part, caps, profile)["audio"]))
                        for caps in (old, job["capabilities"])]
                assert x[:cut-origin] == y[:cut-origin]
                a, b = entry(x[cut-origin:], midi), entry(y[cut-origin:], midi)
                assert abs(a["bodyDb"]-b["bodyDb"]) < .1
                if midi <= 69 or symbol in "au":
                    assert x == y
                else:
                    assert b["f0Db"] > a["f0Db"]
                    assert b["ms"] <= a["ms"]
                rows.append(dict(symbol=symbol, midi=midi, sMs=width, before=a, after=b))
    return rows


def register(job, profile, old):
    # Keep 100–140 ms clear of the phrase ending.
    rows = []
    for midi in range(72, 87):
        part = deepcopy(job)
        left, right = part["phonemes"][3:5]
        cut = right["startFrame"]
        origin = cut-2400
        left.update(startFrame=origin, endFrame=cut)
        right.update(endFrame=cut+14400)
        part["notes"][2].update(midi=midi, endFrame=cut+14400)
        part.update(phonemes=[left, right], pcm=dict(job["pcm"], startFrame=origin, frameCount=16800))
        def contrast(caps):
            y = samples(base64.b64decode(render(part, caps, profile)["audio"]))[2400:]
            return db(y, 480, 480)-db(y, 4800, 1920)
        a, b = contrast(old), contrast(job["capabilities"])
        assert b < 2
        rows.append(dict(midi=midi, beforeDb=a, afterDb=b))
    assert sum(abs(r["afterDb"]) for r in rows) < sum(abs(r["beforeDb"]) for r in rows)
    return rows


def check(root):
    data = phrase()
    (root / "si.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        cmd = [name if token == "extended" else token for token in VARIED]+["--long-breath", "--close-support"]
        def save(label, source=data, prior=None):
            return run(source, root / label, VARIED, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)
        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        caps = job["capabilities"]
        profile = PROFILES[name]
        origin = job["pcm"]["startFrame"]
        starts = [s["frame"]-origin for s in states]
        y = samples(pcm)
        old = dict(caps)
        assert old.pop("sEntry")
        assert old.pop("sResonance")
        old["engineId"] = old["engineId"].replace("-sentry2/", "/")
        x = samples(base64.b64decode(render(job, old, profile)["audio"]))
        compare(root / (name+"-ab.wav"), (x, y))
        row = results[name] = dict(scale=[])
        for i, midi in enumerate((69, 76, 79, 81), 1):
            left, t = starts[2*i-1:2*i+1]
            assert t-left == (1200 if i == 1 else 3000)
            assert x[left:t] == y[left:t] and any(y[left:t])
            a, b = entry(x[t:], midi), entry(y[t:], midi)
            for metrics, audio in ((a, x), (b, y)):
                metrics["second10Db"] = db(audio, t+480, 480)
            print(name, midi, a, b, flush=True)
            if midi >= 79:
                assert b["f0Db"] > a["f0Db"]+1 and b["ms"] <= a["ms"]
            assert b["second10Db"]-b["bodyDb"] < 2
            assert abs(a["bodyDb"]-b["bodyDb"]) < .05
            row["scale"].append(dict(midi=midi, before=a, after=b))
        row["sweep"] = sweep(job, profile, old)
        row["register"] = register(job, profile, old)
        for i in (6, 7, 8):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        edited = phrase(1)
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
