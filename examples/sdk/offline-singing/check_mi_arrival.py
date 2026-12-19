"""Level the lip opening in Spanish mi and retain the Japanese なみ control."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys
from unittest.mock import patch

import continuous

from check_pickup_slide import (ON, PROFILES, cents, level, matched, pcm_cents, previous,
                                pulse_positions, read_stem, render, samples, score, suffix, take)

BALANCED = ON+["--mi-arrival"]


def prepare(args):
    root, label, before, after, fixture = args
    flags = before if label.startswith("old") else after
    modes = take(fixture(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root, before=ON, after=BALANCED, fixture=score):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(fixture(False))
    (root/"edit.ostf").write_bytes(fixture(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ("old", "new", "old-swap", "new-swap", "fresh")
        list(pool.map(prepare, [(root, label, before, after, fixture) for label in labels]))
    modes = take(fixture(True), root/"partial", after, False, root/"new")
    assert modes == ["partial", "reused"]


def peak(x, edge):
    return max(level(x, edge+t*48) for t in range(-18, 23))-level(x, edge+55*48)


def sweep(job, states, name):
    # Keep the nasal checkpoint constant while probing the receiving pitch.
    probe = deepcopy(suffix(job, states[25], 25))
    probe["phonemes"] = probe["phonemes"][:2]
    probe["pcm"]["frameCount"] = probe["phonemes"][-1]["endFrame"]-probe["pcm"]["startFrame"]
    edge = states[26]["frame"]-states[25]["frame"]
    changed = 0
    for midi in (48, 55, 57, 60, 62, 64, 65, 67, 69, 72, 76, 79):
        probe["notes"][15]["midi"] = midi
        with patch.object(continuous, "_settle_voiced_arrival", lambda *args, **kwargs: None):
            dry = render(probe, job["capabilities"], PROFILES[name])
        wet = render(probe, job["capabilities"], PROFILES[name])
        assert dry["checkpoints"] == wet["checkpoints"]
        x, y = (samples(base64.b64decode(r["audio"])) for r in (dry, wet))
        if x != y:
            changed += 1
            assert 0 < peak(y, edge) < peak(x, edge)
    assert 0 < changed < 12
    print(name, changed, "changed of 12", flush=True)


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    before, after = old["capabilities"], job["capabilities"]
    assert not job["unsupported"] and before["engineId"] != after["engineId"]
    assert after["range"]["stateFormat"] == before["range"]["stateFormat"]+"+mi-arrival/1"
    assert after["timing"]["lookaheadFrames"] == before["timing"]["lookaheadFrames"]+4224
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    origin = job["pcm"]["startFrame"]
    a, edge = (states[k]["frame"]-origin for k in (25, 26))
    x, y = samples(raw), samples(pcm)
    assert [job["phonemes"][k]["symbol"] for k in (2, 3, 25, 26)] == ["m", "i", "m", "i"]
    assert x[:edge-1152] == y[:edge-1152] and x[edge+1440:] == y[edge+1440:]
    assert not any(y[a-1000:a])
    assert all(abs(b) <= abs(a) for a, b in zip(x[edge-1152:edge+1440], y[edge-1152:edge+1440]))
    assert 0 < peak(y, edge) < 1 < peak(x, edge)
    phase = pulse_positions(suffix(job, states[25], 25), pcm[2*a:], name)
    assert phase == pulse_positions(suffix(old, points[25], 25), raw[2*a:], name)
    assert abs(cents(phase, edge-a, 64)) < 1e-6
    pitch, confidence = pcm_cents(y, edge+1200, 64)
    assert confidence > .95 and abs(pitch) < 1
    print(name, v, "peak dB", *(round(peak(z, edge), 3) for z in (x, y)), "cents", round(pitch, 3), flush=True)
    reply = render(suffix(job, states[26], 26), after, PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
    assert reply["checkpoints"] == states[26:]
    if not v:
        sweep(job, states, name)
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        print(name, "mix", *(round(peak(z, edge), 3) for z in mixes), flush=True)
        matched(root/f"{name}-full.wav", mixes)
        clips = [list(t[a-12000:states[31]["frame"]-origin]) for t in (x, y)]
        for clip in clips:
            for i in range(240):
                clip[i] = round(clip[i]*i/240)
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"{name}-mi.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
