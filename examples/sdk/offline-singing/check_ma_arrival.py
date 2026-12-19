"""Measure /ma/ in a connected line with both assignments of the duet."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_mi_arrival import (BALANCED, PROFILES, generate, matched, pcm_cents, peak, previous,
                              pulse_positions, read_stem, render, samples, suffix)


def guards(job, states, name, index, expect_change):
    part = deepcopy(suffix(job, states[index], index))
    part["phonemes"] = part["phonemes"][:2]
    part["pcm"]["frameCount"] = part["phonemes"][1]["endFrame"]-part["pcm"]["startFrame"]
    for case in ("normal", "private", "curve", "different-unit", "short"):
        trial = deepcopy(part)
        consonant, vowel = trial["phonemes"]
        if case == "private":
            consonant["namespace"] = "private"
        elif case == "curve":
            trial["pitchCurves"].append(dict(targetNoteId=vowel["resolvedNoteId"], interpolation="linear",
                                              points=[dict(frame=vowel["startFrame"], value=15)]))
        elif case == "different-unit":
            consonant["unit_id"] = job["phonemes"][index-1]["unit_id"]
        elif case == "short":
            vowel["endFrame"] = vowel["startFrame"]+2400
            trial["pcm"]["frameCount"] = vowel["endFrame"]-trial["pcm"]["startFrame"]
        with patch.object(continuous, "_settle_voiced_arrival", lambda *args, **kwargs: None):
            dry = render(trial, job["capabilities"], PROFILES[name])
        wet = render(trial, job["capabilities"], PROFILES[name])
        assert dry["checkpoints"] == wet["checkpoints"]
        assert (dry["audio"] != wet["audio"]) == (case == "normal" and expect_change)


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    before, after = old["capabilities"], job["capabilities"]
    assert before["engineId"] != after["engineId"] and not job["unsupported"]
    assert after["range"]["stateFormat"] == before["range"]["stateFormat"]+"+ma-arrival/1"
    assert before["timing"] == after["timing"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    origin = job["pcm"]["startFrame"]
    start, edge = (states[k]["frame"]-origin for k in (27, 28))
    assert [job["phonemes"][k]["symbol"] for k in (27, 28)] == ["m", "a"]
    x, y = samples(raw), samples(pcm)
    assert x[:edge-1152] == y[:edge-1152] and x[edge+1440:] == y[edge+1440:]
    if name == "compact":
        assert raw == pcm
    else:
        assert .35 < peak(y, edge) < peak(x, edge)-.25
        assert all(abs(b) <= abs(a) for a, b in zip(x, y, strict=True))
    assert pulse_positions(suffix(job, states[27], 27), pcm[2*start:], name) == pulse_positions(
        suffix(old, points[27], 27), raw[2*start:], name)
    pitch, confidence = pcm_cents(y, edge+1200, 67)
    assert confidence > .95 and abs(pitch) < .1
    reply = render(suffix(job, states[28], 28), after, PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
    assert reply["checkpoints"] == states[28:]
    print(name, v, "peak dB", *(round(peak(z, edge), 3) for z in (x, y)), "cents", round(pitch, 3), flush=True)
    if not v:
        guards(job, states, name, 27, name == "extended")
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        matched(root/f"{name}-full.wav", mixes)
    if name == "extended":
        clips = [list(t[states[25]["frame"]-origin-480:states[31]["frame"]-origin]) for t in (x, y)]
        for clip in clips:
            for i in range(240):
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"voice-{v}-mano.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target, BALANCED, BALANCED+["--ma-arrival"])
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"new/mix.wav").read_bytes() != (target/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
