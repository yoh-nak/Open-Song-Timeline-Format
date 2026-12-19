"""Breath-dependent entries on the six-note sa–se duet."""
import base64
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

import continuous
from check_mapping import COMPACT, EXTENDED
from check_palatal_flow import compare, samples
from check_repeated_s import BASE, db, song
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous


def pitch_error(x, start, midi):
    period = 48000/(440*2**((midi-69)/12))
    def loss(lag):
        return sum((x[i]-x[i+lag])**2 for i in range(start, start+1440))
    errors = {k: loss(k) for k in range(round(period)-12, round(period)+13)}
    k = min(errors, key=errors.get)
    a, b, c = errors[k-1], errors[k], errors[k+1]
    return 1200*math.log2(period/(k+.5*(a-c)/(a-2*b+c)))


def metrics(job, x):
    rows = []
    for p, note in zip(job["phonemes"][1::2], job["notes"], strict=True):
        start, end = p["startFrame"]-21600, p["endFrame"]-21600
        mid = (start+end)//2
        crest = db(x[start+960:start+1920])-db(x[mid:mid+960])
        rows.append((pitch_error(x, mid, note["midi"]), crest, db(x[start:end])))
    return rows


def verify(job, pcm, states, profile):
    caps = job["capabilities"]
    assert caps["sInflection"] and job["pcm"]["startFrame"] == 21600
    assert [tempo["bpm"] for tempo in job["tempos"]] == [120, 100]
    phases = []
    pulse = continuous.glottal_pulse

    def observe(phase, *args):
        phases.append(phase)
        return pulse(phase, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        reply = render(job, caps, profile)
    assert base64.b64decode(reply["audio"]) == pcm
    cursor = 0
    starts, arrivals = [], []
    for i, p in enumerate(job["phonemes"]):
        length = p["endFrame"]-p["startFrame"]
        if i%2:
            note = job["notes"][i//2]
            cents = [1200*math.log2(((phases[k]-phases[k-1])%1)*48000/440)-100*(note["midi"]-69)
                     for k in range(cursor, cursor+length)]
            assert -18.01 <= cents[0] < -6.9 and max(map(abs, cents[length//2:])) < .001
            assert all(-.001 < b-a < .02 for a, b in zip(cents, cents[1:]))
            starts.append(round(cents[0], 2))
            arrivals.append(next(k for k, c in enumerate(cents) if c >= -.1))
        cursor += length
    assert starts[0] < starts[2]-5
    x = samples(pcm)
    assert len(x) == 66560 and not any(x[18400:22000]) and not any(x[40400:44000])
    for k in (1, 4, 5, 8, 11):
        part = suffix(job, states[k], k)
        tail = render(part, caps, profile)
        assert tail["checkpoints"] == states[k:]
        assert base64.b64decode(tail["audio"]) == pcm[2*(states[k]["frame"]-21600):]
    # A pitch curve owns its complete vowel even at zero cents.
    part = suffix(job, states[11], 11)
    note = job["notes"][-1]
    part["pitchCurves"] = [dict(id="fixed", targetNoteId=note["id"], unit="cents",
        interpolation="linear", points=[dict(at=note["startTick"], frame=note["startFrame"], value=0)])]
    assert render(part, caps, profile)["audio"] == render(part, dict(caps, sInflection=False), profile)["audio"]
    return starts, arrivals


def check(output, root):
    source = song()
    (output/"repeated.ostf").write_bytes(source)
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    for name, command in (("extended", EXTENDED), ("compact", COMPACT)):
        base = command+BASE+["--friction-clock", "--s-flow", "--rest-dynamics"]
        new = base+["--s-inflection"]
        old, full, edit, fresh = [root/(name+label) for label in ("old", "new", "edit", "fresh")]
        run(source, old, base, strict=True, mix=True)
        run(source, full, new, strict=True, mix=True)
        modes = run(encode(edited), edit, new, strict=True, mix=True, reuse=full)
        run(encode(edited), fresh, new, strict=True, mix=True)
        assert [m["mode"] for m in modes] == ["partial", "reused"]
        assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        times = []
        for voice in (0, 1):
            job, pcm, states = previous(full, voice)
            assert previous(edit, voice) == previous(fresh, voice)
            starts, arrivals = verify(job, pcm, states, PROFILES[name])
            times.append(arrivals)
            before, after = samples(previous(old, voice)[1]), samples(pcm)
            a, b = [metrics(job, x) for x in (before, after)]
            error = max(abs(r[0]) for r in b)
            diff = [sum(abs(r[1]) for r in rows)/6 for rows in (a, b)]
            print(name, voice, starts, "center cents", error, "mean abs dB", diff, flush=True)
            assert error < 2 and diff[1] < diff[0]
            assert max(abs(r[2]-s[2]) for r, s in zip(a, b)) < 1
            compare(output/f"{name}-{voice}.wav", (before, after))
        separation = [abs(a-b)/48 for a, b in zip(*times)]
        print(name, "arrival difference ms", separation, flush=True)
        assert all(0 < d < 17 for d in separation)
        compare(output/f"{name}-duet.wav", [read_stem(folder/"mix.wav") for folder in (old, full)])


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
