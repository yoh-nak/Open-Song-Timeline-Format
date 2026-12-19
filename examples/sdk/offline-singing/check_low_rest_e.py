"""Compare sustained low /e/ across three tempo maps with the original release."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_accent_release import encode, samples
from check_rest_e import (COMPACT, EXTENDED, ON, compare, db, marked, previous,
                          pulse_positions, read_stem, sing, suffix, tilt)


def prepare(args):
    root, bpm = args
    data = json.loads(marked(True))
    data["timeline"]["tempoChanges"][2]["bpm"] = bpm
    for track in data["tracks"]:
        for note in track["clips"][0]["notes"][7:14]:
            note["pitch"] -= 10
    source = encode(data)
    (root/f"{bpm}.ostf").write_bytes(source)
    flags = ON + ["--clear-rest-e"]
    sing(source, root/str(bpm), COMPACT+flags, {"voice.lead": EXTENDED+flags})
    print("render", bpm, flush=True)


def generate(root):
    root.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, bpm) for bpm in (92, 84, 75)]))


def original(midi, frames):
    return continuous._ease((frames-.600*48000)/(.200*48000))


def verify(args):
    root, bpm = args
    folder = root/str(bpm)
    for v, profile in enumerate(("extended", "compact")):
        job, raw, pts = previous(folder/"dry", v)
        assert job["notes"][13]["midi"] == 52 and job["phonemes"][27]["symbol"] == "e"
        a = pts[27]["frame"]-job["pcm"]["startFrame"]
        n = job["phonemes"][27]["endFrame"]-pts[27]["frame"]
        assert abs(n-2880000/bpm) <= 1
        part = suffix(job, pts[27], 27)
        phase = pulse_positions(part, raw[2*a:], profile)
        prior = []
        pulse = continuous.glottal_pulse

        def observe(t, *args):
            prior.append(t)
            return pulse(t, *args)

        with patch.object(continuous, "_rest_e_depth", original), patch.object(continuous, "glottal_pulse", observe):
            old = continuous.render(part, part["capabilities"], continuous.PROFILES[profile])
        assert phase == prior
        before = samples(base64.b64decode(old["audio"]))
        after = samples(raw[2*a:])
        assert before != after and before[:n-12480] == after[:n-12480] and before[n:] == after[n:]
        stem = read_stem(folder/f"{v}.wav")
        assert stem[a+n-12480:a+n] == after[n-12480:n]
        prefix = list(stem[a-14400:a+n-12480])
        compare(folder/f"ending-{v}.wav", [prefix+list(s[n-12480:n+9600]) for s in (before, after)])
        ratios = []
        for s in (before, after):
            ratios.append([tilt(s[i:i+2400], phase[i:i+2400]) for i in (n-4800, n-3600, n-2400)])
        change = db(after[n-4800:n])-db(before[n-4800:n])
        print(bpm, profile, [[round(t, 2) for t in row] for row in ratios], round(change, 3), flush=True)
        assert abs(change) < .15
        assert ratios[1][0] > ratios[0][0]+2
        assert ratios[1][-1]-min(ratios[1]) < 2


if __name__ == "__main__":
    target = Path(sys.argv[1])
    for midi in range(45, 65):
        depths = [continuous._rest_e_depth(midi, d*48) for d in range(450, 851)]
        assert depths == sorted(depths) and depths[50] == 0 and max(depths) <= 1.65
        if midi <= 48 or midi >= 58:
            assert depths == [original(midi, d*48) for d in range(450, 851)]
    if len(sys.argv) == 2:
        generate(target)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, bpm) for bpm in (92, 84, 75)]))
