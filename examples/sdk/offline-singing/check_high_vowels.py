"""Measure the fundamental and harmonics on two high-register vocal renders."""
import base64
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_legato import matched
from check_mapping import COMPACT, EXTENDED
from check_vibrato_level import FLAGS, levels, phrase, pitch_cents
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

BASE = FLAGS + ["--vibrato-level"]
HIGH = BASE + ["--high-vowels"]


def harmonics(samples, start, midi):
    # An 80 ms Hann window after the attack and before delayed vibrato.
    x = samples[start+7200:start+11040]
    window = [v*(1-math.cos(math.tau*i/3839)) for i, v in enumerate(x)]
    f0 = 440*2**((midi-69)/12)
    def amplitude(k):
        step = math.tau*k*f0/48000
        value = sum(v*complex(math.cos(step*i), math.sin(step*i)) for i, v in enumerate(window))
        return 20*math.log10(2*abs(value)/(3840*32768))
    return [amplitude(k) for k in range(1, 7)]


def isolated(job, name, symbol):
    # A renderer-only stimulus with the same gate, note, and initial state.
    event = dict(job["phonemes"][6], symbol=symbol)
    start = event["startFrame"]
    shape = dict(job["pcm"], startFrame=start, frameCount=event["endFrame"]-start)
    request = dict(job, pcm=shape, phonemes=[event])
    return base64.b64decode(render(request, job["capabilities"], PROFILES[name])["audio"])


def verify(root):
    source = encode(phrase())
    (root / "kimi.ostf").write_bytes(source)
    results = {}
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        control = name+"-control"
        run(source, root / control, EXTENDED+BASE, routes={"voice.lead": cmd+BASE},
            strict=True, mix=True)
        modes = run(source, root / name, EXTENDED+BASE, routes={"voice.lead": cmd+HIGH},
            strict=True, mix=True, reuse=root / control)
        samples, adjusted = matched(root, (control, name)).values()
        assert [r["mode"] for r in modes] == ["full", "reused"]
        job, pcm, states = previous(root / name, 0)
        old, _, prior_states = previous(root / control, 0)
        assert states[:5] == prior_states[:5]
        for key in ("sourceSha256", "phonemes", "notes", "pitchCurves", "pcm", "tempos"):
            assert job[key] == old[key]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        assert samples[:108000-origin] == adjusted[:108000-origin]
        notes = {n["id"]: n["midi"] for n in job["notes"]}
        results[name] = {}
        for p in job["phonemes"]:
            if p["symbol"] in ("e", "i") and p["startFrame"] >= 60000:
                x = levels(samples, p["startFrame"]-job["pcm"]["startFrame"])
                y = levels(adjusted, p["startFrame"]-job["pcm"]["startFrame"])
                midi = notes[p["resolvedNoteId"]]
                start = p["startFrame"]-origin
                before, after = (pitch_cents(s, start, midi) for s in (samples, adjusted))
                delta = max(abs(a-b) for a, b in zip(before, after, strict=True))
                raw, balanced = max(x)-min(x), max(y)-min(y)
                a, b = (harmonics(s, start, midi) for s in (samples, adjusted))
                print(name, midi, [round(v, 1) for v in a], [round(v, 1) for v in b],
                      round(delta, 3), round(balanced, 2), flush=True)
                assert delta < .5 and min(after) < -16 and max(after) > 16
                if midi in (75, 79):
                    assert b[0] > a[0]+4 and max(b[1:]) > max(a[1:])-3
                    assert abs(max(b[1:])-b[0]) < 8 and balanced < raw
                results[name][str(midi)] = dict(controlDbfs=a, highDbfs=b, maxPitchDelta=delta,
                                                controlRange=raw, highRange=balanced)
        for symbol in "aiueo":
            original, changed = (isolated(j, name, symbol) for j in (old, job))
            if symbol == "i":
                h = harmonics(struct.unpack_from("<42000h", changed), 0, 79)
                assert abs(h[2]-h[0]) < 4
            else:
                assert original == changed
        event = job["phonemes"][6]
        split = event["startFrame"]-origin
        shape = dict(job["pcm"], startFrame=event["startFrame"], frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[6], pcm=shape, phonemes=job["phonemes"][6:])
        answer = render(suffix, job["capabilities"], PROFILES[name])
        assert base64.b64decode(answer["audio"]) == pcm[2*split:]
        assert answer["checkpoints"] == states[6:]
    (root / "measurements.json").write_bytes(encode(results))
    score = phrase()
    score["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 1
    edited = encode(score)
    routes = {"voice.lead": EXTENDED+HIGH}
    modes = run(edited, root / "partial", EXTENDED+BASE, routes=routes,
                strict=True, mix=True, reuse=root / "extended")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    run(edited, root / "fresh", EXTENDED+BASE, routes=routes, strict=True, mix=True)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    print("Verified low notes, harmony, resumes and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
