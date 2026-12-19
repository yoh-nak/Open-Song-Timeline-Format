"""Measure terminal voicing and the contribution of the exhalation in a duet."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_front_i import db, encode, matched, pcm_cents, previous, PROFILES, read_stem, render, samples, suffix
from check_high_i import take, transpose

BASE = ["--phrase-v6", "--timed-vibrato", "--final-breath"]
CASES = [(key, swap) for key in (0, 5) for swap in (False, True)]


def prepare(args):
    root, key, swap, label = args
    folder = root/f"{key}{'-swap' if swap else ''}"
    source = (root/("edit.ostf" if label in ("partial", "fresh") else f"bird-{key}.ostf")).read_bytes()
    prior = folder/"new" if label == "partial" else None
    flags = BASE if label == "old" else BASE+["--breath-fade"]
    modes = take(source, folder/label, flags, swap, prior)
    assert modes == (["partial", "reused"] if prior else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    for key in (0, 5):
        (root/f"bird-{key}.ostf").write_bytes(transpose(key))
    data = json.loads(transpose(5))
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 1
    (root/"edit.ostf").write_bytes(encode(data))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, k, swap, label) for k, swap in CASES for label in ("old", "new")]))
        list(pool.map(prepare, [(root, 5, False, label) for label in ("partial", "fresh")]))


def probe(entry, name, midi):
    job, pcm, states = entry
    part = suffix(job, states[35], 35)
    caps, profile = job["capabilities"], PROFILES[name]
    phase, noise = [], []
    pulse, air = continuous.glottal_pulse, continuous._release_air

    def source(position, *args):
        phase.append(position)
        return pulse(position, *args)

    def release(amount, pressure, sample):
        noise.append(sample)
        return air(amount, pressure, sample)

    with patch.object(continuous, "glottal_pulse", source), patch.object(continuous, "_release_air", release):
        result = render(part, caps, profile)
    raw = base64.b64decode(result["audio"])
    assert raw == pcm[2*(states[35]["frame"]-job["pcm"]["startFrame"]):]
    assert result["checkpoints"] == states[35:]
    with patch.object(continuous, "_release_air", lambda *args: 0.):
        muted = samples(base64.b64decode(render(part, caps, profile)["audio"]))
    end = part["pcm"]["frameCount"]
    wave = samples(raw)
    # The existing resonator rings into the declared 10 ms tail.
    assert end == 43636 and len(phase) == len(wave) and len(noise) == 2880
    assert len(wave) == end+480 and any(wave[end:]) and wave[-1] == 0
    tail = wave[end-480:end]
    delta = [x-y for x, y in zip(tail, muted[end-480:end])]
    cents, correlation = pcm_cents(wave, end-1920, midi)
    assert correlation > .95
    return (phase, noise), (db(tail), db(delta), cents)


def controls(job, states, name):
    for mode in ("short", "curve"):
        part = suffix(job, states[35], 35)
        event = part["phonemes"][0]
        target = event["resolvedNoteId"]
        if mode == "short":
            note = next(n for n in part["notes"] if n["id"] == target)
            note["endFrame"] = event["endFrame"] = event["startFrame"]+19200
            part["pcm"]["frameCount"] = 19200
        else:
            part["pitchCurves"].append(dict(targetNoteId=target, interpolation="linear",
                points=[dict(frame=event["startFrame"], value=0), dict(frame=event["endFrame"], value=35)]))
        a, b = [render(part, dict(job["capabilities"], breathFade=on), PROFILES[name]) for on in (False, True)]
        assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]


def measure(args):
    root, key, swap = args
    folder = root/f"{key}{'-swap' if swap else ''}"
    matched(folder/"duet-ab.wav", [read_stem(folder/label/"mix.wav") for label in ("old", "new")])
    rows = []
    for v in range(2):
        name = "compact" if swap != bool(v) else "extended"
        entries = [previous(folder/label, v) for label in ("old", "new")]
        (old, raw, points), (job, pcm, states) = entries
        assert points == states and not job["unsupported"]
        assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
        assert job["capabilities"]["engineId"] != old["capabilities"]["engineId"]
        assert job["capabilities"]["breathFade"]
        origin = job["pcm"]["startFrame"]
        assert origin == 24923 and len(raw) == len(pcm) == 2*360292
        assert job["phonemes"][35]["symbol"] == "o"
        x, y = samples(raw), samples(pcm)
        assert x[:359812-2880] == y[:359812-2880]
        assert not any(y[276099-origin:277099-origin])
        matched(folder/f"{name}-ab.wav", [list(x), list(y)])
        (source, a), (changed, b) = [probe(e, name, 62+key) for e in entries]
        assert source == changed
        print(key, swap, name, a, b, flush=True)
        assert b[0] < a[0]-3 and b[1] > a[1]+2
        if key == 0 and not swap:
            controls(deepcopy(job), states, name)
        rows.append(dict(key=key, swap=swap, singer=name, old=a, new=b))
    return rows


def verify(root):
    for v in range(2):
        assert previous(root/"5/partial", v) == previous(root/"5/fresh", v)
    assert (root/"5/partial/mix.wav").read_bytes() == (root/"5/fresh/mix.wav").read_bytes()
    assert (root/"5/new/mix.wav").read_bytes() != (root/"5/fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(measure, [(root, k, swap) for k, swap in CASES]))
    (root/"levels.json").write_bytes(encode(dict(columns=["totalDbfs", "mutingDifferenceDbfs", "cents"], rows=rows)))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
