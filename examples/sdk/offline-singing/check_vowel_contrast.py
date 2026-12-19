"""Compare mid-front vowel colour in a Japanese/Spanish duet."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_bent_s_attack import (FLAGS, matched, previous, pulse_positions, read_stem,
                                 samples, source, suffix, take)
from check_s_attack_balance import PROFILES, encode, render

ON = FLAGS+["--clarify-e"]


def score(edit):
    data = json.loads(source(False, True))
    if edit:
        data["tracks"][0]["clips"][0]["notes"][3]["pitch"] -= 1
    return encode(data)


def prepare(args):
    root, label = args
    flags = FLAGS if label.startswith("old") else ON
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
    assert modes == ["full", "reused"]
    later_edit(root)


def later_edit(root):
    # The early edit rendered the whole lead. Change a later pitch
    # knot as well to exercise a checkpoint restart.
    data = source(True, True)
    (root/"late.ostf").write_bytes(data)
    modes = take(data, root/"late", ON, False, root/"new")
    assert modes == ["partial", "reused"]
    modes = take(data, root/"late-fresh", ON, False)
    assert modes == ["full", "full"]


def spectrum(x, mid):
    # 60 ms Hann window, Goertzel bins at 1/0.060 Hz. Use relative
    # band energies so that simply making a vowel louder cannot help.
    window = [v*(.5-.5*math.cos(math.tau*i/2879)) for i, v in enumerate(x[mid-1440:mid+1440])]
    power = 1440*sum(v*v for v in window)
    bands = []
    for lo, hi in ((150, 650), (650, 1150), (1150, 1650), (1650, 2500), (2500, 3500)):
        energy = 0.
        for k in range(lo*60//1000, hi*60//1000):
            a = 2*math.cos(math.tau*k/2880)
            p = q = 0.
            for v in window:
                p, q = v+a*p-q, p
            energy += p*p+q*q-a*p*q
        bands.append(10*math.log10(energy/power))
    return bands


def sweep(job, states, name):
    probe = deepcopy(suffix(job, states[7], 7))
    probe["phonemes"] = probe["phonemes"][:1]
    probe["pcm"]["frameCount"] = probe["phonemes"][0]["endFrame"]-probe["pcm"]["startFrame"]
    probe["pitchCurves"] = []
    for midi in (48, 55, 60, 64, 67, 69, 72, 76, 81, 84):
        probe["notes"][3]["midi"] = midi
        pair = []
        for enabled in (False, True):
            reply = render(probe, dict(job["capabilities"], clarifyE=enabled), PROFILES[name])
            pair.append(samples(base64.b64decode(reply["audio"])))
        x, y = pair
        assert x != y and max(map(abs, y)) < 32767
        assert abs(10*math.log10(sum(t*t for t in y)/sum(t*t for t in x))) < .2


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert not job["unsupported"] and points == states
    assert job["capabilities"]["clarifyE"] and old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert previous(root/"late", v) == previous(root/"late-fresh", v)
    origin = job["pcm"]["startFrame"]
    event = job["phonemes"][7]
    assert event["symbol"] == "e"
    a, b = event["startFrame"]-origin, event["endFrame"]-origin
    x, y = samples(raw), samples(pcm)
    assert x[:a+576] == y[:a+576] and x[b-576:] == y[b-576:]
    assert max(map(abs, y[a:b])) < 32767
    delta = 10*math.log10(sum(t*t for t in y[a:b])/sum(t*t for t in x[a:b]))
    others = [spectrum(x, (e["startFrame"]+e["endFrame"])//2-origin)
              for e in job["phonemes"] if e["symbol"] in ("i", "a", "o")]
    assert len(others) == 20
    distances = []
    for z in (x, y):
        center = spectrum(z, (a+b)//2)
        distances.append(min(math.dist(center, other) for other in others))
    print(name, v, "nearest", *(round(d, 3) for d in distances), "dB change", round(delta, 4), flush=True)
    assert distances[1] > distances[0] and abs(delta) < .2
    phases = [pulse_positions(suffix(j, states[7], 7), data[2*a:], name)
              for j, data in ((old, raw), (job, pcm))]
    assert phases[0] == phases[1]
    if not v:
        sweep(job, states, name)
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        matched(root/f"{name}-full.wav", mixes)
        start = states[0]["frame"]-origin
        stop = job["phonemes"][10]["endFrame"]-origin
        for label, pair in (("lead", (x, y)), ("mix", mixes)):
            clips = [list(z[start:stop]) for z in pair]
            for z in clips:
                for i in range(240):
                    z[i] = round(z[i]*i/240)
                    z[-1-i] = round(z[-1-i]*i/240)
            matched(root/f"{name}-{label}.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    for edited, fresh in (("partial", "fresh"), ("late", "late-fresh")):
        mix = (target/edited/"mix.wav").read_bytes()
        assert mix == (target/fresh/"mix.wav").read_bytes()
        assert mix != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
