"""Measure voiced /o/ to /a/ release and isolate aspiration in the source."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_mi_arrival import PROFILES, render, suffix
from check_nasal_duration import BASE, generate, high_line, level, matched, previous, read_stem, samples

PLAIN = BASE+["--nasal-crossing-v3"]


def excitation(entry, name):
    job, pcm, states = entry
    start = states[30]["frame"]-job["pcm"]["startFrame"]
    edge = states[31]["frame"]-states[30]["frame"]
    phase, noise, air, tone = [], [], [], []
    pulse = continuous.glottal_pulse

    def observe(t, sample, softness):
        phase.append(t)
        noise.append(sample)
        voiced = pulse(t, 0, softness)
        result = pulse(t, sample, softness)
        tone.append(voiced)
        air.append(result-voiced)
        return result

    with patch.object(continuous, "glottal_pulse", observe):
        result = render(suffix(job, states[30], 30), job["capabilities"], PROFILES[name])
    assert base64.b64decode(result["audio"]) == pcm[2*start:]
    assert result["checkpoints"] == states[30:]
    window = slice(edge-40*48, edge-20*48)
    ratio = 10*math.log10(sum(x*x for x in air[window])/sum(x*x for x in tone[window]))
    return phase, noise, ratio


def crest(x, edge):
    body = level(x, edge-64*48)
    return max(level(x, edge-i*48) for i in range(20, 46))-body


def controls(job, states, name):
    pair = deepcopy(suffix(job, states[30], 30))
    pair["phonemes"] = pair["phonemes"][:2]
    pair["pcm"]["frameCount"] = pair["phonemes"][1]["endFrame"]-pair["pcm"]["startFrame"]
    caps = job["capabilities"]
    for case in ("normal", "rising", "private", "same-unit", "departing-curve"):
        trial = deepcopy(pair)
        left, right = trial["phonemes"]
        notes = {n["id"]: n for n in trial["notes"]}
        if case == "rising":
            notes[right["resolvedNoteId"]]["midi"] = notes[left["resolvedNoteId"]]["midi"]+3
        elif case == "private":
            right["namespace"] = "private"
        elif case == "same-unit":
            right["unit_id"] = left["unit_id"]
        elif case == "departing-curve":
            trial["pitchCurves"].append(dict(targetNoteId=left["resolvedNoteId"], interpolation="linear",
                                              points=[dict(frame=left["startFrame"], value=12)]))
        results = [render(trial, dict(caps, openRelease=flag), PROFILES[name]) for flag in (False, True)]
        assert (results[0]["audio"] != results[1]["audio"]) == (case == "normal")


def verify(args):
    root, swap, voice = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(voice) else "extended"
    entries = [previous(root/(label+tag), voice) for label in ("old", "new")]
    (old, raw, points), (job, pcm, states) = entries
    before, after = old["capabilities"], job["capabilities"]
    assert before["engineId"] != after["engineId"] and not job["unsupported"]
    assert before["range"] == after["range"] and before["timing"] == after["timing"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    units = {u["id"]: u for u in job["units"]}
    pair = job["phonemes"][30:32]
    assert [(p["symbol"], units[p["unit_id"]]["phonetics"][0]["language"]) for p in pair] == [
        ("o", "es"), ("a", "ja")]
    assert any(c["targetNoteId"] == pair[1]["resolvedNoteId"] for c in job["pitchCurves"])
    origin = job["pcm"]["startFrame"]
    edge = states[31]["frame"]-origin
    x, y = samples(raw), samples(pcm)
    assert x[:edge-2880] == y[:edge-2880]
    assert x[edge-2880:edge] != y[edge-2880:edge]
    assert abs(level(x, edge)-level(y, edge)) < .15
    dry, wet = [excitation(entry, name) for entry in entries]
    assert dry[:2] == wet[:2]
    assert 1 < wet[-1]-dry[-1] < 4
    a, b = crest(x, edge), crest(y, edge)
    print(name, voice, "crest dB", round(a, 3), round(b, 3),
          "air/tone dB", round(dry[-1], 3), round(wet[-1], 3), flush=True)
    if name == "extended":
        assert 0 < b < .3 and a-b > .25
    else:
        assert abs(b-a) < .2
    reply = render(suffix(job, states[31], 31), after, PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
    assert reply["checkpoints"] == states[31:]
    clips = [list(t[edge-21600:edge+19200]) for t in (x, y)]
    for clip in clips:
        for i in range(240):
            clip[i] = round(clip[i]*i/240)
            clip[-1-i] = round(clip[-1-i]*i/240)
    matched(root/f"{name}-{voice}-oa.wav", clips)
    if not voice:
        controls(job, states, name)
        matched(root/f"{name}-duet.wav", [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")])


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target, PLAIN, PLAIN+["--open-release"], high_line)
    for voice in (0, 1):
        assert previous(target/"partial", voice) == previous(target/"fresh", voice)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"new/mix.wav").read_bytes() != (target/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
