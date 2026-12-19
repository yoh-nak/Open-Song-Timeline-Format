"""Bilingual nasal transitions with both singer assignments and a local pitch edit."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_phrase_v4 import (NEW, PROFILES, db, matched, previous, read_stem, render,
                             samples, source, suffix, take, whole)
from check_phrase_v2 import encode
from check_pulse_phase import pulse_positions

BODY = NEW+["--nasal-body"]


def score(edit=False):
    data = json.loads(source())
    if edit:
        data["tracks"][0]["clips"][0]["notes"][15]["pitch"] += 1
    return encode(data)


def prepare(args):
    root, label = args
    flags = NEW if label.startswith("old") else BODY
    modes = take(score(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score())
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label) for label in ("old", "new", "old-swap", "new-swap", "fresh")]))
    assert take(score(True), root/"partial", BODY, False, root/"new") == ["partial", "reused"]


def sweep(job, states, name, direction):
    # Internal filter probes only. Keep the full host score separate.
    from copy import deepcopy
    from unittest.mock import patch
    import continuous
    part = deepcopy(suffix(job, states[25], 25))
    part["phonemes"] = part["phonemes"][:3]
    origin = part["pcm"]["startFrame"]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-origin
    a, b = [t["frame"]-origin for t in states[26:28]]
    for midi in (65, 66, 67, 68, 69):
        part["notes"][15]["midi"] = midi
        part["notes"][16]["midi"] = midi+direction
        pair = []
        for active in (False, True):
            caps = job["capabilities"]
            # Keep the checkpoint codec fixed while disabling just the pole shift.
            fn = continuous._nasal_body if active else lambda *args: 0.
            with patch.object(continuous, "_nasal_body", fn):
                reply = render(part, caps, PROFILES[name])
            pair.append(samples(base64.b64decode(reply["audio"])))
        x, y = pair
        if midi in (65, 69):
            assert x == y
        else:
            print(name, midi, direction, round(whole(x, a, b), 3), round(whole(y, a, b), 3), flush=True)
            assert whole(y, a, b) < whole(x, a, b)
            assert db(y[a:a+960]) < db(y[a-1920:a-960])


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, _ = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert job["capabilities"]["range"]["stateFormat"] == old["capabilities"]["range"]["stateFormat"]+"+nbody/1"
    assert not job["unsupported"]
    assert all(job[k] == old[k] for k in ("notes", "units", "phonemes", "pitchCurves", "pcm"))
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    origin = job["pcm"]["startFrame"]
    a, b = [t["frame"]-origin for t in states[26:28]]
    x, y = samples(raw), samples(pcm)
    assert x[:states[25]["frame"]-origin] == y[:states[25]["frame"]-origin]
    assert max(map(abs, y)) < 32767
    print(name, v, "full", round(whole(x, a, b), 3), round(whole(y, a, b), 3), flush=True)
    assert whole(y, a, b) < whole(x, a, b)
    assert db(y[a:a+960]) < db(y[a-1920:a-960])-2
    assert pulse_positions(old, raw, name) == pulse_positions(job, pcm, name)
    for k in (26, 27):
        part = suffix(job, states[k], k)
        reply = render(part, job["capabilities"], PROFILES[name])
        offset = states[k]["frame"]-origin
        assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
        assert reply["checkpoints"] == states[k:]
    sweep(job, states, name, -7 if v else 5)
    if not v:
        start = states[22]["frame"]-origin
        stop = states[28]["frame"]-origin
        pair = [list(z[start:stop]) for z in (x, y)]
        for z in pair:
            for i in range(240):
                z[i] = round(z[i]*i/240)
                z[-1-i] = round(z[-1-i]*i/240)
        matched(root/(name+"-mano.wav"), pair)
        matched(root/(name+"-mix.wav"), [read_stem(root/(label+tag)/"mix.wav") for label in ("old", "new")])


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
