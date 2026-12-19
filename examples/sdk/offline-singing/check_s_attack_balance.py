"""Compare post-s vowel attacks in isolated probes, stems and a bilingual duet."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_ma_release import (ON, PROFILES, level, matched, previous, pulse_positions, read_stem,
                              render, samples, score, suffix, take)
from check_phrase_v2 import encode
from continuous import _balance_s_attack
from duet_preview import save

BALANCED = ON+["--s-attack-balance"]


def source(edit):
    data = json.loads(score())
    if edit:
        data["tracks"][0]["clips"][0]["notes"][12]["pitch"] += 1
    return encode(data)


def prepare(args):
    root, label = args
    flags = ON if label.startswith("old") else BALANCED
    modes = take(source(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(source(False))
    (root/"edit.ostf").write_bytes(source(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label) for label in ("old", "new", "old-swap", "new-swap", "fresh")]))
    assert take(source(True), root/"partial", BALANCED, False, root/"new") == ["partial", "reused"]


def peak(x, edge):
    return max(abs(level(x, t+240)-level(x, t)) for t in range(edge-480, edge+960, 48))


def check(x, y, edge):
    assert x[:edge+49] == y[:edge+49] and x[edge+1439:] == y[edge+1439:]
    if x == y:
        return 0
    assert peak(y, edge) < peak(x, edge)
    assert all(abs(v) <= abs(u) for u, v in zip(x[edge:edge+1440], y[edge:edge+1440]))
    return 1


def sweep(job, states, name):
    probe = deepcopy(suffix(job, states[18], 18))
    probe["phonemes"] = probe["phonemes"][:2]
    origin = probe["pcm"]["startFrame"]
    probe["pcm"]["frameCount"] = probe["phonemes"][-1]["endFrame"]-origin
    edge = states[19]["frame"]-origin
    changed = 0
    for symbol in "aeiou":
        probe["phonemes"][1]["symbol"] = symbol
        for midi in (50, 57, 60, 64, 67, 69, 72, 76):
            probe["notes"][12]["midi"] = midi
            pair = []
            for enabled in (False, True):
                caps = dict(job["capabilities"], sAttackBalance=enabled)
                reply = render(probe, caps, PROFILES[name])
                pair.append(samples(base64.b64decode(reply["audio"])))
            changed += check(*pair, edge)
    print(name, "internal probes", changed, "changed", 40-changed, "identical", flush=True)
    assert changed
    for n, amp in ((1920, 8000), (2880, 1500)):
        data = bytearray(amp.to_bytes(2, "little")*n)
        old = bytes(data)
        _balance_s_attack(data, 0, n)
        assert data == old
    for case in ("curve", "private", "gap"):
        part = deepcopy(probe)
        vowel = part["phonemes"][1]
        if case == "curve":
            part["pitchCurves"].append(dict(targetNoteId=vowel["resolvedNoteId"],
                                            interpolation="linear", points=[dict(frame=vowel["startFrame"], value=0)]))
        elif case == "private":
            vowel["namespace"] = "private"
        else:
            part["phonemes"][0]["endFrame"] -= 1
        pair = [render(part, dict(job["capabilities"], sAttackBalance=flag), PROFILES[name])["audio"]
                for flag in (False, True)]
        assert pair[0] == pair[1], case


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert not job["unsupported"] and points == states
    assert job["capabilities"]["sAttackBalance"] and old["capabilities"]["engineId"] != job["capabilities"]["engineId"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    origin = job["pcm"]["startFrame"]
    edge = states[19]["frame"]-origin
    x, y = samples(raw), samples(pcm)
    assert check(x, y, edge)
    print(name, v, "5 ms change", round(peak(x, edge), 3), round(peak(y, edge), 3), flush=True)
    assert pulse_positions(old, raw, name) == pulse_positions(job, pcm, name)
    for k in (18, 19):
        part = suffix(job, states[k], k)
        reply = render(part, job["capabilities"], PROFILES[name])
        offset = states[k]["frame"]-origin
        assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
        assert reply["checkpoints"] == states[k:]
    if not v:
        sweep(job, states, name)
        start = states[17]["frame"]-origin
        stop = job["phonemes"][21]["endFrame"]-origin
        for label, pair in (("lead", (x, y)), ("mix", [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")])):
            assert peak(pair[1], edge) < peak(pair[0], edge)
            clips = [list(z[start:stop]) for z in pair]
            for z in clips:
                for i in range(240):
                    z[i] = round(z[i]*i/240)
                    z[-1-i] = round(z[-1-i]*i/240)
            matched(root/f"{name}-{label}.wav", clips)
        previews = [save(root/(p+tag), recover_unison=True) for p in ("old", "new")]
        assert peak(previews[1], edge) < peak(previews[0], edge)
        print(name, "preview", *(round(peak(z, edge), 3) for z in previews), flush=True)
        matched(root/f"{name}-preview.wav", previews)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if sys.argv[2:] != ["--verify"]:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
