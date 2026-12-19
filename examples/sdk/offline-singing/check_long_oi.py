"""Compare two generations of /o i/ support over neighboring pitches and gates."""
import base64
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

from check_oi_handoff import (EXTENDED, COMPACT, PROFILES, capabilities, compare, db, level,
                              read_stem, render, rising, samples, suffix, take)
from negotiate import _project_score


def measure(x, a, b, c):
    left, right = level(x, a+480), level(x, c+480)
    window = [level(x, t) for t in range(b, c, 120)]
    return (max(0., min(left, right)-min(window)),
            max(0., max(window)-max(left, right)), level(x, (b+c)//2))


def check(args):
    root, name, bpm = args
    cmd = EXTENDED if name == "extended" else COMPACT
    new = capabilities(cmd+["--phrase-v3", "--vowel-arrival", "--curved-oi-level"])
    # Reproduce generations one and two independently of the unequal gate pass.
    new["engineId"] = new["engineId"].replace("-oilevel3/1", "-oilevel2/1")
    assert new.pop("longOIRecovery")
    old = dict(new, engineId=new["engineId"].replace("-oilevel2/1", "-oilevel/1"))
    assert old.pop("longOILevel") and old["engineId"] != new["engineId"]
    for interval in ((7,) if bpm in (400, 125) else (5, 6, 7, 8, 9)):
        data = rising(bpm, interval)
        req = _project_score(data, (), None, False)[0][0]
        prior, current = [take(req, caps, name) for caps in (old, new)]
        job, states, raw = current
        assert not job["unsupported"] and prior[0]["pcm"] == job["pcm"]
        a, b, c = [s["frame"]-job["pcm"]["startFrame"] for s in states[8:11]]
        x, y = samples(prior[2]), samples(raw)
        assert x[:a+1] == y[:a+1] and x[c-1:] == y[c-1:]
        assert max(map(abs, y)) < 32767
        if bpm in (400, 125):
            assert prior[1:] == current[1:]
            continue
        before, after = [measure(z, a, b, c) for z in (x, y)]
        print(name, bpm, interval+64, *(round(t, 3) for t in before+after), flush=True)
        assert after[0] < before[0]
        if interval == 7:
            for i in (8, 9, 10):
                offset = states[i]["frame"]-job["pcm"]["startFrame"]
                reply = render(suffix(job, states[i], i), new, PROFILES[name])
                assert base64.b64decode(reply["audio"]) == raw[2*offset:]
                assert reply["checkpoints"] == states[i:]
            path = root/f"{name}-{bpm}.wav"
            compare(path, [x, y])
            ab = read_stem(path)
            assert abs(db(ab[:len(x)])-db(ab[-len(y):])) < .001
            if name == "extended":
                (root/f"{bpm}.ostf").write_bytes(data)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(target, name, bpm) for bpm in (320, 250, 200, 400, 125)
                              for name in ("extended", "compact")]))
