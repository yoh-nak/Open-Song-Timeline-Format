"""Compare vibrato entrances and preserved releases in three bilingual lines."""
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys

from check_mi_arrival import cents, pcm_cents, pulse_positions, suffix, render, PROFILES
from check_phrase_v6 import bird, encode, generate, matched, previous, read_stem, samples
from unison_balance import interference


def controls(job, states, name):
    part = suffix(job, states[35], 35)
    event = part["phonemes"][0]
    for case in ("fixed rate", "written curve", "short"):
        test = deepcopy(part)
        caps = job["capabilities"].copy()
        if case == "fixed rate":
            caps["vibratoRateHz"] = 5.7
        elif case == "written curve":
            test["pitchCurves"].append(dict(targetNoteId=event["resolvedNoteId"], interpolation="linear",
                points=[dict(frame=event["startFrame"], value=0), dict(frame=event["endFrame"], value=35)]))
        else:
            note = next(n for n in test["notes"] if n["id"] == event["resolvedNoteId"])
            note["endFrame"] = test["phonemes"][0]["endFrame"] = event["startFrame"]+38400
            test["pcm"]["frameCount"] = 38400
        dry, wet = [render(test, dict(caps, timedVibrato=enabled), PROFILES[name]) for enabled in (False, True)]
        assert dry["audio"] == wet["audio"] and dry["checkpoints"] == wet["checkpoints"]


def measure(args):
    root, swap, voice = args
    tag = "-swap" if swap else ""
    name = "compact" if swap != bool(voice) else "extended"
    folders = [root/(label+tag) for label in ("old", "new")]
    entries = [previous(folder, voice) for folder in folders]
    (old, raw, points), (job, pcm, states) = entries
    assert points == states and not job["unsupported"]
    assert {k for k in old if old[k] != job[k]} == {"capabilities", "requestId"}
    assert job["capabilities"]["timedVibrato"]
    assert job["capabilities"]["timing"]["lookaheadFrames"] >= 57600
    assert job["capabilities"]["engineId"] != old["capabilities"]["engineId"]
    origin = job["pcm"]["startFrame"]
    assert origin == 24923 and len(raw) == len(pcm) == 2*360292
    x, y = samples(raw), samples(pcm)
    matched(root/f"{name}-{voice}-ab.wav", [list(x), list(y)])
    # Resume at the first held /a/. Silence between phones adds PCM frames
    # but no glottal readouts, so index phases by summed phoneme lengths.
    offset = 2*(states[10]["frame"]-origin)
    phases = [pulse_positions(suffix(j, s[10], 10), p[offset:], name) for j, p, s in entries]
    cursor = 0
    rows = []
    for k in (10, 24, 35):
        event = job["phonemes"][k]
        a, b = event["startFrame"]-origin, event["endFrame"]-origin
        assert next(n["midi"] for n in job["notes"] if n["id"] == event["resolvedNoteId"]) == 62
        assert x[cursor:a+9600] == y[cursor:a+9600]
        assert max(abs(p-q) for p, q in zip(x[b-4800:b], y[b-4800:b])) <= 1
        cursor = b
        i = sum(p["endFrame"]-p["startFrame"] for p in job["phonemes"][10:k])
        left, right = [p[i:i+b-a] for p in phases]
        assert len(left) == len(right) == b-a
        assert left[:9600] == right[:9600] and left[31680:] == right[31680:]
        assert left != right
        contours = [[cents(p, t, 62) for t in range(9600, 31681, 48)] for p in (left, right)]
        for line in contours:
            assert max(map(abs, line)) < 28
            assert max(abs(p-q) for p, q in zip(line, line[1:])) < 1.1
        # Independent PCM measurement, sampled at 5 ms intervals.
        starts = []
        for wave in (x, y):
            starts.append(next(ms for ms in range(170, 501, 5)
                               if abs(pcm_cents(wave, a+ms*48, 62)[0]) > 2))
        tails = [pcm_cents(z, b-1920, 62)[0] for z in (x, y)]
        assert abs(tails[0]-tails[1]) < .01
        rows.append(dict(phone=event["symbol"], onsetMs=starts, releaseCents=tails))
    assert x[cursor:] == y[cursor:]
    assert rows[1]["onsetMs"][1] > rows[1]["onsetMs"][0]+40
    if not voice:
        controls(job, states, name)
        matched(root/f"duet{tag}-ab.wav", [read_stem(folder/"mix.wav") for folder in folders])
        partners = [samples(previous(folder, 1)[1]) for folder in folders]
        for k, row in zip((10, 24, 35), rows):
            a = states[k]["frame"]-origin
            loss = [interference(z, p, (a+9600, a+31680))["minimum"]
                    for z, p in zip((x, y), partners)]
            assert loss[1] >= loss[0]-.01
            row["minimumDb"] = loss
    print(name, voice, [r["onsetMs"] for r in rows], flush=True)
    return dict(name=name, voice=voice, events=rows)


def verify(root):
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"new/mix.wav").read_bytes() != (root/"fresh/mix.wav").read_bytes()
    with ProcessPoolExecutor(max_workers=2) as pool:
        tasks = [(root, swap, voice) for swap in (False, True) for voice in (0, 1)]
        rows = list(pool.map(measure, tasks))
    (root/"vibrato.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root, ["--phrase-v6"], ["--phrase-v6", "--timed-vibrato"], bird)
    verify(root)
