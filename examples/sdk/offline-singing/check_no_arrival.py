"""Compare the same /n o/ opening across Japanese and Spanish phrases."""
import base64
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

from check_ma_arrival import guards
from check_mi_arrival import (BALANCED, PROFILES, generate, matched, pcm_cents, peak, previous,
                              pulse_positions, read_stem, render, samples, suffix)

BASE = BALANCED+["--ma-arrival"]


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    before, after = old["capabilities"], job["capabilities"]
    assert before["engineId"] != after["engineId"] and not job["unsupported"]
    assert after["range"]["stateFormat"] == before["range"]["stateFormat"]+"+no-arrival/1"
    assert before["timing"] == after["timing"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    origin = job["pcm"]["startFrame"]
    notes = {n["id"]: n["midi"] for n in job["notes"]}
    x, y = samples(raw), samples(pcm)
    assert all(abs(b) <= abs(a) for a, b in zip(x, y, strict=True))
    cursor = changed = 0
    pitches = []
    for k in (4, 11, 19, 29, 32):
        n, o = job["phonemes"][k:k+2]
        assert (n["symbol"], o["symbol"]) == ("n", "o")
        edge = states[k+1]["frame"]-origin
        assert edge == o["startFrame"]-origin == n["endFrame"]-origin
        assert x[cursor:edge-1152] == y[cursor:edge-1152]
        cursor = edge+1440
        a, b = peak(x, edge), peak(y, edge)
        assert 0 < b <= a and a-b <= 1.26
        if k == 11:
            assert x[edge-1152:cursor] == y[edge-1152:cursor]
        if a > 1.0:
            assert b < a
        changed += b < a
        pitch, confidence = pcm_cents(y, edge+1200, notes[o["resolvedNoteId"]])
        assert confidence > .95 and abs(pitch) < 1.
        pitches.append(abs(pitch))
        reply = render(suffix(job, states[k+1], k+1), after, PROFILES[name])
        assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
        assert reply["checkpoints"] == states[k+1:]
    assert x[cursor:] == y[cursor:]
    start = states[4]["frame"]-origin
    assert pulse_positions(suffix(job, states[4], 4), pcm[2*start:], name) == pulse_positions(
        suffix(old, points[4], 4), raw[2*start:], name)
    print(name, v, "changed", changed, "max abs cents", round(max(pitches), 3), flush=True)
    if not v:
        guards(job, states, name, 29, True)
        matched(root/f"{name}-full.wav", [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")])
        clips = [list(t[states[25]["frame"]-origin-480:states[34]["frame"]-origin]) for t in (x, y)]
        for clip in clips:
            for i in range(240):
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"{name}-ano.wav", clips)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target, BASE, BASE+["--no-arrival"])
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"new/mix.wav").read_bytes() != (target/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
