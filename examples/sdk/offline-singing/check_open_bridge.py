"""Verify a supported /o/ to /a/ join, its score curve and filtered air contribution."""
import base64
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_mi_arrival import cents
from check_open_release import (PLAIN, PROFILES, excitation, generate, high_line, level, matched,
                                previous, read_stem, render, samples, suffix)

BASE = PLAIN+["--open-release"]


def filtered_air(entry, name):
    # Keep the original render through the previous checkpoint. From /o/
    # onward, remove only the turbulent component of the glottal source.
    job, pcm, states = entry
    part = suffix(job, states[30], 30)
    pulse = continuous.glottal_pulse
    with patch.object(continuous, "glottal_pulse", lambda t, air, softness: pulse(t, 0., softness)):
        result = render(part, job["capabilities"], PROFILES[name])
    tone = samples(base64.b64decode(result["audio"]))
    start = part["pcm"]["startFrame"]
    x = samples(pcm[2*(start-job["pcm"]["startFrame"]):])
    assert len(x) == len(tone)
    edge = states[31]["frame"]-start
    ratios = []
    for offset in (-30, 0, 30, 60):
        a = edge+48*offset-480
        residual = sum((l-r)**2 for l, r in zip(x[a:a+960], tone[a:a+960]))
        ratios.append(10*math.log10(residual/sum(v*v for v in x[a:a+960])))
    return ratios


def curve_error(job, states, phases):
    phone = job["phonemes"][31]
    note_id = phone["resolvedNoteId"]
    midi = next(n["midi"] for n in job["notes"] if n["id"] == note_id)
    curve = next(c for c in job["pitchCurves"] if c["targetNoteId"] == note_id)
    points = curve["points"]
    assert curve["interpolation"] == "linear" and curve["unit"] == "cents"
    assert points[0]["frame"] == phone["startFrame"] and points[-1]["frame"] == phone["endFrame"]
    errors = []
    for p, q in zip(points, points[1:]):
        for frame in range(p["frame"], q["frame"]):
            t = (frame-p["frame"])/(q["frame"]-p["frame"])
            expected = (1-t)*p["value"]+t*q["value"]
            # The oscillator advances before emitting each sample, so the
            # increment ending at this frame carries this frame's pitch.
            errors.append(abs(cents(phases, frame-states[30]["frame"], midi)-expected))
    return max(errors)


def verify(args):
    root, swap, voice = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(voice) else "extended"
    entries = [previous(root/(label+tag), voice) for label in ("old", "new")]
    (old, raw, points), (job, pcm, states) = entries
    before, after = old["capabilities"], job["capabilities"]
    assert before["engineId"] != after["engineId"] and not job["unsupported"]
    assert after["range"]["stateFormat"] == before["range"]["stateFormat"]+"+open-bridge/1"
    assert before["timing"] == after["timing"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    edge = states[31]["frame"]-job["pcm"]["startFrame"]
    x, y = samples(raw), samples(pcm)
    assert x[:edge-1152] == y[:edge-1152] and x[edge+5040:] == y[edge+5040:]
    assert max(map(abs, y)) < 32767
    assert all(abs(a) <= abs(b) for a, b in zip(x, y, strict=True))
    depths = [level(t, edge-3072)-min(level(t, edge+i*48) for i in range(-20, 21)) for t in (x, y)]
    assert 1.5 < depths[1] < depths[0]-.15
    assert 0 < level(y, edge)-level(x, edge) <= 1.35
    first = excitation(entries[0], name)
    gains = []
    support = continuous._opening_support

    def observe(*args):
        gains.append(support(*args))
        return gains[-1]

    with patch.object(continuous, "_opening_support", observe):
        second = excitation(entries[1], name)
    assert first == second
    error = curve_error(job, states, second[0])
    print(name, voice, "dip dB", *[round(v, 3) for v in depths], "curve cents", error, flush=True)
    assert error < .001
    dry, adaptive = [filtered_air(entry, name) for entry in entries]
    # Removing aspiration can move the detector by one gain step. Replay
    # the original decisions to separate that change from the air residual.
    with patch.object(continuous, "_opening_support", side_effect=gains) as replay:
        wet = filtered_air(entries[1], name)
    assert replay.call_count == len(gains) and 0 < gains[0] <= 135
    print(name, voice, "filtered air residual dB", [round(v, 3) for v in wet],
          "adaptive delta", max(abs(a-b) for a, b in zip(adaptive, wet)), flush=True)
    assert max(abs(a-b) for a, b in zip(dry, wet)) < .1
    reply = render(suffix(job, states[31], 31), after, PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
    assert reply["checkpoints"] == states[31:]
    clips = [list(t[edge-21600:edge+19200]) for t in (x, y)]
    for clip in clips:
        for i in range(240):
            clip[i] = round(clip[i]*i/240)
            clip[-1-i] = round(clip[-1-i]*i/240)
    matched(root/f"{name}-{voice}-bridge.wav", clips)
    if not voice:
        matched(root/f"{name}-duet.wav", [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")])


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target, BASE, BASE+["--open-bridge"], high_line)
    for voice in (0, 1):
        assert previous(target/"partial", voice) == previous(target/"fresh", voice)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"new/mix.wav").read_bytes() != (target/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
