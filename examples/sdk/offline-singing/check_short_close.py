"""Short sung i and y above A4, including an explicit y to i approximation."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
import tempfile

from check_mixed_nasal import FULL, command, phrase
from check_nasal_flow import verify_edits
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_voice_choices import encode
from continuous import PROFILES, render
from mixed_entries import mapping
from negotiate import run
from reuse import previous


def measure(job, pcm, index, midi):
    event = job["phonemes"][index]
    assert event["endFrame"]-event["startFrame"] == 2400
    center = event["startFrame"]-job["pcm"]["startFrame"]+1200
    x = samples(pcm)[center-480:center+480]
    hz = 440*2**((midi-69)/12)
    window = [v*(1-math.cos(math.tau*i/(len(x)-1))) for i, v in enumerate(x)]

    def amplitude(n):
        angle = math.tau*hz*n/48000
        return abs(sum(v*complex(math.cos(i*angle), math.sin(i*angle))
                       for i, v in enumerate(window)))/len(x)

    def error(lag):
        return sum((x[i]-x[i+lag])**2 for i in range(760))

    expected = round(48000/hz)
    lag = min(range(expected-6, expected+7), key=error)
    a, b, c = [error(i) for i in (lag-1, lag, lag+1)]
    estimate = 48000/(lag+.5*(a-c)/(a-2*b+c))
    upper = [amplitude(n) for n in range(2, 8)]
    return dict(fundamentalDb=20*math.log10(amplitude(1)/32768),
                ratioDb=20*math.log10(amplitude(1)/max(upper)),
                upperDb=20*math.log10(math.hypot(*upper)/32768),
                hz=estimate, cents=1200*math.log2(estimate/hz))


def check(root):
    song = json.loads(phrase())
    for note, midi in zip(song["tracks"][0]["clips"][0]["notes"], (72, 79, 79, 74, 69), strict=True):
        note["pitch"] = midi
    data = encode(song)
    (root / "short-close.ostf").write_bytes(data)

    def save(label, name, source=data, prior=None):
        cmd = command(name, True)
        if not label.endswith("-control"):
            cmd.append("--short-close-support")
        policy = mapping(cmd)[1] if name == "compact" else None
        return run(source, root / label, FULL, routes={"voice.lead": cmd}, strict=True,
                   mix=True, ipa_map=policy, reuse=root / prior if prior else None)

    results = {}
    for name, label in (("extended", "after"), ("compact", "small")):
        save(label+"-control", name)
        reports = save(label, name, prior="after" if name == "compact" else label+"-control")
        assert [r["mode"] for r in reports] == ["full", "reused"]
        old, raw, _ = previous(root / (label+"-control"), 0)
        job, pcm, states = previous(root / label, 0)
        assert previous(root / label, 1)[1] == previous(root / "after-control", 1)[1]
        assert job["phonemes"] == old["phonemes"] and not job["unsupported"]
        assert job["phonemes"][5]["symbol"] == ("y" if name == "extended" else "i")
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        compare(root / (name+"-ab.wav"), (samples(raw), samples(pcm)))
        results[name] = []
        for midi in (64, 69, 72, 74, 76, 79, 81, 83):
            pair = []
            for source in (old, job):
                variant = deepcopy(source)
                for note in variant["notes"][1:3]:
                    note["midi"] = midi
                reply = render(variant, variant["capabilities"], PROFILES[name])
                pair.append(base64.b64decode(reply["audio"]))
            if midi <= 69:
                assert pair[0] == pair[1]
            if midi == 79:
                assert pair == [raw, pcm]
            for i in (3, 5):
                before, after = [measure(job, p, i, midi) for p in pair]
                results[name].append(dict(midi=midi, index=i, before=before, after=after))
                print(name, midi, i, round(after["ratioDb"], 2), round(after["cents"], 2),
                      round(after["upperDb"]-before["upperDb"], 2), flush=True)
                if midi >= 72:
                    assert after["ratioDb"] > before["ratioDb"]
                    assert abs(after["cents"]) < 15
                assert after["upperDb"] > before["upperDb"]-3
        for i in (3, 4, 5, 6):
            start = states[i]["frame"]
            offset = start-job["pcm"]["startFrame"]
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[i], pcm=shape, phonemes=job["phonemes"][i:])
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[i:]
    verify_edits(root, data, save)
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
