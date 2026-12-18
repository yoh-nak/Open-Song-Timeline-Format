"""Verify sustained pitch motion, including checkpointed envelope followers."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_high_join import JOIN, score
from check_legato import matched
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_vibrato_level import pitch_cents
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

BASE = JOIN + ["--vibrato", "--vibrato-level"]
CONNECTED = BASE + ["--vibrato-join"]


def single():
    # The first event ID seeds the phase. Match it to the split policy.
    song = json.loads(score(single=True))
    song["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][1]["id"] = "held.0"
    return encode(song)


def depth(x, split, midi):
    # Measure 10–250 ms into each note, before the old 260 ms onset.
    cents = pitch_cents(x, split-490*48, midi)
    return max(cents)-min(cents)


def short_gates(job, baseline, vowels):
    # Exercise the renderer threshold with each gate shorter than 600 ms.
    for length in (28799, 28800, 36000):
        edges = [24000, 33600, 43200, 24000+length]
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
        assert (combined["audio"] == render(split, baseline, vowels)["audio"]) == (length < 28800)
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
        results[name] = []
        for i, boundary in enumerate((60000, 108000), 2):
            split = boundary-origin
            before, after = depth(old, split, 79), depth(new, split, 79)
            print(name, boundary, before, after, flush=True)
            assert before < 3 and 36 < after < 52
            results[name].append([before, after])
            shape = dict(job["pcm"], startFrame=boundary, frameCount=job["pcm"]["frameCount"]-split)
            answer = render(dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:]),
                            job["capabilities"], PROFILES[name])
            assert base64.b64decode(answer["audio"]) == pcm[2*split:]
            assert answer["checkpoints"] == states[i:]
        # Renderer-only controls. In each case both joins must remain separate.
        baseline = previous(root / control, 0)[0]["capabilities"]
        short_gates(job, baseline, PROFILES[name])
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
        for boundary, midi in ((60000, 79), (108000, 75)):
            before, after = (depth(x, boundary-origin, midi) for x in (step, connected))
            assert before < 3 and 36 < after < 52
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
