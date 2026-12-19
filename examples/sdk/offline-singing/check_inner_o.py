"""Isolate the middle /o/ of /e o i/ from the incoming and outgoing filters."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
from pathlib import Path
import sys

from check_unequal_vowel_core import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db,
                                      error, pulse_positions, read_stem, render, samples,
                                      suffix, take, unequal)
from negotiate import _mix_pcm, _mix_plan, _project_score


def reference(job, states, name):
    # Lengthen just /o/ in the frame-domain probe. The saved /e/ tail,
    # oscillator phase, pitch and onset frame are those of the short take.
    part = deepcopy(suffix(job, states[8], 8))
    edge = states[8]["frame"]+7680
    assert edge < part["phonemes"][1]["endFrame"]
    part["phonemes"][0]["endFrame"] = part["phonemes"][1]["startFrame"] = edge
    part["notes"][4]["endFrame"] = part["notes"][5]["startFrame"] = edge
    reply = render(part, job["capabilities"], PROFILES[name])
    return samples(base64.b64decode(reply["audio"]))[:7680]


CASES = (("m", 10), ("s", 12), ("m", 8), ("s", 14), ("m", 5), ("s", 16))


def check(args):
    root, name = args
    caps = capabilities((COMPACT if name == "compact" else EXTENDED)+["--phrase-v3"])
    old = dict(caps)
    assert old.pop("shortOI")
    assert old.pop("shortOIBalance")
    old["engineId"] = old["engineId"].replace("-shortoi2", "")
    assert old["engineId"] != caps["engineId"]
    for symbol, ms in CASES:
        requests, _ = _project_score((root/f"{symbol}-{ms}.ostf").read_bytes(), (), None, False)
        stems = []
        for request in requests:
            before, after = [take(request, c, name) for c in (old, caps)]
            stems.append((before, after))
            job, states, pcm = after
            assert states == before[1] and job["pcm"] == before[0]["pcm"]
            assert job["phonemes"] == before[0]["phonemes"]
            a, b = [s["frame"]-job["pcm"]["startFrame"] for s in states[8:10]]
            assert b-a == ms*48
            raw = before[2]
            assert raw[:2*a] == pcm[:2*a] and raw[2*(b-1):] == pcm[2*(b-1):]
            if ms in (5, 16):
                assert raw == pcm
                continue
            x, y = samples(raw)[a:b], samples(pcm)[a:b]
            ref = reference(job, states, name)
            prior, current = error(x, ref), error(y, ref)
            print(name, symbol, ms, job["voice"]["id"], round(prior, 2), round(current, 2),
                  round(db(y)-db(x), 2), flush=True)
            assert current < prior and max(map(abs, y)) < 32767
            if ms in (10, 12):
                assert pulse_positions(before[0], raw, name) == pulse_positions(job, pcm, name)
                for i in (8, 9):
                    part = suffix(job, states[i], i)
                    reply = render(part, caps, PROFILES[name])
                    offset = states[i]["frame"]-job["pcm"]["startFrame"]
                    assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                    assert reply["checkpoints"] == states[i:]
        if ms in (10, 12):
            mixes = []
            for voices in zip(*stems, strict=True):
                plan = _mix_plan([(None, v[0]) for v in voices])
                mixes.append(samples(_mix_pcm(plan, voices)))
            path = root/f"{name}-{symbol}-{ms}.wav"
            compare(path, mixes)
            pair = read_stem(path)
            n = len(mixes[0])
            assert abs(db(pair[:n])-db(pair[-n:])) < .001


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    for symbol, ms in CASES:
        (target/f"{symbol}-{ms}.ostf").write_bytes(unequal(symbol, 80, 2*ms))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(target, name) for name in ("compact", "extended")]))
