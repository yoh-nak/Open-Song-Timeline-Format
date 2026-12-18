"""Compare one high held i against a three-note rendering across a tempo change."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_legato import matched
from check_mapping import COMPACT, EXTENDED
from check_melisma import SOURCE, POLICY
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

BASE = ["--glottal", "--legato", "--nasal-m", "--high-vowels"]
JOIN = BASE + ["--high-join"]


def score(pitches=(79, 79, 79), single=False):
    song = json.loads(SOURCE)
    song["song"]["title"] = song["lyrics"]["phrases"][0]["text"] = "み"
    unit = song["lyrics"]["units"][0]
    unit.update(text="み", pronunciation="ミ")
    unit["phonetics"][0]["symbols"] = ["m", "i"]
    unit["phonetics"] = unit["phonetics"][:1]
    clip = song["tracks"][0]["clips"][0]
    for note, midi in zip(clip["notes"], pitches, strict=True):
        note["pitch"] = midi
    perf = clip["vocalPerformances"][0]
    del perf["pitchCurves"]
    for track in song["tracks"]:
        for p in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            p["symbol"] = "m" if p["symbol"] == "s" else "i"
    if single:
        clip["notes"] = [dict(clip["notes"][0], duration=2880)]
        perf["noteIds"] = ["lead.0"]
        events = perf["phonemeEvents"]
        perf["phonemeEvents"] = [events[0], dict(events[1], duration=2880)]
        song["lyrics"]["alignments"][0]["noteIds"] = ["lead.0"]
    return encode(song)


def level(x, center, midi=79):
    step = math.tau*440*2**((midi-69)/12)/48000
    window = x[center-480:center+480]
    value = sum(v*(1-math.cos(math.tau*i/959))*complex(math.cos(step*i), math.sin(step*i))
                for i, v in enumerate(window))
    return 20*math.log10(2*abs(value)/(960*32768))


def verify(root):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    mapping = encode(policy)
    (root / "mi.json").write_bytes(mapping)
    (root / "split.ostf").write_bytes(score())
    (root / "single.ostf").write_bytes(score(single=True))
    results = {}
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        def save(label, data, flags=JOIN, prior=None, single=False):
            return run(data, root / label, EXTENDED+BASE, routes={"voice.lead": cmd+flags},
                       strict=True, mix=True, ipa_choices=None if single else mapping,
                       reuse=root / prior if prior else None)

        control = name+"-control"
        save(control, score(), BASE)
        save(name, score(), prior=control)
        save(name+"-single", score(single=True), single=True)
        old, new = matched(root, (control, name)).values()
        job, pcm, states = previous(root / name, 0)
        assert pcm == previous(root / (name+"-single"), 0)[1]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        results[name] = []
        for i, boundary in enumerate((60000, 108000), 2):
            split = boundary-origin
            before, after = level(old, split), level(new, split)
            print(name, boundary, before, after, flush=True)
            assert after-before > 12
            results[name].append([before, after])
            shape = dict(job["pcm"], startFrame=boundary, frameCount=job["pcm"]["frameCount"]-split)
            answer = render(dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:]),
                            job["capabilities"], PROFILES[name])
            assert base64.b64decode(answer["audio"]) == pcm[2*split:]
            assert answer["checkpoints"] == states[i:]
        # Renderer-only controls. In each case both joins must remain separate.
        reference = previous(root / control, 0)[1]
        separate = [dict(p, unit_id=str(i)) for i, p in enumerate(job["phonemes"])]
        curve = dict(id="fixed", targetNoteId="lead.1", interpolation="step",
                     points=[dict(frame=60000, value=0)])
        for guarded, caps in (
                (dict(job, phonemes=separate), job["capabilities"]),
                (dict(job, pitchCurves=[curve]), job["capabilities"]),
                (job, dict(job["capabilities"], reattackEvents=["held.1", "held.2"]))):
            reply = render(guarded, caps, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == reference
        moving = score((75, 79, 75))
        (root / "moving.ostf").write_bytes(moving)
        save(name+"-moving", moving)
        save(name+"-step", moving, BASE)
        step, connected = matched(root, (name+"-step", name+"-moving")).values()
        results[name+"-moving"] = []
        for boundary, midi in ((60000, 79), (108000, 75)):
            before, after = (level(x, boundary-origin, midi) for x in (step, connected))
            assert after-before > 5
            results[name+"-moving"].append([before, after])
            print(name, "moving", boundary, before, after, flush=True)
        edited = score((75, 79, 77))
        modes = save(name+"-partial", edited, prior=name+"-moving")
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    print("One versus three notes, two resumes, unchanged harmony and partial mix verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
