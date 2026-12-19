"""Track a rising and a falling nasal by pulse phase and independent local PCM lag."""
import base64
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from continuous import _ease, _nasal_progress, _nasal_slope
from check_no_arrival import BASE
from check_mi_arrival import (PROFILES, cents, generate, matched, previous, pulse_positions,
                              read_stem, render, samples, suffix)

PLAIN = BASE+["--no-arrival"]


def local_pitch(x, center, midi):
    """Hann-weighted periodicity near a linear note glide, with no edge extrapolation."""
    period = 48000/(440*2**((midi-69)/12))
    lo, hi = math.floor(period/1.16), math.ceil(period*1.16)
    if center-288-hi//2 < 0 or center+288+(hi+1)//2 > len(x):
        return None
    weights = [1-math.cos(math.tau*i/576) for i in range(576)]
    scores = {}
    for lag in range(lo, hi+1):
        a = center-288-lag//2
        pairs = zip(weights, x[a:a+576], x[a+lag:a+lag+576])
        energy = cross = 0.
        for w, l, r in pairs:
            energy += w*(l*l+r*r)
            cross += w*l*r
        scores[lag] = 2*cross/energy if energy > 1152*100**2 else 0.
    k = max(scores, key=scores.get)
    if k in (lo, hi) or scores[k] < .90:
        return None
    a, b, c = scores[k-1], scores[k], scores[k+1]
    if a+c >= 2*b:
        return None
    lag = k+.5*(a-c)/(a-2*b+c)
    return midi*100+1200*math.log2(period/lag)


def phase_pitch(phases, frame):
    """Absolute cents for the increment ending at the emitted sample."""
    if not 0 < frame < len(phases):
        raise ValueError("pitch needs the preceding and current pulse phase")
    return cents(phases, frame, 0)


def controls():
    # Distinct adjacent pitches expose a one-frame shift, including at wrap.
    phases = [.998]
    for midi in (60, 67, 65, 72):
        phases.append((phases[-1]+440*2**((midi-69)/12)/48000) % 1)
    for frame, midi in enumerate((60, 67, 65, 72), 1):
        assert abs(phase_pitch(phases, frame)-100*midi) < 1e-6
    try:
        phase_pitch(phases, 0)
    except ValueError:
        pass
    else:
        raise AssertionError("frame zero must not wrap to the end of the trace")
    assert local_pitch([0]*4000, 2000, 60) is None
    assert local_pitch([1000]*4000, 2000, 60) is None
    for midi in (48, 60, 72, 79):
        hz = 440*2**((midi-69)/12)
        x = [round(5000*math.sin(math.tau*hz*i/48000)) for i in range(3000)]
        assert abs(local_pitch(x, 1500, midi+1)-100*midi) < .5
        assert local_pitch(x, 1500, midi+4) is None
    for frames in (1440, 1920, 3000, 4320):
        for offset in (-1200, -700, -400, 200, 500, 1200):
            params = _nasal_slope(offset, frames)
            path = [_nasal_progress(i/frames, *params) for i in range(frames+1)]
            assert path[0] == 0 and path[-1] == 1
            assert all(a < b for a, b in zip(path, path[1:]))
            if frames <= 1680 or abs(offset) <= 300:
                assert path == [_ease(i/frames) for i in range(frames+1)]
            error = sum(2**(-offset*p/1200)-2**(-offset*_ease(i/frames)/1200)
                        for i, p in enumerate(path))
            assert abs(error)/frames < 1e-8, (offset, frames, error/frames)


def measure(job, pcm, states, name):
    a, b = [states[k]["frame"]-job["pcm"]["startFrame"] for k in (29, 30)]
    part = suffix(job, states[29], 29)
    phases = pulse_positions(part, pcm[2*a:], name)
    notes = {n["id"]: n["midi"] for n in job["notes"]}
    left, right = [notes[job["phonemes"][k]["resolvedNoteId"]] for k in (28, 29)]
    assert job["phonemes"][29]["symbol"] == "n" and b-a == 3000
    track = [phase_pitch(phases, i) for i in range(1, b-a+1)]
    # Check the full frame mapping on the actual moving oscillator, not
    # just the endpoints where a shifted smoothstep is nearly flat.
    offset = 100*(left-right)
    params = _nasal_slope(offset, b-a) if job["capabilities"].get("nasalSlope") else (0., 0.)
    for i, observed in enumerate(track, 1):
        expected = 100*right+offset*(1-_nasal_progress(i/(b-a), *params))
        assert abs(observed-expected) < 1e-6, (i, observed, expected)
    assert abs(track[0]-100*left) < .001 and abs(track[-1]-100*right) < .001
    assert all((t-s)*(right-left) >= -1e-6 for s, t in zip(track, track[1:]))
    speed = max(abs(t-s)*48 for s, t in zip(track, track[1:]))
    x = samples(pcm)
    times = list(range(480, 2641, 240))
    measured = [local_pitch(x, a+i, left+(right-left)*i/(b-a)) for i in times]
    assert None not in measured, measured
    error = max(abs(p-phase_pitch(phases, i)) for p, i in zip(measured, times))
    assert error < 60
    pcm_speed = max(abs(t-s)/5 for s, t in zip(measured, measured[1:]))
    return speed, pcm_speed, error, phases[b-a]


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    before, after = old["capabilities"], job["capabilities"]
    assert before["engineId"] != after["engineId"] and not job["unsupported"]
    assert before["range"] == after["range"] and before["timing"] == after["timing"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    dry = measure(old, raw, points, name)
    wet = measure(job, pcm, states, name)
    phase = abs(math.remainder(wet[-1]-dry[-1], 1))
    print(name, v, "pulse / PCM cents per ms, max error cents", dry[:3], wet[:3], "phase", phase, flush=True)
    assert wet[0] < .90*dry[0] and phase < 1e-6
    assert wet[1] < dry[1]
    origin = job["pcm"]["startFrame"]
    edge = states[30]["frame"]-origin
    reply = render(suffix(job, states[30], 30), after, PROFILES[name])
    assert base64.b64decode(reply["audio"]) == pcm[2*edge:]
    assert reply["checkpoints"] == states[30:]
    clips = [list(samples(t)[states[25]["frame"]-origin-480:states[31]["frame"]-origin]) for t in (raw, pcm)]
    for clip in clips:
        for i in range(240):
            clip[-1-i] = round(clip[-1-i]*i/240)
    matched(root/f"{name}-{v}-slide.wav", clips)
    if not v:
        matched(root/f"{name}-full.wav", [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")])


if __name__ == "__main__":
    target = Path(sys.argv[1])
    controls()
    if "--verify" not in sys.argv:
        generate(target, PLAIN, PLAIN+["--nasal-slope"])
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"new/mix.wav").read_bytes() != (target/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
