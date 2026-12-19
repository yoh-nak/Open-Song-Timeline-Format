"""Measure nasal duration and the release into /o/ on a descending minor seventh."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_close_phrases import encode, score
from check_crossing_range import (BASE, phase_pitch, generate, level, local_pitch, matched, previous,
                                  probe, read_stem, rms, samples, trace)


def high_line(edit):
    data = json.loads(score(edit))
    clip = next(t for t in data["tracks"] if t["id"] == "lower")["clips"][0]
    notes = {n["id"]: n for n in clip["notes"]}
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    for k in (4, 29):
        notes[phones[k-1]["noteId"]]["pitch"] = 70
    phones[3]["duration"] -= 24
    phones[4]["start"] -= 24
    phones[4]["duration"] += 24
    return encode(data)


def prepare(root):
    generate(root, BASE+["--nasal-crossing-v2"], BASE+["--nasal-crossing-v3"], high_line)


def durations(jobs, name):
    pairs = ((69, 60), (70, 60), (71, 60), (70, 58), (70, 61), (71, 61), (72, 60), (72, 62))
    for left, right in pairs:
        lengths = (1920, 2400, 2640, 3000, 3600, 4320) if (left, right) in pairs[:3] else (3000,)
        for length in lengths:
            (x, ph), (y, other) = [probe(j, s, name, left, right, nasal_frames=length)
                                   for j, _, s in jobs]
            assert ph == other
            if left == 69 or length <= 2640 or right == 62:
                assert x == y
                continue
            errors = [[], []]
            for i in range(240, length-359, 120):
                for signal, row in zip((x, y), errors):
                    estimate = local_pitch(signal, 2400+i, left+(right-left)*i/length)
                    assert estimate is not None, (name, left, right, length, i)
                    row.append(estimate-phase_pitch(ph, 2400+i))
            before, after = errors
            closure = abs(level(x, 3120)-level(y, 3120))
            vowel = abs(level(x, 2400+length+1440)-level(y, 2400+length+1440))
            print(name, left, right, length, "early, full, closure, vowel",
                  *[round(t, 3) for t in (rms(before[:7]), rms(after[:7]), rms(before), rms(after),
                                          closure, vowel)], flush=True)
            assert closure < .5 and vowel < .05
            assert rms(after[:7]) < rms(before[:7]) and rms(after) < rms(before)


def verify(args):
    root, swap = args
    tag = "-swap" if swap else ""
    name = "extended" if swap else "compact"
    jobs = [previous(root/(label+tag), 1) for label in ("old", "new")]
    (old, raw, points), (job, pcm, states) = jobs
    before, after = old["capabilities"], job["capabilities"]
    assert before["engineId"] != after["engineId"] and not job["unsupported"]
    assert before["range"] == after["range"] and before["timing"] == after["timing"]
    assert all(old[k] == job[k] for k in ("pcm", "phonemes", "notes", "units", "pitchCurves"))
    assert previous(root/("old"+tag), 0)[1] == previous(root/("new"+tag), 0)[1]
    assert job["pcm"] == previous(root/("new"+tag), 0)[0]["pcm"]
    origin = job["pcm"]["startFrame"]
    x, y = samples(raw), samples(pcm)
    for k, length in ((4, 3462), (29, 3000)):
        # Compare excitation sample-for-sample. Its short-window lag can be
        # ambiguous on a ten-semitone descent, even with identical pulses.
        dry, wet = [trace(*entry, name, k, interval=(70, 60), raw_drive=True) for entry in jobs]
        assert dry[:3] == wet[:3]
        a, b = [states[i]["frame"]-origin for i in (k, k+1)]
        assert b-a == length
        closure = max(abs(level(x, i)-level(y, i)) for i in range(a, b, 48))
        vowel = max(abs(level(x, i)-level(y, i)) for i in range(b, b+2881, 48))
        print(name, k, "score RMS, nasal and vowel level changes", rms(dry[-1]), rms(wet[-1]),
              closure, vowel, flush=True)
        assert closure < .3 and vowel < .01
        assert rms(wet[-1]) < rms(dry[-1])
        clips = [list(t[a-14400:b+14400]) for t in (x, y)]
        for clip in clips:
            for i in range(240):
                clip[i] = round(clip[i]*i/240)
                clip[-1-i] = round(clip[-1-i]*i/240)
        matched(root/f"{name}-{k}.wav", clips)
    matched(root/f"{name}-duet.wav", [read_stem(root/(p+tag)/"mix.wav") for p in ("old", "new")])
    durations(jobs, name)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        prepare(target)
    for voice in (0, 1):
        assert previous(target/"partial", voice) == previous(target/"fresh", voice)
    assert (target/"partial/mix.wav").read_bytes() == (target/"fresh/mix.wav").read_bytes()
    assert (target/"new/mix.wav").read_bytes() != (target/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, False), (target, True)]))
