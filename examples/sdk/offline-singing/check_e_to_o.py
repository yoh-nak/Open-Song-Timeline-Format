"""Compare /e/ to /o/ within phrase-v3 before and after the level correction."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_mi_opening import take
from check_phrase_v3 import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, encode,
                             pulse_positions, read_stem, samples, score, suffix)
from negotiate import _project_score


def step(x, edge):
    weights = [math.sin(math.pi*i/1439)**2 for i in range(1440)]
    power = [10*math.log10(sum(w*y*y for w, y in zip(weights, x[t-720:t+720], strict=True)))
             for t in range(edge-2880, edge+961, 240)]
    return max(abs(a-b) for a, b in zip(power, power[1:]))


def verify(args):
    root, direction, name = args
    command = COMPACT if name == "compact" else EXTENDED
    caps = capabilities(command+["--phrase-v3"])
    assert "vowellevel3" in caps["engineId"]
    for shift in (0, -3, 3):
        data = json.loads(score(direction))
        for track in data["tracks"]:
            for note in track["clips"][0]["notes"]:
                note["pitch"] += shift
        requests, _ = _project_score(encode(data), (), None, False)
        for v, request in enumerate(requests):
            with patch.object(continuous, "_level_e_to_o", lambda *args: None):
                _, prior, raw = take(request, caps, name)
            job, states, pcm = take(request, caps, name)
            assert prior == states
            edge = states[8]["frame"]-job["pcm"]["startFrame"]
            x, y = samples(raw), samples(pcm)
            assert x != y and x[:edge-2880] == y[:edge-2880] and x[edge-1:] == y[edge-1:]
            assert max(map(abs, y)) < 32767
            a, b = step(x, edge), step(y, edge)
            print(direction, name, shift, v, round(a, 3), round(b, 3), flush=True)
            assert b < a
            if shift == 0:
                with patch.object(continuous, "_level_e_to_o", lambda *args: None):
                    phase = pulse_positions(job, raw, name)
                assert phase == pulse_positions(job, pcm, name)
                point = states[7]
                part = suffix(job, point, 7)
                reply = continuous.render(part, caps, PROFILES[name])
                offset = point["frame"]-job["pcm"]["startFrame"]
                assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                assert reply["checkpoints"] == states[7:]
                path = root/f"{direction}-{name}-{v}.wav"
                compare(path, [x, y])
                pair = read_stem(path)
                assert abs(db(pair[:len(x)])-db(pair[-len(y):])) < .001


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(target, case, name) for case in ("rise", "fall")
                               for name in ("compact", "extended")]))
