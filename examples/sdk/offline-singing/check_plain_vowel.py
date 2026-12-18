"""Carry resonance on equal plain notes without merging separate lyrics."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_mapping import SCORE
from check_mixed_curve import SUPPORT
from check_native_curve import measure
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import BASE, FULL, OPTIONS, SMALL, entries, mapping
from negotiate import exchange, run
from ostf_sdk._offline_singing import _requests
from reuse import previous


def phrase(step=0):
    song = json.loads(SCORE)
    clip = song["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"] = 79
    clip["notes"][3]["pitch"] = 79+step
    clip["vocalPerformances"][0]["pitchCurves"] = []
    return encode(song)


def legacy(caps):
    old = deepcopy(caps)
    assert old.pop("plainPair")
    old["engineId"] = old["engineId"].replace("-closejoin4", "-closejoin3")
    return old


def probes(job, profile, cmd):
    # Isolate the boundary, retaining the absolute timeline.
    part = deepcopy(job)
    part["pcm"].update(startFrame=144000, frameCount=24000)
    left, right = part["phonemes"][4:6]
    left["startFrame"], right["endFrame"] = 144000, 168000
    part["phonemes"] = [left, right]
    for symbol, midi, flags in (("y", 79, []), ("u", 84, ["--vowel-blend"])):
        caps = exchange(cmd+flags+["--curve-join"], dict(protocol=job["protocol"], operation="capabilities"))
        right["symbol"] = symbol
        for note in part["notes"][2:4]:
            note["midi"] = midi
        def audio(request, settings=caps):
            return render(request, settings, profile)["audio"]
        joined = audio(part)
        assert joined != audio(part, legacy(caps))
        zeros = [dict(id="z."+n["id"], targetNoteId=n["id"], unit="cents",
                      interpolation="linear", points=[dict(frame=n["startFrame"], value=0)])
                 for n in part["notes"][2:4]]
        for curves in (zeros[:1], zeros[1:], zeros):
            assert audio(dict(part, pitchCurves=curves)) == joined
        for override in (dict(namespace="custom"), dict(startFrame=156001),
                         dict(symbol="i"), dict(endFrame=160799)):
            blocked = dict(part, phonemes=[left, dict(right, **override)])
            assert audio(blocked) == audio(blocked, legacy(caps))
        marked = dict(caps, reattackEvents=[right["id"]])
        assert audio(part, marked) == audio(part, legacy(marked))


def check(root):
    data = phrase()
    (root / "plain.ostf").write_bytes(data)
    results = {}

    def save(label, cmd, source=data, prior=None):
        return run(source, root / label, FULL+SUPPORT, routes={"voice.lead": cmd},
                   strict=True, mix=True, reuse=root / prior if prior else None)

    for name in ("extended", "compact-wide"):
        cmd = BASE+[name]+OPTIONS+SUPPORT
        save(name, cmd, prior="extended" if name != "extended" else None)
        job, pcm, states = previous(root / name, 0)
        assert not job["pitchCurves"]
        assert [e["symbol"] for e in job["phonemes"][4:6]] == ["i", "y"]
        assert previous(root / name, 1)[1] == previous(root / "extended", 1)[1]
        profile = PROFILES[name]
        caps = job["capabilities"]
        raw = base64.b64decode(render(job, legacy(caps), profile)["audio"])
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
        assert max(abs(p-7900) for p in b["cents"]) < 6
        results[name] = dict(before=a, after=b)
        part = dict(job, resume=states[5], phonemes=job["phonemes"][5:],
                    pcm=dict(job["pcm"], startFrame=edge, frameCount=job["pcm"]["frameCount"]-split))
        result = render(part, caps, profile)
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[5:]
        probes(job, profile, cmd)
    name = "compact-wide"
    cmd = BASE+[name]+OPTIONS+SUPPORT
    job = previous(root / name, 0)[0]
    edited = phrase(1)
    modes = save("partial", cmd, edited, prior=name)
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", cmd, edited)
    updated = previous(root / "partial", 0)
    assert updated == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    assert base64.b64decode(render(updated[0], legacy(job["capabilities"]), PROFILES[name])["audio"]) == updated[1]

    # The compact singer collapses y to i. Preserve the marked second onset.
    small = SMALL+SUPPORT
    ids = entries(_requests(data)[0], *mapping(small))
    assert ids == ["a.lead.3"]
    small.append("--reattack="+ids[0])
    reports = run(data, root / "mapped", FULL+SUPPORT, routes={"voice.lead": small},
                  ipa_map=mapping(small)[1], strict=True, mix=True, reuse=root / name)
    assert [r["mode"] for r in reports] == ["full", "reused"]
    mapped, audio, _ = previous(root / "mapped", 0)
    assert [e["symbol"] for e in mapped["phonemes"][4:6]] == ["i", "i"]
    assert mapped["units"] == job["units"] and mapped["pcm"] == job["pcm"]
    assert mapped["capabilities"]["reattackEvents"] == ids
    assert audio == base64.b64decode(render(mapped, legacy(mapped["capabilities"]), PROFILES["compact"])["audio"])
    unmarked = dict(mapped["capabilities"], reattackEvents=[])
    plain = base64.b64decode(render(mapped, unmarked, PROFILES["compact"])["audio"])
    edge = mapped["phonemes"][5]["startFrame"]-mapped["pcm"]["startFrame"]
    def levels(raw):
        x = samples(raw)
        return [20*math.log10(rms(x[t-240:t+240])/32768) for t in (edge-2400, edge, edge+2400)]
    baseline, marked = levels(plain), levels(audio)
    assert marked[1] < baseline[1]-6 and marked[0] == baseline[0] and abs(marked[2]-baseline[2]) < .1
    results["mapped"] = dict(unmarkedDb=baseline, markedDb=marked)
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
