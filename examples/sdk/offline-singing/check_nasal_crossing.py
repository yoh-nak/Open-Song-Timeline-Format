"""Separate local pitch estimation, excitation and nasal resonance on descending /n/."""
import base64
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_mi_arrival import level
from check_nasal_slope import (PLAIN, PROFILES, phase_pitch, generate, local_pitch, matched,
                              previous, read_stem, render, samples, suffix)

BASE = PLAIN+["--nasal-slope"]


def trace(job, pcm, states, name, k, *, interval=(67, 60), raw_drive=False):
    phases, drive = [], []
    pulse = continuous.glottal_pulse

    def observe(t, *args):
        phases.append(t)
        drive.append(pulse(t, *args))
        return drive[-1]

    part = suffix(job, states[k], k)
    a = part["pcm"]["startFrame"]-job["pcm"]["startFrame"]
    length = states[k+1]["frame"]-states[k]["frame"]
    notes = {n["id"]: n["midi"] for n in job["notes"]}
    left, right = [notes[job["phonemes"][i]["resolvedNoteId"]] for i in (k-1, k)]
    assert (left, right) == interval
    assert [p["symbol"] for p in part["phonemes"][:2]] == ["n", "o"]
    with patch.object(continuous, "glottal_pulse", observe):
        result = render(part, job["capabilities"], PROFILES[name])
    assert base64.b64decode(result["audio"]) == pcm[2*a:]
    assert result["checkpoints"] == states[k:]
    times = range(480, length-359, 240)

    def errors(x):
        values = []
        for i in times:
            estimate = local_pitch(x, i, left+(right-left)*i/length)
            assert estimate is not None
            values.append(estimate-phase_pitch(phases, i))
        return values

    sine = errors([10000*math.sin(math.tau*t) for t in phases[:length+240]])
    source = drive[:length+240] if raw_drive else errors([10000*v for v in drive[:length+240]])
    output = errors(samples(pcm[2*a:]))
    return phases[:length+1], sine, source, output


def rms(x):
    return math.sqrt(sum(v*v for v in x)/len(x))


def verify(args):
    root, swap = args
    tag = "-swap" if swap else ""
    name = "extended" if swap else "compact"
    old, raw, points = previous(root/("old"+tag), 1)
    job, pcm, states = previous(root/("new"+tag), 1)
    before, after = old["capabilities"], job["capabilities"]
    assert before["engineId"] != after["engineId"] and not job["unsupported"]
    assert before["range"] == after["range"] and before["timing"] == after["timing"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert previous(root/("old"+tag), 0)[1] == previous(root/("new"+tag), 0)[1]
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    origin = job["pcm"]["startFrame"]
    x, y = samples(raw), samples(pcm)
    for k in (4, 29):
        dry = trace(old, raw, points, name, k)
        wet = trace(job, pcm, states, name, k)
        assert dry[:3] == wet[:3]
        peaks = [max(map(abs, values)) for values in (*dry[1:], wet[-1])]
        a, b = [states[i]["frame"]-origin for i in (k, k+1)]
        delta = max(abs(level(x, t)-level(y, t)) for t in range(a, b, 48))
        print(name, k, "sine, pulse, old, new", [round(v, 3) for v in peaks],
              "RMS cents", round(rms(dry[-1]), 3), round(rms(wet[-1]), 3),
              "max level change", round(delta, 3), flush=True)
        assert max(peaks[:2]) < 6 and peaks[3] < peaks[2]-7
        assert rms(wet[-1]) < rms(dry[-1]) and delta < .6
        assert max(abs(l-r) for l, r in zip(x[b+3000:b+6000], y[b+3000:b+6000])) < 10
        clips = [list(t[a-14400:b+14400]) for t in (x, y)]
        for clip in clips:
            for i in range(240):
                clip[i] = round(clip[i]*i/240)
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"{name}-{k}.wav", clips)
    matched(root/f"{name}-duet.wav", [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")])


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target, BASE, BASE+["--nasal-crossing"])
    for v in (0, 1):
        assert previous(target/"partial", v) == previous(target/"fresh", v)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"new/mix.wav").read_bytes() != (target/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, False), (target, True)]))
