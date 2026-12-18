"""Check one swell and one phrase ending across a split sustained vowel."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile

from check_high_join import score
from check_join import rms
from check_legato import matched
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_vibrato_join import CONNECTED as VIBRATO, single
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

BASE = VIBRATO + ["--phrase-dynamics", "--soft-ending"]
CONNECTED = BASE + ["--phrase-join"]


def level(x, split):
    return 20*math.log10(rms(x[split-960:split+960])/32768)


def short_ending(job, baseline, vowels):
    # The final 200 ms gate is shorter than the 260 ms breath release.
    for length in (28800, 72000, 72001, 144000):
        edges = [24000, 33600, 24000+length-9600, 24000+length]
        notes = [dict(n, startFrame=a, endFrame=b) for n, a, b in
                 zip(job["notes"], edges[:-1], edges[1:], strict=True)]
        phones = [dict(p, startFrame=n["startFrame"], endFrame=n["endFrame"])
                  for p, n in zip(job["phonemes"][1:], notes, strict=True)]
        shape = dict(job["pcm"], startFrame=24000, frameCount=length)
        split = dict(job, pcm=shape, notes=notes, phonemes=phones)
        held = dict(split, notes=[dict(notes[0], endFrame=edges[-1])],
                    phonemes=[dict(phones[0], endFrame=edges[-1])])
        combined = render(split, job["capabilities"], vowels)
        assert combined["audio"] == render(held, job["capabilities"], vowels)["audio"]
        assert combined["audio"] != render(split, baseline, vowels)["audio"]
        suffix = dict(split, pcm=dict(shape, startFrame=edges[1], frameCount=length-9600),
                      phonemes=phones[1:], resume=combined["checkpoints"][1])
        resumed = render(suffix, job["capabilities"], vowels)
        assert base64.b64decode(resumed["audio"]) == base64.b64decode(combined["audio"])[19200:]


def verify(root):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    mapping = encode(policy)
    (root / "mi.json").write_bytes(mapping)
    (root / "split.ostf").write_bytes(score())
    (root / "single.ostf").write_bytes(single())
    results = {}
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        def save(label, data, flags=CONNECTED, prior=None, one=False):
            return run(data, root / label, EXTENDED+BASE, routes={"voice.lead": cmd+flags},
                       strict=True, mix=True, ipa_choices=None if one else mapping,
                       reuse=root / prior if prior else None)

        control = name+"-control"
        save(control, score(), BASE)
        save(name, score(), prior=control)
        save(name+"-single", single(), one=True)
        old, new = matched(root, (control, name)).values()
        job, pcm, states = previous(root / name, 0)
        assert pcm == previous(root / (name+"-single"), 0)[1]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        assert old[:24000-origin] == new[:24000-origin]
        assert old[-480:] == new[-480:]
        results[name] = []
        for i, boundary in enumerate((60000, 108000), 2):
            split = boundary-origin
            before, after = level(old, split), level(new, split)
            print(name, boundary, before, after, flush=True)
            assert 1 < after-before < 1.5
            results[name].append([before, after])
            shape = dict(job["pcm"], startFrame=boundary, frameCount=job["pcm"]["frameCount"]-split)
            answer = render(dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:]),
                            job["capabilities"], PROFILES[name])
            assert base64.b64decode(answer["audio"]) == pcm[2*split:]
            assert answer["checkpoints"] == states[i:]
        # Renderer-only controls. In each case both joins must remain separate.
        baseline = previous(root / control, 0)[0]["capabilities"]
        short_ending(job, baseline, PROFILES[name])
        separate = [dict(p, unit_id=str(i)) for i, p in enumerate(job["phonemes"])]
        curve = dict(id="fixed", targetNoteId="lead.1", interpolation="step",
                     points=[dict(frame=60000, value=0)])
        for guarded, caps in (
                (dict(job, phonemes=separate), job["capabilities"]),
                (dict(job, pitchCurves=[curve]), job["capabilities"]),
                (job, dict(job["capabilities"], reattackEvents=["held.1", "held.2"]))):
            reply = render(guarded, caps, PROFILES[name])
            other = dict(baseline, reattackEvents=caps.get("reattackEvents", []))
            assert reply["audio"] == render(guarded, other, PROFILES[name])["audio"]
        moving = score((75, 79, 75))
        (root / "moving.ostf").write_bytes(moving)
        save(name+"-moving", moving)
        save(name+"-step", moving, BASE)
        step, connected = matched(root, (name+"-step", name+"-moving")).values()
        results[name+"-moving"] = []
        for boundary in (60000, 108000):
            before, after = (level(x, boundary-origin) for x in (step, connected))
            assert 1 < after-before < 1.5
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
