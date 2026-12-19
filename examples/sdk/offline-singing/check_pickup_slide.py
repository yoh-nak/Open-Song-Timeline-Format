"""Pitch approaches into nasal pickups after a brief phrase break."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys

from check_close_phrases import (CLOSE, PROFILES, cents, level, matched, previous, pulse_positions,
                                read_stem, render, samples, score, suffix, take)
from check_bent_s_attack import pcm_cents

ON = CLOSE+["--pickup-slide"]


def prepare(args):
    root, label = args
    flags = CLOSE if label.startswith("old") else ON
    modes = take(score(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score(False))
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ("old", "new", "old-swap", "new-swap", "fresh")
        list(pool.map(prepare, [(root, label) for label in labels]))
    modes = take(score(True), root/"partial", ON, False, root/"new")
    assert modes == ["partial", "reused"]


def probe(job, states, name):
    # Shorten the preceding vowel in this internal pitch probe. Keep its
    # release, the silence and the receiving nasal on the same frame clock.
    source = deepcopy(suffix(job, states[10], 10))
    source["phonemes"] = source["phonemes"][:3]
    left, right, vowel = source["phonemes"]
    end = left["endFrame"]
    source["pcm"].update(startFrame=end-5760, frameCount=vowel["endFrame"]-end+5760)
    source.pop("resume", None)
    left["startFrame"] = end-5760
    source["notes"][6]["startFrame"] = end-5760
    for case in ("down", "flat", "wide", "curve", "missing", "same", "long", "private"):
        part = deepcopy(source)
        if case == "down":
            part["notes"][6]["midi"] = 66
        elif case == "flat":
            part["notes"][6]["midi"] = 64
        elif case == "wide":
            part["notes"][6]["midi"] = 77
        elif case == "curve":
            part["pitchCurves"].append(dict(targetNoteId=right["resolvedNoteId"], interpolation="linear",
                                            points=[dict(frame=vowel["startFrame"], value=12)]))
        elif case in ("missing", "same"):
            units = {u["id"]: u for u in part["units"]}
            unit = units[right["unit_id"]]
            if case == "missing":
                del unit["phraseId"]
            else:
                unit["phraseId"] = units[left["unit_id"]]["phraseId"]
        elif case == "long":
            part["phonemes"][0]["endFrame"] = part["notes"][6]["endFrame"] = right["startFrame"]-2880
        else:
            part["phonemes"][0]["namespace"] = "private"
        old, new = [render(part, dict(job["capabilities"], pickupSlide=flag), PROFILES[name])
                    for flag in (False, True)]
        if case == "down":
            assert old["audio"] != new["audio"]
            start = right["startFrame"]-part["pcm"]["startFrame"]
            ph = pulse_positions(suffix(part, new["checkpoints"][1], 1),
                                 base64.b64decode(new["audio"])[2*start:], name)
            assert 43 < cents(ph, 1, 64) < 45
        else:
            assert old["audio"] == new["audio"] and old["checkpoints"] == new["checkpoints"], case


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert job["capabilities"]["pickupSlide"] and not job["unsupported"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    origin = job["pcm"]["startFrame"]
    x, y = samples(raw), samples(pcm)
    assert x[:states[11]["frame"]-origin] == y[:states[11]["frame"]-origin]
    for k, gap in ((11, 285), (25, 1000)):
        a, b = (states[i]["frame"]-origin for i in (k, k+1))
        assert a-gap == job["phonemes"][k-1]["endFrame"]-origin and not any(y[a-gap:a])
        phase = pulse_positions(suffix(job, states[k], k), pcm[2*a:], name)
        assert -45 < cents(phase, 1, 64) < -43
        assert abs(cents(phase, b-a, 64)) < 1e-6
        assert max(abs(level(y, t)-level(x, t)) for t in range(a+480, b+2400, 240)) < 1.
        results = [pcm_cents(y, t, 64) for t in (a+960, b+1200)]
        print(name, v, k, "PCM cents", *(round(d, 2) for d, _ in results), flush=True)
        assert all(conf > .95 for _, conf in results)
        assert -50 < results[0][0] < -25 and abs(results[1][0]) < 3
    if not v:
        probe(job, states, name)
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        matched(root/f"{name}-full.wav", mixes)
        clips = [[], []]
        for k in (11, 25):
            a = states[k]["frame"]-origin
            for clip, stem in zip(clips, (x, y)):
                part = list(stem[a-12000:a+19200])
                for i in range(240):
                    part[i] = round(part[i]*i/240)
                    part[-1-i] = round(part[-1-i]*i/240)
                if clip:
                    clip.extend([0]*12000)
                clip.extend(part)
        matched(root/f"{name}-pickups.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
