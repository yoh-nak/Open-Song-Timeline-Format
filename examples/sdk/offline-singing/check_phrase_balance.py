"""Compare linked nasal pickups with the sustain-only preview of the same stems."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from unittest.mock import patch

from check_mi_arrival import level, matched, previous, read_stem
from check_sustain_level import generate
from duet_preview import save
from unison_balance import _pickup_release, linked_balance


def controls(folder, jobs, left, right, baseline):
    for limit in (1920, 2880):
        for signal in ([0]*4000, [3000]*4000, [3000]*2000+[0]*800+[3000]*1200):
            assert _pickup_release(signal, 4000, limit, 1.5) == limit
        falling = [3000]*3100+list(range(2700, 0, -3))
        length = _pickup_release(falling, 4000, limit, 1.5)
        assert 576 <= length < limit
        assert _pickup_release(falling+[32767]*1000, 4000, limit, 1.5) == length
    for field in ("namespace", "frame", "pitch", "curve"):
        pair = deepcopy(jobs)
        job = pair[1]
        p = job["phonemes"][25]
        if field == "namespace":
            p["namespace"] = "private"
        elif field == "frame":
            p["startFrame"] += 1
        elif field == "pitch":
            next(n for n in job["notes"] if n["id"] == p["resolvedNoteId"])["midi"] += 1
        else:
            job["pitchCurves"].append(dict(targetNoteId=p["resolvedNoteId"], interpolation="linear",
                                           points=[dict(frame=p["endFrame"], value=0)]))
        out, report = linked_balance(left, right, pair)
        assert [r["nasal"] for r in report["pickups"]] == ["n"]
        a = p["startFrame"]-job["pcm"]["startFrame"]-1
        assert out[a:] == baseline[a:]
    for sign in (-1, 0):
        partner = list(right)
        for i in (11, 25):
            phones = jobs[0]["phonemes"]
            origin = jobs[0]["pcm"]["startFrame"]
            a, b = phones[i]["startFrame"]-origin, phones[i+1]["endFrame"]-origin
            partner[a:b] = [sign*x for x in left[a:b]]
        _, report = linked_balance(left, partner, jobs)
        assert [r["mode"] for r in report["pickups"]] == ["insufficient-energy"]*2
    try:
        save(folder, linked_unison=True, short_unison=True)
    except ValueError:
        pass
    else:
        raise AssertionError("conflicting previews accepted")


def verify(root, label):
    folder = root/label
    jobs = [previous(folder, i)[0] for i in (0, 1)]
    paths = [folder/name for name in ("0.wav", "1.wav", "mix.wav")]
    original = [p.read_bytes() for p in paths]
    old = save(folder, sustain_level=True)
    stems = [read_stem(p) for p in paths[:2]]
    with patch("unison_balance._pickup_release", lambda audio, end, limit, depth: limit):
        fixed, _ = linked_balance(*stems, jobs)
    new = save(folder, linked_unison=True)
    assert original == [p.read_bytes() for p in paths]
    assert list(read_stem(folder/"linked-unison.wav")) == new
    report = json.loads((folder/"linked-unison.json").read_bytes())
    assert report["requestIds"] == [j["requestId"] for j in jobs]
    assert report["pcm"] == dict(jobs[0]["pcm"], frameCount=len(new))
    origin = report["pcm"]["startFrame"]
    cursor = 0
    name = "compact" if label.endswith("swap") else "extended"
    for r, k, gap in zip(report["pickups"], (11, 25), (285, 1000), strict=True):
        end, a, b, c = [r[f]-origin for f in ("previousEndFrame", "startFrame", "vowelFrame", "endFrame")]
        assert a-end == gap and r["trimDb"] == 1.5
        for job in jobs:
            p, v = job["phonemes"][k:k+2]
            assert [p["startFrame"], p["endFrame"], v["startFrame"], v["endFrame"]] == [
                t+origin for t in (a, b, b, c)]
        assert old[cursor:a+1] == new[cursor:a+1]
        assert fixed[cursor:c-2880] == new[cursor:c-2880]
        assert 576 <= r["releaseFrames"] < 2880
        # Compare the final rise against the same fully trimmed vowel.
        def rise(x):
            return max(level(x, c-i*48) for i in range(8, 61))-level(x, c-65*48)

        before, after = map(rise, (fixed, new))
        assert 0 < after < before-.8
        assert min(level(new, c-i*48) for i in range(16)) >= min(
            level(fixed, c-i*48) for i in range(16))-.5
        print(label, r["symbol"], "release frames", r["releaseFrames"],
              "rise dB", round(before, 3), round(after, 3))
        cursor = c-1
        for t in (a+1440, b, b+960):
            assert abs(level(old, t)-level(new, t)-r["trimDb"]) < .01
        delta = [level(x, b+960)-level(x, end-1440) for x in (old, new)]
        print(label, r["nasal"], "entry delta dB", *[round(v, 3) for v in delta])
        if label.startswith("new"):
            matched(root/f"{name}-{r['nasal']}.wav", [x[end-24000:c+14400] for x in (old, new)])
            matched(root/f"{name}-{r['symbol']}-release.wav", [x[a-4800:c+24000] for x in (fixed, new)])
    assert old[cursor:] == new[cursor:]
    assert fixed[cursor:] == new[cursor:]
    if label == "new":
        controls(folder, jobs, *stems, old)
    if label.startswith("new"):
        matched(root/f"{name}-linked.wav", [old, new])
        matched(root/f"{name}-release.wav", [fixed, new])
    return new


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    for label in ("new", "new-swap"):
        verify(target, label)
    assert verify(target, "partial") == verify(target, "fresh")
