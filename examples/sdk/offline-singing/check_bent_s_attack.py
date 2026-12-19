"""Render opposite bends on the same post-s vowel and compare synchronized stems."""
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys

from check_s_attack_balance import (BALANCED, check, encode, matched, peak, previous,
                                    pulse_positions, read_stem, samples, score, suffix, take)
from continuous import _sustain_curve_weight

FLAGS = BALANCED+["--bent-s-attack"]


def source(edit):
    data = json.loads(score())
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        n = clip["notes"][12]
        start = n["start"]
        curves = clip["vocalPerformances"][0]["pitchCurves"]
        bend = -30 if v else (24 if edit else 30)
        curves.append(dict(id=n["id"]+".bend", targetNoteId=n["id"], unit="cents",
                           interpolation="linear", points=[dict(at=start, value=0),
                           dict(at=start+96, value=bend), dict(at=start+224, value=0)]))
        curves.sort(key=lambda c: c["points"][0]["at"])
    return encode(data)


def prepare(args):
    root, label = args
    flags = BALANCED if label.startswith("old") else FLAGS
    assert take(source(label == "fresh"), root/label, flags, label.endswith("swap")) == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(source(False))
    (root/"edit.ostf").write_bytes(source(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label) for label in ("old", "new", "old-swap", "new-swap", "fresh")]))
    assert take(source(True), root/"partial", FLAGS, False, root/"new") == ["partial", "reused"]


def guards():
    def weight(points, mode="linear"):
        return _sustain_curve_weight(dict(interpolation=mode, points=[
            dict(frame=f, value=v) for f, v in points]), 0, 40)

    assert weight([(0, 0), (4000, 30)]) == weight([(0, 0), (1920, 14.4), (2000, 100)]) == 1
    assert 0 < weight([(0, 0), (4000, 50)]) < 1
    assert not weight([(0, 0), (480, 12)])
    assert not weight([(1, 0), (4000, 30)])
    assert not weight([(0, 4), (4000, 30)])
    assert not weight([(0, 0), (4000, 30)], "step")


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert not job["unsupported"] and points == states
    assert job["capabilities"]["bentSAttack"] and old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    origin = job["pcm"]["startFrame"]
    edge = states[19]["frame"]-origin
    assert states[18]["frame"] < states[19]["frame"] == job["notes"][12]["startFrame"]
    x, y = samples(raw), samples(pcm)
    assert check(x, y, edge)
    print(name, v, "5 ms change", round(peak(x, edge), 3), round(peak(y, edge), 3), flush=True)
    phases = [pulse_positions(suffix(j, states[19], 19), data[2*edge:], name)
              for j, data in ((old, raw), (job, pcm))]
    assert phases[0] == phases[1]
    ph = phases[1]
    for i in range(1, 4001):
        midi = 69+12*math.log2(((ph[i]-ph[i-1]) % 1)*48000/440)
        assert abs((midi-job["notes"][12]["midi"])*100-(-1)**v*30*i/4000) < 1e-6
    if not v:
        start = states[17]["frame"]-origin
        stop = job["phonemes"][21]["endFrame"]-origin
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        print(name, "mix", *(round(peak(z, edge), 3) for z in mixes), flush=True)
        matched(root/f"{name}-full.wav", mixes)
        for label, pair in (("lead", (x, y)), ("mix", mixes)):
            clips = [list(z[start:stop]) for z in pair]
            for z in clips:
                for i in range(240):
                    z[i] = round(z[i]*i/240)
                    z[-1-i] = round(z[-1-i]*i/240)
            matched(root/f"{name}-{label}.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(target)
    guards()
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
