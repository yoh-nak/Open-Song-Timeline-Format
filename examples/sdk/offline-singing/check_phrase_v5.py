"""Bilingual phrase dynamics and pitch at sustained vowel boundaries."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import math
from pathlib import Path
import sys

from check_bent_s_attack import pcm_cents
from check_tap_span import (LINKED, PROFILES, level, matched, original as score, previous,
                            pulse_positions, read_stem, render, samples, suffix, take)

NEW = ["--phrase-v5"]


def prepare(args):
    root, label = args
    flags = LINKED if label.startswith("old") else NEW
    modes = take(score(label == "fresh"), root/label, flags, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score(False))
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        labels = ("old", "new", "old-swap", "new-swap", "fresh")
        list(pool.map(prepare, [(root, label) for label in labels]))
    modes = take(score(True), root/"partial", NEW, False, root/"new")
    assert modes == ["partial", "reused"]


def cents(phases, i, midi):
    return (69-midi)*100+1200*math.log2((phases[i]-phases[i-1]) % 1*48000/440)


def sweep(job, states, name):
    # Internal gate probes keep a following phrase so a final-note-only
    # implementation cannot satisfy the duration continuity check.
    part = deepcopy(suffix(job, states[24], 24))
    part["phonemes"] = part["phonemes"][:2]
    event = part["phonemes"][0]
    note = next(n for n in part["notes"] if n["id"] == event["resolvedNoteId"])
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-part["pcm"]["startFrame"]
    caps = job["capabilities"]
    peaks = []
    for length in (19200, 24000, 28799, 28800, 28801):
        event["endFrame"] = note["endFrame"] = event["startFrame"]+length
        data = base64.b64decode(render(part, caps, PROFILES[name])["audio"])
        phase = pulse_positions(part, data, name)
        peaks.append(max(abs(cents(phase, i, note["midi"])) for i in range(12480, length)))
    print(name, "400, 500 and 600 ms +/- one frame", *(round(d, 4) for d in peaks), flush=True)
    assert peaks[0] < 1e-6 and peaks[0] < peaks[1] < peaks[2] and max(peaks[2:])-min(peaks[2:]) < .02
    # Verify that a written line bypasses all automatic sustain motion.
    part["pitchCurves"].append(dict(targetNoteId=note["id"], interpolation="linear",
                                    points=[dict(frame=event["startFrame"], value=0),
                                            dict(frame=event["endFrame"], value=35)]))
    data = base64.b64decode(render(part, caps, PROFILES[name])["audio"])
    phase = pulse_positions(part, data, name)
    assert max(abs(cents(phase, i, note["midi"])-35*i/length) for i in range(1, length)) < 1e-6


def verify(args):
    root, swap, v = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(v) else "extended"
    old, raw, points = previous(root/("old"+tag), v)
    job, pcm, states = previous(root/("new"+tag), v)
    assert job["capabilities"]["phraseArc"] and not job["unsupported"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    assert previous(root/"partial", v) == previous(root/"fresh", v)
    assert [(s["frame"], s["eventId"]) for s in points] == [(s["frame"], s["eventId"]) for s in states]
    origin = job["pcm"]["startFrame"]
    x, y = samples(raw), samples(pcm)
    assert x[:states[10]["frame"]-origin+4800] == y[:states[10]["frame"]-origin+4800]
    assert max(map(abs, y)) < 32767
    falls, gains, measured = [], [], []
    for k in (10, 24, 35):
        e = job["phonemes"][k]
        midi = next(n["midi"] for n in job["notes"] if n["id"] == e["resolvedNoteId"])
        a, length = e["startFrame"]-origin, e["endFrame"]-e["startFrame"]
        part = suffix(job, states[k], k)
        phase = pulse_positions(part, pcm[2*a:], name)
        assert abs(cents(phase, 12480, midi)) < 1e-6
        falls.append(cents(phase, length-480, midi))
        pitch, confidence = pcm_cents(y, a+length-1920, midi)
        assert confidence > .98
        measured.append(pitch)
        mid = a+round(.42*length)
        gains.append(level(y, mid)-level(x, mid))
    print(name, v, "dB", [round(d, 3) for d in gains], "cents", [round(d, 2) for d in falls], flush=True)
    assert all(.15 < d < 1.6 for d in gains)
    assert -26 < falls[2] < falls[1] < falls[0] < -5
    print(name, v, "PCM at -40 ms", [round(d, 2) for d in measured], flush=True)
    assert -26 < measured[2] < measured[1] < measured[0] < -5
    if not v:
        sweep(job, states, name)
        mixes = [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")]
        matched(root/f"{name}-full.wav", mixes)
        matched(root/f"{name}-lead.wav", [list(x), list(y)])


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"partial/mix.wav").read_bytes() != (target/"new/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, swap, v) for swap in (False, True) for v in (0, 1)]))
