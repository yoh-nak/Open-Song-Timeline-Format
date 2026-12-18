"""Hold high i through three consecutive 25 ms gates with vibrato and a tempo change."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_high_join import level, score
from check_short_vibrato import BASE, JOIN
from check_vibrato_join import single, depth
from check_palatal_flow import compare, samples
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous

EDGES = [0, 960, 984, 1008, 1032, 2880]
IDS = [f"lead.{i}" for i in range(5)]


def chain(pitches=(79,)*5):
    song = json.loads(score())
    clip = song["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    attack, vowel = perf["phonemeEvents"][:2]
    clip["notes"] = []
    perf["phonemeEvents"] = [attack]
    perf["noteIds"] = song["lyrics"]["alignments"][0]["noteIds"] = IDS
    for i, (start, end, pitch) in enumerate(zip(EDGES[:-1], EDGES[1:], pitches, strict=True)):
        clip["notes"].append(dict(id=IDS[i], pitch=pitch, start=start, duration=end-start))
        perf["phonemeEvents"].append(dict(vowel, id=f"vowel.{i}", noteId=IDS[i],
                                           start=start, duration=end-start))
    return encode(song)


def edges(job, profile):
    for total in (2879, 2880, 3840, 4799, 4800, 9600):
        # Subdivide both ramps, including one-sample gates at the outer edges.
        cuts = [0, 1, 480, total-480, total-1, total]
        notes = [dict(n, startFrame=a, endFrame=b) for n, a, b in
                 zip(job["notes"], cuts[:-1], cuts[1:], strict=True)]
        phones = [dict(p, startFrame=n["startFrame"], endFrame=n["endFrame"])
                  for p, n in zip(job["phonemes"][1:], notes, strict=True)]
        shape = dict(job["pcm"], startFrame=0, frameCount=total)
        part = dict(job, notes=notes, phonemes=phones, pcm=shape)
        one = dict(part, notes=[dict(notes[0], endFrame=total)], phonemes=[dict(phones[0], endFrame=total)])
        caps = job["capabilities"]
        full = render(part, caps, profile)
        assert full["audio"] == render(one, caps, profile)["audio"], total
        for i in (1, 3, 4):
            tail = dict(part, phonemes=phones[i:], resume=full["checkpoints"][i],
                        pcm=dict(shape, startFrame=cuts[i], frameCount=total-cuts[i]))
            answer = render(tail, caps, profile)
            assert base64.b64decode(answer["audio"]) == base64.b64decode(full["audio"])[2*cuts[i]:]
            assert answer["checkpoints"] == full["checkpoints"][i:]


def verify(root):
    policy = json.loads(POLICY)
    choice = policy["choices"][0]
    choice.update(eventIds=["s.lead"]+[f"vowel.{i}" for i in range(5)],
                  sourceSymbols=["m"]+["i"]*5, symbols=["m", "i"])
    ticks = [840]+[960+t for t in EDGES]
    choice["timing"].update(sourceTicks=ticks, ticks=ticks, noteIds=IDS[:1]+IDS,
                            eventIds=["attack"]+[f"held.{i}" for i in range(5)],
                            symbolIndices=[0]+[1]*5)
    mapping = encode(policy)
    (root / "mi.json").write_bytes(mapping)
    (root / "split.ostf").write_bytes(chain())
    (root / "single.ostf").write_bytes(single())
    results = {}
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        def save(label, data, flags=JOIN, prior=None, single=False):
            return run(data, root / label, EXTENDED+BASE, routes={"voice.lead": cmd+flags},
                       strict=True, mix=True, ipa_choices=None if single else mapping,
                       reuse=root / prior if prior else None)

        control = name+"-control"
        save(control, chain(), BASE)
        save(name, chain(), prior=control)
        save(name+"-single", single(), single=True)
        old, new = [samples(previous(root / label, 0)[1]) for label in (control, name)]
        compare(root / (name+"-held-ab.wav"), (old, new))
        job, pcm, states = previous(root / name, 0)
        assert pcm != previous(root / control, 0)[1]
        assert pcm == previous(root / (name+"-single"), 0)[1]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        edges(job, PROFILES[name])
        origin = job["pcm"]["startFrame"]
        center = 61800-origin
        lift = level(new, center)-level(old, center)
        extent = depth(new, 63600-origin, 79)
        print(name, "middle gain and following vibrato", lift, extent, flush=True)
        assert lift > 12 and 36 < extent < 52
        results[name] = dict(centerDb=lift, vibratoCents=extent, boundaries=[])
        for i, boundary in enumerate((60000, 61200, 62400, 63600), 2):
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
        moving = chain((75, 77, 79, 77, 75))
        (root / "moving.ostf").write_bytes(moving)
        save(name+"-moving", moving)
        save(name+"-step", moving, BASE)
        step, connected = [samples(previous(root / (name+label), 0)[1]) for label in ("-step", "-moving")]
        compare(root / (name+"-moving-ab.wav"), (step, connected))
        results[name+"-moving"] = []
        for boundary, midi in ((60000, 77), (61200, 79), (62400, 77), (63600, 75)):
            before, after = (level(x, boundary-origin, midi) for x in (step, connected))
            assert after > before
            results[name+"-moving"].append([before, after])
            print(name, "moving", boundary, before, after, flush=True)
        edited = chain((75, 77, 79, 77, 76))
        modes = save(name+"-partial", edited, prior=name+"-moving")
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    print("One versus five notes, eight resumes, vibrato, harmony and partial mixes verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
