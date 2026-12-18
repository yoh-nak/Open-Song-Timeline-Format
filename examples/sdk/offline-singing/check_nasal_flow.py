"""Measure one-frame edits at the former nasal release switch in そのままに."""
import base64
from copy import deepcopy
import json
from math import log10
from pathlib import Path
import sys
import tempfile

from check_join import rms
from check_palatal_flow import compare, samples
from check_short_tap import stream
from check_tap_curve import BENT, SMOOTH
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def probe(job, name, i, width):
    # Frame-domain probes between the ticks available in the source score.
    variant = deepcopy(job)
    events = variant["phonemes"]
    end = events[i]["endFrame"]
    events[i-1]["endFrame"] = events[i]["startFrame"] = end-width
    pos = end-job["pcm"]["startFrame"]
    audio = render(variant, variant["capabilities"], PROFILES[name])["audio"]
    return samples(base64.b64decode(audio))[pos-480:pos+480]


def difference(job, name, i, width):
    a, b = [probe(job, name, i, w) for w in (width-1, width)]
    return compare_windows(a, b)


def compare_windows(a, b):
    def level(x):
        return 20*log10(rms(x[120:360])/rms(x[600:840]))
    return dict(relative=rms([p-q for p, q in zip(a, b)])/rms(a), db=abs(level(a)-level(b)))


def check(root):
    data = stream("そのままに", "ソノママニ", ("so", "no", "ma", "ma", "ni"),
                  (56, 30, 14, 14, 14, 0))
    verify(root, data, difference, (2, 4, 6, 8), 800, "nasalFlow", "nasalblend")


def verify(root, data, measure, indices, boundary, feature, engine):
    (root / "flow.ostf").write_bytes(data)
    def save(label, name, source=data, prior=None):
        cmd = [name if arg == "extended" else arg for arg in BENT + ["--nasal-curve"]]
        return run(source, root / label, SMOOTH, routes={"voice.lead": cmd}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    results = {}
    for name, label in (("extended", "after"), ("compact-wide", "wide")):
        save(label, name, prior="after" if label == "wide" else None)
        job, pcm, states = previous(root / label, 0)
        assert previous(root / label, 1)[1] == previous(root / "after", 1)[1]
        old = deepcopy(job)
        caps = old["capabilities"]
        assert caps.pop(feature)
        caps["engineId"] = caps["engineId"].replace(f"-{engine}2-", f"-{engine}-")
        raw = base64.b64decode(render(old, caps, PROFILES[name])["audio"])
        assert raw != pcm
        compare(root / (name+"-ab.wav"), (samples(raw), samples(pcm)))
        results[name] = []
        for i in indices:
            before, after = [measure(j, name, i, boundary) for j in (old, job)]
            print(name, i, before, after, flush=True)
            assert after["relative"] < .015 and after["relative"] < before["relative"]/10
            assert after["db"] < .10
            results[name].append(dict(before=before, after=after))
            for index in (i, i+1):
                start = states[index]["frame"]
                offset = start-job["pcm"]["startFrame"]
                shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
                part = dict(job, resume=states[index], pcm=shape, phonemes=job["phonemes"][index:])
                reply = render(part, job["capabilities"], PROFILES[name])
                assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                assert reply["checkpoints"] == states[index:]
        for width in (boundary//2, 3*boundary//4):
            # Compare against neighboring one-frame shifts of the same note.
            left, center, right = [measure(job, name, indices[-2], w) for w in (width-1, width, width+1)]
            assert center["relative"] < 1.5*max(left["relative"], right["relative"])
            assert center["db"] < .10
    verify_edits(root, data, save)
    (root / "measurements.json").write_bytes(encode(results))


def verify_edits(root, data, save):
    changed = json.loads(data)
    events = changed["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[5]["duration"] -= 2
    events[6]["start"] -= 2
    events[6]["duration"] += 2
    # The host invalidates the lead when event boundaries move.
    timing = encode(changed)
    modes = save("timing", "extended", timing, "after")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    assert previous(root / "timing", 0)[1] != previous(root / "after", 0)[1]
    changed = json.loads(data)
    changed["tracks"][0]["clips"][0]["notes"][3]["pitch"] += 1
    edited = encode(changed)
    modes = save("partial", "extended", edited, "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", "extended", edited)
    assert previous(root / "partial", 0)[1] != previous(root / "after", 0)[1]
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
