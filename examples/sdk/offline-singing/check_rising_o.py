"""Check low /e/ to /o/ approaches from a whole tone to an octave."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_e_to_o import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, encode,
                          pulse_positions, read_stem, samples, score, step, suffix, take)
from negotiate import _project_score

STEPS = (2, 4, 5, 7, 9, 12)


def source(interval):
    data = json.loads(score("rise"))
    for note in data["tracks"][1]["clips"][0]["notes"][4:]:
        note["pitch"] += interval-2
    return encode(data)


def check(args):
    root, name = args
    caps = capabilities((COMPACT if name == "compact" else EXTENDED)+["--phrase-v3"])
    for interval in STEPS:
        requests, _ = _project_score((root/f"rise-{interval}.ostf").read_bytes(), (), None, False)
        req = requests[1]
        with patch.object(continuous, "_ease_rising_o", lambda *args: None):
            _, old, raw = take(req, caps, name)
        job, states, pcm = take(req, caps, name)
        edge = states[8]["frame"]-job["pcm"]["startFrame"]
        assert old == states and edge == 36000
        assert [n["midi"] for n in job["notes"][3:5]] == [50, 50+interval]
        x, y = samples(raw), samples(pcm)
        assert x[:edge-1920] == y[:edge-1920] and x[edge-1:] == y[edge-1:]
        a, b = step(x, edge), step(y, edge)
        print(name, interval, round(a, 3), round(b, 3), flush=True)
        assert b <= a and max(map(abs, y)) < 32767
        if interval == 2:
            assert b < .15
        phase = pulse_positions(job, pcm, name)
        pitch = [69+12*math.log2(((phase[i]-phase[i-1]) % 1)*48000/440)
                 for i in range(edge-3840, edge+1)]
        assert abs(pitch[0]-50) < .001 and abs(pitch[-1]-50-interval) < .001
        assert all(q >= p-1e-8 for p, q in zip(pitch, pitch[1:]))
        offset = states[7]["frame"]-job["pcm"]["startFrame"]
        part = suffix(job, states[7], 7)
        reply = continuous.render(part, caps, PROFILES[name])
        assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
        assert reply["checkpoints"] == states[7:]
        if x != y:
            path = root/f"{name}-{interval}.wav"
            compare(path, [x, y])
            pair = read_stem(path)
            assert abs(db(pair[:len(x)])-db(pair[-len(y):])) < .001


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    for interval in STEPS:
        (root/f"rise-{interval}.ostf").write_bytes(source(interval))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(root, name) for name in ("compact", "extended")]))
