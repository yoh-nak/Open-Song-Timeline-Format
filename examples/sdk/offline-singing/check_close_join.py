"""Compare one high held i against a three-note rendering across a tempo change."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_high_join import level, score
from check_palatal_flow import compare, samples
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

BASE = ["--glottal", "--legato", "--nasal-m", "--close-support"]
JOIN = BASE + ["--close-join"]


def trajectory(x, edge):
    # Search the entire interval plus one semitone on either side, at 5-cent spacing.
    offsets = (-60, -36, -24, -12, 12)
    pitches = [max(range(7400, 8001, 5), key=lambda c: level(x, edge+ms*48, c/100))
               for ms in offsets]
    levels = [level(x, edge+ms*48, c/100) for ms, c in zip(offsets, pitches)]
    return pitches, max(levels)-min(levels)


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
        old, new = [samples(previous(root / label, 0)[1]) for label in (control, name)]
        compare(root / (name+"-held-ab.wav"), (old, new))
        job, pcm, states = previous(root / name, 0)
        assert pcm != previous(root / control, 0)[1]
        assert pcm == previous(root / (name+"-single"), 0)[1]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        results[name] = []
        for i, boundary in enumerate((60000, 108000), 2):
            split = boundary-origin
            before, after = level(old, split), level(new, split)
            print(name, boundary, before, after, flush=True)
            assert after > before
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
        step, connected = [samples(previous(root / (name+label), 0)[1]) for label in ("-step", "-moving")]
        compare(root / (name+"-moving-ab.wav"), (step, connected))
        results[name+"-moving"] = []
        for boundary, midi in ((60000, 79), (108000, 75)):
            before, after = (level(x, boundary-origin, midi) for x in (step, connected))
            assert after > before
            old_path, old_span = trajectory(step, boundary-origin)
            path, span = trajectory(connected, boundary-origin)
            expected = [7500, 7562.5, 7700, 7837.5, 7900]
            if midi == 75:
                expected.reverse()
            assert max(abs(p-q) for p, q in zip(path, expected, strict=True)) <= 10
            assert span < 2 and span < old_span
            results[name+"-moving"].append(dict(boundaryDb=[before, after], spanDb=[old_span, span],
                                                cents=[old_path, path]))
            print(name, "moving", boundary, before, after, flush=True)
        edited = score((75, 79, 77))
        modes = save(name+"-partial", edited, prior=name+"-moving")
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    print("One versus three notes, four resumes, pitch trajectories, harmony and partial mixes verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
