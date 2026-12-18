"""Hold high i through a 50 ms gate with vibrato and a tempo change."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_high_join import level, score
from check_vibrato_join import single, depth
from check_palatal_flow import compare, samples
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

BASE = ["--glottal", "--legato", "--nasal-m", "--close-support",
        "--vibrato", "--vibrato-level", "--vibrato-join"]
JOIN = BASE + ["--close-join"]


def brief(pitches=(79, 79, 79)):
    song = json.loads(score(pitches))
    clip = song["tracks"][0]["clips"][0]
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    for middle, last in (clip["notes"][1:], phones[2:]):
        middle["duration"] = 48
        last.update(start=1008, duration=1872)
    return encode(song)


def verify(root):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    timing = policy["choices"][0]["timing"]
    for key in ("sourceTicks", "ticks"):
        timing[key][3] = 1968
    mapping = encode(policy)
    (root / "mi.json").write_bytes(mapping)
    (root / "split.ostf").write_bytes(brief())
    (root / "single.ostf").write_bytes(single())
    results = {}
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        def save(label, data, flags=JOIN, prior=None, single=False):
            return run(data, root / label, EXTENDED+BASE, routes={"voice.lead": cmd+flags},
                       strict=True, mix=True, ipa_choices=None if single else mapping,
                       reuse=root / prior if prior else None)

        control = name+"-control"
        save(control, brief(), BASE)
        save(name, brief(), prior=control)
        save(name+"-single", single(), single=True)
        old, new = [samples(previous(root / label, 0)[1]) for label in (control, name)]
        compare(root / (name+"-held-ab.wav"), (old, new))
        job, pcm, states = previous(root / name, 0)
        assert pcm != previous(root / control, 0)[1]
        assert pcm == previous(root / (name+"-single"), 0)[1]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        center = 61200-origin
        lift = level(new, center)-level(old, center)
        extent = depth(new, 62400-origin, 79)
        print(name, "middle gain and following vibrato", lift, extent, flush=True)
        assert lift > 12 and 36 < extent < 52
        results[name] = dict(centerDb=lift, vibratoCents=extent, boundaries=[])
        for i, boundary in enumerate((60000, 62400), 2):
            split = boundary-origin
            before, after = level(old, split), level(new, split)
            print(name, boundary, before, after, flush=True)
            assert after > before
            results[name]['boundaries'].append([before, after])
            shape = dict(job["pcm"], startFrame=boundary, frameCount=job["pcm"]["frameCount"]-split)
            answer = render(dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:]),
                            job["capabilities"], PROFILES[name])
            assert base64.b64decode(answer["audio"]) == pcm[2*split:]
            assert answer["checkpoints"] == states[i:]
        # Renderer-only controls. In each case both joins must remain separate.
        baseline = previous(root / control, 0)[0]["capabilities"]
        separate = [dict(p, unit_id=str(i)) for i, p in enumerate(job["phonemes"])]
        curve = dict(id="fixed", targetNoteId="lead.1", interpolation="step",
                     points=[dict(frame=60000, value=0)])
        for guarded, caps in (
                (dict(job, phonemes=separate), job["capabilities"]),
                (dict(job, pitchCurves=[curve]), job["capabilities"]),
                (job, dict(job["capabilities"], reattackEvents=["held.1", "held.2"]))):
            reply = render(guarded, caps, PROFILES[name])
            # The guard also restarts vibrato, so compare the same guarded score.
            other = dict(baseline, reattackEvents=caps.get("reattackEvents", []))
            assert reply["audio"] == render(guarded, other, PROFILES[name])["audio"]
        moving = brief((75, 79, 75))
        (root / "moving.ostf").write_bytes(moving)
        save(name+"-moving", moving)
        save(name+"-step", moving, BASE)
        step, connected = [samples(previous(root / (name+label), 0)[1]) for label in ("-step", "-moving")]
        compare(root / (name+"-moving-ab.wav"), (step, connected))
        results[name+"-moving"] = []
        for boundary, midi in ((60000, 79), (62400, 75)):
            before, after = (level(x, boundary-origin, midi) for x in (step, connected))
            assert after > before
            results[name+"-moving"].append([before, after])
            print(name, "moving", boundary, before, after, flush=True)
        edited = brief((75, 79, 77))
        modes = save(name+"-partial", edited, prior=name+"-moving")
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    print("One versus three notes, four resumes, vibrato, harmony and partial mixes verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
