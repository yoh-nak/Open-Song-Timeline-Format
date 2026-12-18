"""Compare three matching authored bends to a single continuous pitch curve."""
import base64
import json
from pathlib import Path
import sys
import tempfile

from check_close_join import JOIN as BASE
from check_high_join import level, score
from check_palatal_flow import compare, samples
from check_mapping import COMPACT, EXTENDED
from check_melisma import POLICY
from check_voice_choices import encode
from continuous import PROFILES, _matching_pitch, render
from negotiate import run
from reuse import previous

JOIN = BASE + ["--curve-join"]


def bent(single=False, jump=0):
    song = json.loads(score((77, 79, 81), single=single))
    clip = song["tracks"][0]["clips"][0]
    curves = []
    absolute = [7700, 7900, 7800, 8000]
    for i, note in enumerate(clip["notes"]):
        points = [dict(at=960*k, value=absolute[k]-100*note["pitch"])
                  for k in (range(4) if single else (i, i+1))]
        if i == 2:
            points[0]["value"] += jump
        curves.append(dict(id=f"bend.{i}", targetNoteId=note["id"], unit="cents",
                           interpolation="linear", points=points))
    clip["vocalPerformances"][0]["pitchCurves"] = curves
    return encode(song)


def check_edges(job, profile, baseline):
    a, b, c = job["pitchCurves"]
    left, right = job["notes"][:2]
    curves = {q["targetNoteId"]: q for q in (a, b)}
    assert _matching_pitch(left, right, curves)
    # The last step is written at note-off and cannot establish a match.
    curves[left["id"]] = dict(a, interpolation="step")
    assert not _matching_pitch(left, right, curves)
    points = [dict(p, value=200) for p in a["points"][:-1]]+[dict(a["points"][-1], value=0)]
    curves[left["id"]] = dict(a, interpolation="step", points=points)
    assert _matching_pitch(left, right, curves)
    assert not _matching_pitch(left, right, {right["id"]: b})
    # Offset the middle bend by one cent, breaking both matches.
    shifted = dict(b, points=[dict(p, value=p["value"]+1) for p in b["points"]])
    for request, repeats in ((dict(job, pitchCurves=[a, shifted, c]), []),
                             (job, ["held.1", "held.2"])):
        before, after = [render(request, dict(caps, reattackEvents=repeats), profile)
                         for caps in (baseline, job["capabilities"])]
        assert before["audio"] == after["audio"]


def measure_path(x, origin):
    # 20 ms Hann windows on a 5-cent grid, including the tempo split.
    expected = [(30000, 7750), (36000, 7800), (48000, 7850), (60000, 7900),
                (84000, 7850), (108000, 7800), (132000, 7900), (144000, 7950)]
    path = []
    for frame, target in expected:
        cents = max(range(7500, 8201, 5), key=lambda p: level(x, frame-origin, p/100))
        assert abs(cents-target) <= 5, (frame, cents, target)
        path.append(cents)
    return path


def verify(root):
    policy = json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m", "i", "i", "i"], symbols=["m", "i"])
    mapping = encode(policy)
    (root / "mi.json").write_bytes(mapping)
    (root / "split.ostf").write_bytes(bent())
    (root / "single.ostf").write_bytes(bent(single=True))
    results = {}
    for name, cmd in (("extended", EXTENDED), ("compact", COMPACT)):
        def save(label, data, flags=JOIN, prior=None, single=False):
            return run(data, root / label, EXTENDED+BASE, routes={"voice.lead": cmd+flags},
                       strict=True, mix=True, ipa_choices=None if single else mapping,
                       reuse=root / prior if prior else None)

        control = name+"-control"
        save(control, bent(), BASE)
        save(name, bent(), prior=control)
        save(name+"-single", bent(single=True), single=True)
        old, new = [samples(previous(root / label, 0)[1]) for label in (control, name)]
        compare(root / (name+"-bend-ab.wav"), (old, new))
        job, pcm, states = previous(root / name, 0)
        assert pcm != previous(root / control, 0)[1]
        assert pcm == previous(root / (name+"-single"), 0)[1]
        assert previous(root / control, 1)[1] == previous(root / name, 1)[1]
        origin = job["pcm"]["startFrame"]
        baseline = previous(root / control, 0)[0]
        assert baseline["pitchCurves"] == job["pitchCurves"]
        assert job["pitchCurves"][0]["points"][1]["frame"] == 36000
        check_edges(job, PROFILES[name], baseline["capabilities"])
        results[name] = dict(cents=measure_path(new, origin), boundaries=[])
        for i, boundary in enumerate((60000, 108000), 2):
            split = boundary-origin
            midi = 79 if i == 2 else 78
            before, after = level(old, split, midi), level(new, split, midi)
            print(name, boundary, before, after, flush=True)
            assert after > before
            results[name]["boundaries"].append([before, after])
            shape = dict(job["pcm"], startFrame=boundary, frameCount=job["pcm"]["frameCount"]-split)
            answer = render(dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:]),
                            job["capabilities"], PROFILES[name])
            assert base64.b64decode(answer["audio"]) == pcm[2*split:]
            assert answer["checkpoints"] == states[i:]
        edited = bent(jump=100)
        modes = save(name+"-partial", edited, prior=name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        changed = previous(root / (name+"-partial"), 0)[1]
        edge = 108000-origin
        assert changed[:2*(edge-1440)] == pcm[:2*(edge-1440)]
        assert changed[2*(edge-1440):2*edge] != pcm[2*(edge-1440):2*edge]
        save(name+"-fresh", edited)
        assert previous(root / (name+"-partial"), 0) == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
    (root / "measurements.json").write_bytes(encode(results))
    print("One versus three notes, four resumes, matching curves, harmony and partial mixes verified")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
