"""Compare a bend, an uncurved plateau and a falling bend on one sung i."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_curve_join import BASE, JOIN
from check_high_join import level, score
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, _matching_pitch, render
from negotiate import run
from reuse import previous


def phrase(ticks, single=False, flat=False, jump=0):
    song = json.loads(score((77, 79, 81), single=single))
    if ticks[-1] == 114:
        song["timeline"]["tempoChanges"][1]["at"] = 1008
    absolute = (7700, 7900, 7900, 7600)
    for track_index, track in enumerate(song["tracks"]):
        clip = track["clips"][0]
        clip["duration"] = ticks[-1]
        perf = clip["vocalPerformances"][0]
        curves = []
        for i, note in enumerate(clip["notes"]):
            a, b = (0, ticks[-1]) if len(clip["notes"]) == 1 else ticks[i:i+2]
            note.update(start=a, duration=b-a)
            perf["phonemeEvents"][i+(1 if track_index == 0 else 0)].update(start=a, duration=b-a)
            if track_index == 0 and (i != 1 or flat):
                pts = [dict(at=ticks[k], value=absolute[k]-100*note["pitch"])
                       for k in (range(4) if single else (i, i+1))]
                if i == 2:
                    pts[0]["value"] += jump
                curves.append(dict(id=f"c.{i}", targetNoteId=note["id"], unit="cents",
                                   interpolation="linear", points=pts))
        perf["pitchCurves"] = curves
    return encode(song)


def check(root, ticks):
    root.mkdir()
    policy = json.loads(POLICY)
    row = policy["choices"][0]
    row.update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    gates = [840]+[960+t for t in ticks]
    row["timing"].update(sourceTicks=gates, ticks=gates)
    mapping = encode(policy)
    (root / "mi.json").write_bytes(mapping)
    sources = dict(split=phrase(ticks), single=phrase(ticks, single=True), flat=phrase(ticks, flat=True))
    for kind, data in sources.items():
        (root / (kind+".ostf")).write_bytes(data)
    results = {}
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        def save(kind, source, prior=None):
            return run(source, root / (name+kind), EXTENDED+BASE,
                       routes={"voice.lead": cmd+JOIN+["--short-close-support"]},
                       strict=True, mix=True, ipa_choices=None if kind == "single" else mapping,
                       reuse=root / (name+prior) if prior else None)

        for kind, data in sources.items():
            save(kind, data)
        job, pcm, states = previous(root / (name+"split"), 0)
        for kind in ("single", "flat"):
            assert pcm == previous(root / (name+kind), 0)[1]
            assert (root / (name+"split") / "mix.wav").read_bytes() == (root / (name+kind) / "mix.wav").read_bytes()
        old = deepcopy(job)
        caps = old["capabilities"]
        assert caps.pop("plainHold")
        assert caps.pop("plainVowel")
        caps["engineId"] = caps["engineId"].replace("curvejoin5/", "curvejoin3/")
        profile = PROFILES[name]
        raw = base64.b64decode(render(old, caps, profile)["audio"])
        x, y = samples(raw), samples(pcm)
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        results[name] = []
        curves = {c["targetNoteId"]: c for c in job["pitchCurves"]}
        assert len(curves) == 2
        for i in (2, 3):
            left, right = job["notes"][i-2:i]
            assert _matching_pitch(left, right, curves, True)
            assert not _matching_pitch(left, right, curves)
            assert not _matching_pitch(dict(left, midi=left["midi"]+1), right, curves, True)
            start = states[i]["frame"]
            offset = start-origin
            a, b = level(x, offset, 79), level(y, offset, 79)
            print(name, start, a, b, flush=True)
            assert b > a+6
            results[name].append(dict(frame=start, before=a, after=b))
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            answer = render(part, job["capabilities"], profile)
            assert base64.b64decode(answer["audio"]) == pcm[2*offset:]
            assert answer["checkpoints"] == states[i:]
        for cfg in (caps, job["capabilities"]):
            marked = dict(cfg, reattackEvents=["held.1", "held.2"])
            assert base64.b64decode(render(job, marked, profile)["audio"]) == raw
        if ticks[-1] == 960:
            edited = phrase(ticks, jump=1)
            modes = save("partial", edited, "split")
            assert [r["mode"] for r in modes] == ["partial", "reused"]
            save("fresh", edited)
            updated = previous(root / (name+"partial"), 0)
            assert updated == previous(root / (name+"fresh"), 0)
            assert updated[1][:2*offset] != pcm[:2*offset]
            assert (root / (name+"partial") / "mix.wav").read_bytes() == (root / (name+"fresh") / "mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(results))


def verify(root):
    check(root / "held", (0, 456, 492, 960))
    check(root / "brief", (0, 48, 84, 114))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
