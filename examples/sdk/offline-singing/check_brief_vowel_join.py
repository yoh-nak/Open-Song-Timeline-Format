"""Check both sides of a brief i to y transition and the old 100 ms switch."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_high_join import level
from check_mixed_curve import SUPPORT
from check_palatal_flow import compare, samples
from check_plain_vowel import phrase
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def song(step=0):
    score = json.loads(phrase(step))
    score["timeline"]["tempoChanges"][1]["bpm"] = 100
    for track in score["tracks"]:
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        for note, event, start, length in zip(clip["notes"][2:], events[-3:],
                                              (1920, 2040, 2160), (120, 120, 960), strict=True):
            note.update(start=start, duration=length)
            event.update(start=start, duration=length)
    return encode(score)


def probe(job, profile, caps, a, b, midi=79):
    part = deepcopy(job)
    left, right = part["phonemes"][4:6]
    edge = right["startFrame"]
    left["startFrame"], right["endFrame"] = edge-a, edge+b
    # The renderer probe extends or trims both gates without changing pitch.
    part["notes"][2]["startFrame"] = edge-a
    part["notes"][3]["endFrame"] = edge+b
    part["phonemes"] = [left, right]
    part["pcm"].update(startFrame=edge-a, frameCount=a+b)
    reply = render(part, caps, profile)
    return level(samples(base64.b64decode(reply["audio"])), a, midi)


def check(root):
    data = song()
    (root / "brief.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        cmd = BASE+[name]+OPTIONS+SUPPORT+["--short-close-support"]
        def save(label, source=data, prior=None):
            return run(source, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        assert [p["endFrame"]-p["startFrame"] for p in job["phonemes"][4:6]] == [3600, 3600]
        profile = PROFILES[name]
        caps = job["capabilities"]
        old = deepcopy(caps)
        assert old.pop("shortHandoff")
        old["engineId"] = old["engineId"].replace("-shortclose2/", "-shortclose/")
        raw = base64.b64decode(render(job, old, profile)["audio"])
        origin = job["pcm"]["startFrame"]
        edge = states[5]["frame"]
        cut = edge-origin
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        values = [level(z, cut, 79) for z in (x, y)]
        print(name, edge, values, flush=True)
        assert values[1] > values[0]+8
        assert x[:cut-3600] == y[:cut-3600]
        result = results[name] = dict(frame=edge, db=values)
        for side in ("left", "right"):
            def at(settings, width):
                pair = (width, 6000) if side == "left" else (6000, width)
                return probe(job, profile, settings, *pair)
            before = [at(old, w) for w in (4799, 4800)]
            after = [at(caps, w) for w in (4799, 4800)]
            print(name, side, before, after, flush=True)
            assert before[1]-before[0] > 10
            assert abs(after[1]-after[0]) < .05
            assert before[1] == after[1]
            for w in (1920, 3000, 4080):
                assert abs(at(caps, w+1)-at(caps, w)) < .15
            assert at(caps, 1920) == at(old, 1920)
            result[side] = dict(before=before, after=after)
        for i in (4, 5, 6):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        marked = dict(caps, reattackEvents=[job["phonemes"][5]["id"]])
        assert render(job, marked, profile)["audio"] == render(job, dict(marked, shortHandoff=False), profile)["audio"]
        edited = song(1)
        modes = save(name+"-partial", edited, name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        updated = previous(root / (name+"-partial"), 0)
        assert updated == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
        assert updated[1] == base64.b64decode(render(updated[0], old, profile)["audio"])
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
