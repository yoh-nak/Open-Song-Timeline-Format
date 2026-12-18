"""A bend on Spanish sí reaches the plain note on Mandarin 雨."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_mixed_curve import SUPPORT, phrase
from check_native_curve import measure
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS
from negotiate import run
from reuse import previous


def source(jump=0):
    song = json.loads(phrase())
    clip = song["tracks"][0]["clips"][0]
    clip["notes"][3]["pitch"] = 79
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    assert curves.pop()["targetNoteId"] == clip["notes"][3]["id"]
    curves[-1]["points"][-1]["value"] += jump
    return encode(song)


def legacy(caps):
    old = deepcopy(caps)
    assert old.pop("plainVowel")
    old["engineId"] = old["engineId"].replace("curvejoin5/", "curvejoin4/").replace(
        "curveblend5/", "curveblend4/")
    return old


def probes(job, profile, caps):
    # Keep 250 ms of sound on each side. Probe both orientations of the
    # missing curve, including the two-resonator path above 900 Hz.
    for incoming, midi in (("y", 79), ("u", 84)):
        for missing in (2, 3):
            part = deepcopy(job)
            part["pcm"].update(startFrame=144000, frameCount=24000)
            left, right = part["phonemes"][4:6]
            left["startFrame"], right["endFrame"] = 144000, 168000
            right["symbol"] = incoming
            part["phonemes"] = [left, right]
            part["notes"][2]["midi"] = midi
            part["notes"][3]["midi"] = midi
            note = part["notes"][5-missing]
            curve = dict(id="moving", targetNoteId=note["id"], interpolation="linear", unit="cents",
                         points=[dict(frame=note["startFrame"], value=0 if missing == 2 else -200),
                                 dict(frame=note["endFrame"], value=100 if missing == 2 else 0)])
            part["pitchCurves"] = [curve]
            plain = part["notes"][missing]
            zero = dict(curve, id="flat", targetNoteId=plain["id"],
                        points=[dict(frame=plain["startFrame"], value=0)])
            def audio(request, settings=caps):
                return render(request, settings, profile)["audio"]
            joined = audio(part)
            assert joined == audio(dict(part, pitchCurves=[curve, zero]))
            assert joined != audio(part, legacy(caps))
            for override in (dict(namespace="custom"), dict(startFrame=156001)):
                blocked = dict(part, phonemes=[left, dict(right, **override)])
                assert audio(blocked) == audio(blocked, legacy(caps))
            marked = dict(caps, reattackEvents=[right["id"]])
            assert audio(part, marked) == audio(part, legacy(marked))
            curve["points"][0 if missing == 2 else 1]["value"] += 1
            assert audio(part) == audio(part, legacy(caps))


def check(root):
    data = source()
    (root / "vowel-hold.ostf").write_bytes(data)
    results = {}
    for name in ("extended", "compact-wide"):
        def save(label, data=data, prior=None):
            cmd = BASE+[name]+OPTIONS+SUPPORT+["--curve-join"]
            return run(data, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root / prior if prior else None)
        save(name, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        profile = PROFILES[name]
        caps = job["capabilities"]
        before = legacy(caps)
        raw = base64.b64decode(render(job, before, profile)["audio"])
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        assert [e["symbol"] for e in job["phonemes"][4:6]] == ["i", "y"]
        edge = states[5]["frame"]
        assert edge == 156000
        split = edge-job["pcm"]["startFrame"]
        x, y = samples(raw), samples(pcm)
        assert x[:split-1440] == y[:split-1440]
        compare(root / (name+"-ab.wav"), (x, y))
        a, b = measure(x, split), measure(y, split)
        print(name, a["f0Db"][3], b["f0Db"][3], b["cents"], flush=True)
        assert b["f0Db"][3]-a["f0Db"][3] > 8
        assert max(b["f0Db"])-min(b["f0Db"]) < 4
        assert b["contrastDb"][-1]-b["contrastDb"][0] > 10
        targets = (7880, 7890.4, 7897, 7900, 7900, 7900, 7900)
        assert max(abs(p-q) for p, q in zip(b["cents"], targets, strict=True)) < 6
        results[name] = dict(before=a, after=b)
        zero = dict(job["pitchCurves"][-1], id="flat", targetNoteId=job["notes"][3]["id"],
                    points=[dict(frame=edge, value=0)])
        flat = dict(job, pitchCurves=job["pitchCurves"]+[zero])
        assert base64.b64decode(render(flat, caps, profile)["audio"]) == pcm
        part = dict(job, resume=states[5], phonemes=job["phonemes"][5:],
                    pcm=dict(job["pcm"], startFrame=edge, frameCount=job["pcm"]["frameCount"]-split))
        result = render(part, caps, profile)
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[5:]
        edited = source(1)
        modes = save(name+"-partial", edited, prior=name)
        assert [r["mode"] for r in modes] == ["partial", "reused"]
        save(name+"-fresh", edited)
        updated = previous(root / (name+"-partial"), 0)
        assert updated == previous(root / (name+"-fresh"), 0)
        assert (root / (name+"-partial/mix.wav")).read_bytes() == (root / (name+"-fresh/mix.wav")).read_bytes()
        assert base64.b64decode(render(updated[0], before, profile)["audio"]) == updated[1]
        blend = BASE+[name]+OPTIONS+SUPPORT+["--vowel-blend", "--curve-join"]
        from negotiate import exchange
        probes(job, profile, exchange(blend, dict(protocol=job["protocol"], operation="capabilities")))
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
