"""Check rising and falling connected vowels against phrase-v2 at two registers."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys

from check_direct_vowels import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, encode,
                                 pair, pulse_positions, render, samples, suffix, vowels)
from check_phrase_level import read_stem
from negotiate import _mix_pcm, _mix_plan, _project_score


def score(case):
    data = json.loads(vowels(16 if case == "rest" else 0))
    data["song"]["title"] = data["lyrics"]["phrases"][0]["text"]
    if case == "rise":
        for track in data["tracks"]:
            notes = track["clips"][0]["notes"][3:]
            for note, pitch in zip(notes, reversed([n["pitch"] for n in notes])):
                note["pitch"] = pitch
    return encode(data)


def measure(result, name, smooth):
    job, states, pcm = result
    phase = pulse_positions(job, pcm, name)
    x = samples(pcm)
    assert len(phase) == len(x) == 65280

    def midi(i):
        return 69+12*math.log2(((phase[i]-phase[i-1]) % 1)*48000/440)

    steps, levels, envelope = [], [], []
    weights = [math.sin(math.pi*i/1439)**2 for i in range(1440)]
    for i in (8, 9, 10):
        event = job["phonemes"][i]
        edge = event["startFrame"]-job["pcm"]["startFrame"]
        left, right = [n["midi"] for n in job["notes"][i-5:i-3]]
        pitch = [midi(t) for t in range(edge-2880, edge+241)]
        assert abs(pitch[0]-left) < .001 and abs(midi(edge)-right) < .001
        delta = [b-a for a, b in zip(pitch, pitch[1:])]
        step = max(map(abs, delta))*100
        steps.append(round(step, 3))
        if smooth:
            assert step < .18 and all(d*(right-left) >= -1e-8 for d in delta)
            part = suffix(job, states[i], i)
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
            assert reply["checkpoints"] == states[i:]
        else:
            assert abs(step-100*abs(right-left)) < .001
        windows = [db(x[t:t+480]) for t in range(edge-2880, edge+960, 480)]
        levels.append(round(max(abs(b-a) for a, b in zip(windows, windows[1:])), 2))
        # A 10 ms box may include barely one cycle on the low part.
        # Recheck with a 30 ms Hann-weighted power window at 5 ms hops.
        power = [10*math.log10(sum(w*y*y for w, y in zip(weights, x[t-720:t+720], strict=True)))
                 for t in range(edge-2880, edge+961, 240)]
        envelope.append(round(max(abs(b-a) for a, b in zip(power, power[1:])), 2))
    return steps, levels, envelope


def check(args):
    root, case, name = args
    command = COMPACT if name == "compact" else EXTENDED
    caps = [capabilities(command+[flag]) for flag in ("--phrase-v2", "--phrase-v3")]
    assert caps[1] == capabilities(command+["--phrase-v2", "--syllable-slide", "--vowel-blend", "--vowel-level"])
    requests, _ = _project_score((root/f"{case}.ostf").read_bytes(), (), None, False)
    stems = [pair(r, caps, name) for r in requests]
    for old, new in stems:
        for key in ("phonemes", "notes", "pitchCurves", "tempos", "pcm", "units", "sourceSha256"):
            assert old[0][key] == new[0][key]
        if case == "rest":
            assert old[2] == new[2]
            continue
        a, b = measure(old, name, False), measure(new, name, True)
        print(name, case, new[0]["voice"]["id"], a, b, flush=True)
    if case == "rest":
        return
    mixes = []
    for voices in zip(*stems, strict=True):
        plan = _mix_plan([(None, v[0]) for v in voices])
        mixes.append(samples(_mix_pcm(plan, voices)))
    for label, takes in (("duet", mixes), ("lead", [samples(r[2]) for r in stems[0]])):
        path = root/f"{case}-{name}-{label}.wav"
        compare(path, takes)
        audio = read_stem(path)
        assert len(audio) == 154560 and abs(db(audio[:65280])-db(audio[-65280:])) < .001


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    cases = ("fall", "rise", "rest")
    for case in cases:
        (root/f"{case}.ostf").write_bytes(score(case))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(root, case, name) for case in cases for name in ("compact", "extended")]))
