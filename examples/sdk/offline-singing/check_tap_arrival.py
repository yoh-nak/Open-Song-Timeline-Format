"""Check Spanish and Japanese tap releases and resumes at the vowel."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys
from unittest.mock import patch

import continuous

from check_me_ire import (BALANCED, PROFILES, level, matched, previous, pulse_positions,
                          read_stem, render, samples, score, suffix, take)

ON = BALANCED+["--tap-arrival"]


def prepare(args):
    root, label = args
    flags = BALANCED if label.startswith("old") else ON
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


def excess(x, edge):
    return max(level(x, edge+t*48) for t in range(-5, 16))-level(x, edge+55*48)


def sweep(job, states, name):
    # Hold checkpoint layout and phase fixed. These internal vowel probes
    # alter only the engine input, not the bilingual host score.
    probe = deepcopy(suffix(job, states[16], 16))
    probe["phonemes"] = probe["phonemes"][:2]
    probe["pcm"]["frameCount"] = probe["phonemes"][-1]["endFrame"]-probe["pcm"]["startFrame"]
    edge = states[17]["frame"]-states[16]["frame"]
    changed = 0
    for vowel in "aeiou":
        probe["phonemes"][1]["symbol"] = vowel
        for midi in (55, 60, 64, 67, 69, 72, 76):
            probe["notes"][10]["midi"] = midi
            with patch.object(continuous, "_settle_tap_arrival", lambda *args: None):
                dry = render(probe, job["capabilities"], PROFILES[name])
            wet = render(probe, job["capabilities"], PROFILES[name])
            assert dry["checkpoints"] == wet["checkpoints"]
            x, y = (samples(base64.b64decode(reply["audio"])) for reply in (dry, wet))
            if x != y:
                assert excess(x, edge) > 0 and 0 <= excess(y, edge) <= excess(x, edge)
                assert x[:edge-480] == y[:edge-480] and x[edge+1728:] == y[edge+1728:]
                changed += 1
    assert 0 < changed < 35
    print(name, changed, "of 35 internal probes changed", flush=True)


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert not job["unsupported"]
    before, after = old["capabilities"], job["capabilities"]
    assert before["engineId"] != after["engineId"]
    assert after["range"]["stateFormat"] == before["range"]["stateFormat"]+"+tap-arrival/1"
    assert after["timing"]["lookaheadFrames"] == before["timing"]["lookaheadFrames"]+3552
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    origin = job["pcm"]["startFrame"]
    edge = states[17]["frame"]-origin
    x, y = samples(raw), samples(pcm)
    assert x[:edge-480] == y[:edge-480] and x[edge+1728:] == y[edge+1728:]
    assert all(abs(b) <= abs(a) for a, b in zip(x[edge-480:edge+1728], y[edge-480:edge+1728]))
    assert [job["phonemes"][k]["symbol"] for k in (16, 17, 23, 24)] == ["ɾ", "e", "ɾ", "a"]
    if swap and v:
        assert raw == pcm
    else:
        assert excess(y, edge) < excess(x, edge)
    print(name, v, "tap peak above body", *(round(excess(z, edge), 3) for z in (x, y)), flush=True)
    offset = states[16]["frame"]-origin
    assert pulse_positions(suffix(old, points[16], 16), raw[2*offset:], name) == pulse_positions(
        suffix(job, states[16], 16), pcm[2*offset:], name)
    for k in (17, 24):
        part = suffix(job, states[k], k)
        reply = render(part, after, PROFILES[name])
        assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-origin):]
        assert reply["checkpoints"] == states[k:]
    if not v:
        sweep(job, states, name)
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        print(name, "duet", *(round(excess(z, edge), 3) for z in mixes), flush=True)
        matched(root/f"{name}-full.wav", mixes)
        left, right = states[11]["frame"]-origin, job["phonemes"][24]["endFrame"]-origin
        clips = [list(t[left:right]) for t in (x, y)]
        for clip in clips:
            for i in range(240):
                clip[i] = round(clip[i]*i/240)
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"{name}-lead.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
