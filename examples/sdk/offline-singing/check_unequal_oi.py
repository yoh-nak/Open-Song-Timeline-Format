"""Unequal /o i/ gates made by changing tempo at each vowel boundary."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_long_oi import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, level,
                           measure, read_stem, render, rising, samples, suffix, take)
from check_phrase_v2 import encode, frame
from negotiate import _project_score


def unequal(o, i, interval=7):
    data = json.loads(rising(o, interval))
    data["timeline"]["tempoChanges"].extend([dict(at=2560, bpm=i), dict(at=2880, bpm=250)])
    return encode(data)


def reversal(x, b, c):
    # Largest fall after an earlier peak, excluding the opening and /a/ transition.
    levels = [level(x, t) for t in range(b+480, c-960, 120)]
    peak = levels[0]
    fall = 0.
    for value in levels:
        peak = max(value, peak)
        fall = max(fall, peak-value)
    return fall


def check(args):
    root, name, o, i = args
    cmd = EXTENDED if name == "extended" else COMPACT
    new = capabilities(cmd+["--phrase-v3", "--vowel-arrival", "--curved-oi-level"])
    old = dict(new, engineId=new["engineId"].replace("-oilevel3/1", "-oilevel2/1"))
    assert old.pop("longOIRecovery") and old["engineId"] != new["engineId"]
    data = (root/f"{o}-{i}.ostf").read_bytes()
    tempos = json.loads(data)["timeline"]["tempoChanges"]
    requests, _ = _project_score(data, (), None, False)
    for v, req in enumerate(requests):
        prior, current = [take(req, caps, name) for caps in (old, new)]
        job, states, pcm = current
        assert not job["unsupported"] and job["pcm"] == prior[0]["pcm"]
        origin = job["pcm"]["startFrame"]
        a, b, c = [s["frame"]-origin for s in states[8:11]]
        assert [a, b, c] == [frame(t, tempos)-origin for t in (2240, 2560, 2880)]
        x, y = samples(prior[2]), samples(pcm)
        if v or (o, i) == (250, 400):
            assert prior[1:] == current[1:]
            continue
        assert x[:b-1440] == y[:b-1440] and x[c-1:] == y[c-1:]
        assert max(map(abs, y)) < 32767
        if o > i:
            assert prior[1] == states and x[:b] == y[:b]
            values = [reversal(z, b, c) for z in (x, y)]
        else:
            values = [measure(z, a, b, c)[0] for z in (x, y)]
        print(name, o, i, *(round(t, 3) for t in values), flush=True)
        assert values[1] < values[0]
        for k in (8, 9, 10):
            offset = states[k]["frame"]-origin
            reply = render(suffix(job, states[k], k), new, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        if {o, i} == {100, 250}:
            path = root/f"{name}-{o}-{i}.wav"
            compare(path, [x, y])
            ab = read_stem(path)
            assert len(ab) == 2*len(x)+24000 and not any(ab[len(x):len(x)+24000])
            assert abs(db(ab[:len(x)])-db(ab[-len(y):])) < .001


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    cases = [(250, 100), (100, 250), (500, 125), (125, 500), (250, 60), (60, 250), (250, 400)]
    for o, i in cases:
        (root/f"{o}-{i}.ostf").write_bytes(unequal(o, i))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(root, name, o, i) for o, i in cases for name in ("extended", "compact")]))
