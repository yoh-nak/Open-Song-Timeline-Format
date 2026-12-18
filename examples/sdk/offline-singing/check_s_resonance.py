"""Measure high /si/ attacks as harmonics cross the second formant."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_breath_variation import VARIED
from check_high_join import level
from check_long_breath import db
from check_palatal_flow import compare, samples
from check_s_entry import phrase, register
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


BENDS = ((78, 100), (79, -100), (85, -100), (80, 100))


def bent(step=0):
    score = json.loads(phrase())
    clip = score["tracks"][0]["clips"][0]
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    for i, (note, (midi, cents)) in enumerate(zip(clip["notes"][1:], BENDS, strict=True)):
        note["pitch"] = midi
        start = note["start"]
        end = cents+(step if i == 3 else 0)
        curves.append(dict(id=f"rise.fall.{i}", targetNoteId=note["id"], unit="cents",
                           interpolation="linear", points=[dict(at=start, value=0),
                                                           dict(at=start+32, value=end)]))
    return encode(score)


def estimate(x, t, midi, cents, width):
    # Compare the windowed PCM to a linear cents sweep shifted in pitch.
    start = width//4
    window = [v*(1-math.cos(math.tau*i/(width-start-1))) for i, v in enumerate(x[t+start:t+width])]
    phase = 0.
    angles = []
    for i in range(width):
        phase += math.tau*440*2**((midi-69+cents*i/width/100)/12)/48000
        if i >= start:
            angles.append(phase)
    def energy(offset):
        k = 2**(offset/1200)
        return abs(sum(v*complex(math.cos(p*k), math.sin(p*k)) for v,p in zip(window, angles)))
    return max(range(-100, 101), key=energy)


def measure(x, t, midi, cents, width):
    target = midi+cents/100
    peak = max(range(-30, 31), key=lambda c: level(x, t+4800, target+c/100))
    return dict(bendOffsetCents=estimate(x, t, midi, cents, width),
                attackDb=db(x, t+480, 480)-db(x, t+4800, 1920), pitchErrorCents=peak,
                boundaryStep=abs(x[t]-x[t-1]))


def check(root):
    data = bent()
    (root / "bend.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        profile = PROFILES[name]
        cmd = [name if token == "extended" else token for token in VARIED]+["--long-breath", "--close-support"]

        def save(label, source=data, prior=None):
            return run(source, root / label, VARIED, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)

        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        caps = job["capabilities"]
        old = dict(caps)
        assert old.pop("sResonance")
        old["engineId"] = old["engineId"].replace("-sentry2/", "-sentry/")
        x = samples(base64.b64decode(render(job, old, profile)["audio"]))
        y = samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        row = results[name] = dict(bends=[])
        for i, (midi, cents) in enumerate(BENDS, 1):
            left, start = [s["frame"] for s in states[2*i-1:2*i+1]]
            assert start == (36000, 60000, 84000, 108000)[i-1]
            assert start-left == (1200 if i == 1 else 3000)
            t = start-origin
            assert x[left-origin:t] == y[left-origin:t] and any(y[left-origin:t])
            curve = next(c for c in job["pitchCurves"] if c["targetNoteId"] == job["notes"][i]["id"])
            first, last = curve["points"]
            assert first["frame"] == start and first["value"] == 0 and last["value"] == cents
            width = last["frame"]-start
            assert width == 1600
            a, b = [measure(z, t, midi, cents, width) for z in (x, y)]
            print(name, midi, a, b, flush=True)
            assert abs(b["bendOffsetCents"]-a["bendOffsetCents"]) <= 2
            assert abs(b["pitchErrorCents"]) <= 5 and b["boundaryStep"] < 10
            row["bends"].append(dict(midi=midi, cents=cents, before=a, after=b))
        assert x != y
        flat = dict(job, pitchCurves=[])
        row["register"] = register(flat, profile, old)
        for i in (6, 8):
            start = states[i]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, caps, profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
        edited = bent(-50)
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
