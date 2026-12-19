"""Check the /i m a/ release in a three-line duet and internal pitch sweeps."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys

from check_mano import (BODY, PROFILES, matched, previous, pulse_positions, read_stem, render,
                        samples, score, suffix, take)
from check_oi_handoff import level

ON = BODY+["--ma-release"]


def prepare(args):
    root, label = args
    flags = BODY if label.startswith("old") else ON
    modes = take(score(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score())
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label) for label in ("old", "new", "old-swap", "new-swap", "fresh")]))
    assert take(score(True), root/"partial", ON, False, root/"new") == ["partial", "reused"]


def step(x, edge):
    levels = [level(x, t) for t in range(edge-40*48, edge+12*48, 48)]
    return max(abs(q-p) for p, q in zip(levels, levels[5:]))


def check_release(x, y, edge):
    assert x[:edge-38*48] == y[:edge-38*48] and x[edge-6*48:] == y[edge-6*48:]
    assert max(map(abs, y)) < 32767
    if x == y:
        return 0
    assert step(y, edge) < step(x, edge)
    assert level(y, edge-32*48) < level(y, edge)-3
    return 1


def sweep(job, states, name):
    part = deepcopy(suffix(job, states[23], 23))
    part["phonemes"] = part["phonemes"][:3]
    origin = part["pcm"]["startFrame"]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-origin
    changed = 0
    for midi in range(60, 76):
        part["notes"][14]["midi"] = midi
        part["notes"][15]["midi"] = midi+3
        pair = []
        for active in (False, True):
            caps = dict(job["capabilities"], maRelease=active)
            reply = render(part, caps, PROFILES[name])
            pair.append(samples(base64.b64decode(reply["audio"])))
        changed += check_release(*pair, states[25]["frame"]-origin)
    print(name, "internal probes", changed, "changed", 16-changed, "identical", flush=True)
    assert 0 < changed < 16


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert not job["unsupported"] and points == states
    assert job["capabilities"]["maRelease"] and old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    origin = job["pcm"]["startFrame"]
    edge = states[25]["frame"]-origin
    x, y = samples(raw), samples(pcm)
    assert check_release(x, y, edge)
    print(name, v, "5 ms change", round(step(x, edge), 4), round(step(y, edge), 4), flush=True)
    assert pulse_positions(old, raw, name) == pulse_positions(job, pcm, name)
    for k in (24, 25):
        part = suffix(job, states[k], k)
        reply = render(part, job["capabilities"], PROFILES[name])
        offset = states[k]["frame"]-origin
        assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
        assert reply["checkpoints"] == states[k:]
    if not v:
        sweep(job, states, name)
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
