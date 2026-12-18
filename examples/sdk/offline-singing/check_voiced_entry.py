"""Measure the periodic onset after rests across two singers and three registers."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_glottal_air import VARIED, repeated
from check_high_join import level
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_quick_voicing import periodicity
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def scale(step=0):
    score = json.loads(repeated())
    lyrics = score["lyrics"]
    score["song"]["title"] = lyrics["phrases"][0]["text"] = "あ い い い い"
    for unit in lyrics["units"][1:]:
        unit.update(text="い", pronunciation="イ")
        unit["phonetics"][0]["symbols"] = ["i"]
    for track in score["tracks"]:
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        perf["pitchCurves"] = []
        for i, (note, event, midi) in enumerate(zip(
                clip["notes"], perf["phonemeEvents"], (64, 69, 76, 79, 81), strict=True)):
            lead = track is score["tracks"][0]
            pitch = midi+(step if i == 4 else 0) if lead else midi-12
            note.update(start=i*480, duration=480, pitch=pitch)
            event.update(start=i*480, duration=(288 if not i else 384) if i < 4 else 480,
                         symbol="i" if i else "a")
    return encode(score)


def entry(z, midi):
    # First of four consecutive 8 ms windows, advanced in 1 ms steps.
    values = [periodicity(z, t*48, midi) for t in range(53)]
    stable = next(t for t in range(50) if min(values[t:t+4]) > .95)
    return dict(ms=stable, f0Db=level(z, 720, midi), bodyDb=db(z, 4800, 1920))


def sweep(job, profile, old):
    rows = []
    for symbol in "aiuy":
        for midi in (57, 69, 81):
            for gap in (20, 60, 100):
                part = deepcopy(job)
                left, right = part["phonemes"][1:3]
                cut = right["startFrame"]
                origin = cut-gap*48-2400
                left.update(startFrame=origin, endFrame=cut-gap*48)
                right.update(symbol=symbol, endFrame=cut+7200)
                part["notes"][2].update(midi=midi, endFrame=cut+7200)
                part.update(phonemes=[left, right], pcm=dict(job["pcm"], startFrame=origin,
                                                           frameCount=cut+7200-origin))
                x, y = [samples(base64.b64decode(render(part, caps, profile)["audio"]))[cut-origin:]
                        for caps in (old, job["capabilities"])]
                a, b = entry(x, midi), entry(y, midi)
                assert abs(a["bodyDb"]-b["bodyDb"]) < .1
                if gap == 20 or midi <= 69 or symbol in "au":
                    assert x == y
                else:
                    assert b["f0Db"] > a["f0Db"]+1
                    assert b["ms"] <= a["ms"]
                rows.append(dict(symbol=symbol, midi=midi, gapMs=gap, before=a, after=b))
    return rows


def check(root):
    data = scale()
    (root / "scale.ostf").write_bytes(data)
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
        assert old.pop("voicedEntry")
        old["engineId"] = old["engineId"].replace("-closesupport3/", "-closesupport2/")
        x = samples(base64.b64decode(render(job, old, profile)["audio"]))
        compare(root / (name+"-ab.wav"), (x, y))
        row = results[name] = dict(scale=[])
        for i, midi in enumerate((69, 76, 79, 81), 1):
            t = starts[i]
            assert not any(y[t-4800:t])
            a, b = entry(x[t:], midi), entry(y[t:], midi)
            print(name, midi, a, b, flush=True)
            if midi >= 79:
                assert b["f0Db"] > a["f0Db"]+3 and b["ms"] <= a["ms"]
            assert abs(a["bodyDb"]-b["bodyDb"]) < .05
            row["scale"].append(dict(midi=midi, before=a, after=b))
        row["sweep"] = sweep(job, profile, old)
        for i in (3, 4):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        edited = scale(1)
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
