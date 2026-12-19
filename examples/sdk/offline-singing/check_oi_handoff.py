"""Compare the upper /o i a/ handoff with and without a checkpointed level ramp."""
import base64
import json
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from check_curved_o import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, read_stem,
                            rising, samples, suffix, take)
from continuous import render
from check_phrase_v2 import encode, previous, take as host_take
from negotiate import _mix_pcm, _mix_plan, _project_score


def level(x, center):
    w = [1-math.cos(2*math.pi*i/720) for i in range(720)]
    return 10*math.log10(sum(a*y*y for a, y in zip(w, x[center-360:center+360], strict=True))
                         /720/32768**2)


def verify(args):
    root, name, interval = args
    command = (EXTENDED if name == "extended" else COMPACT)+["--phrase-v3", "--vowel-arrival"]
    old, new = [capabilities(cmd) for cmd in (command, command+["--curved-oi-level"])]
    assert new["range"]["stateFormat"] == old["range"]["stateFormat"]+"+oilevel/1"
    assert new["engineId"] != old["engineId"]
    for bpm in (500, 400, 320):
        requests, _ = _project_score((root/f"{interval}-{bpm}.ostf").read_bytes(), (), None, False)
        pairs = []
        for v, req in enumerate(requests):
            a, b = [take(req, caps, name) for caps in (old, new)]
            pairs.append((a, b))
            job, states, pcm = b
            assert not job["unsupported"]
            assert all(a[0][k] == job[k] for k in ("pcm", "notes", "phonemes", "pitchCurves", "units"))
            begin, edge, stop = [s["frame"]-job["pcm"]["startFrame"] for s in states[8:11]]
            x, y = samples(a[2]), samples(pcm)
            assert x[:begin+1] == y[:begin+1] and x[stop-1:] == y[stop-1:]
            assert max(map(abs, y)) < 32767
            if v:
                assert x == y
            centers = [level(z, (edge+stop)//2) for z in (x, y)]
            dips = []
            for z in (x, y):
                shoulder = min(level(z, begin+480), level(z, stop+480))
                dips.append(max(0., shoulder-min(level(z, t) for t in range(edge, stop, 120))))
            if interval == 7 and not v:
                assert dips[1] < dips[0] and centers[1] > centers[0]
            assert dips[1] <= dips[0]
            print(name, interval, bpm, v, int(x != y), *(round(t, 3) for t in centers+dips), flush=True)
            if x != y:
                for i in (8, 9, 10):
                    part = suffix(job, states[i], i)
                    reply = render(part, new, PROFILES[name])
                    offset = states[i]["frame"]-job["pcm"]["startFrame"]
                    assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                    assert reply["checkpoints"] == states[i:]
        if bpm == 500 and interval == 7:
            mixes = []
            for voices in zip(*pairs, strict=True):
                plan = _mix_plan([(None, v[0]) for v in voices])
                mixes.append(samples(_mix_pcm(plan, voices)))
            for label, pair in (("mix", mixes), ("upper", [samples(r[2]) for r in pairs[0]])):
                path = root/f"{name}-{label}.wav"
                assert pair[0] != pair[1]
                compare(path, pair)
                ab = read_stem(path)
                n = len(pair[0])
                assert len(ab) == 2*n+24000 and not any(ab[n:n+24000])
                assert abs(db(ab[:n])-db(ab[-n:])) < .001


def edit(root, source, expected):
    flags = ["--phrase-v3", "--vowel-arrival", "--curved-oi-level"]
    root.mkdir()
    (root/"source.ostf").write_bytes(source)
    host_take(source, root/"original", flags, False)
    data = json.loads(source)
    data["tracks"][0]["clips"][0]["notes"][5]["pitch"] -= 1
    edited = encode(data)
    (root/"edit.ostf").write_bytes(edited)
    modes = host_take(edited, root/"partial", flags, False, root/"original")
    assert modes == [expected, "reused"]
    host_take(edited, root/"fresh", flags, False)
    for v in (0, 1):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    mix = (root/"partial/mix.wav").read_bytes()
    assert mix == (root/"fresh/mix.wav").read_bytes() != (root/"original/mix.wav").read_bytes()


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    for interval in (3, 7):
        for bpm in (500, 400, 320):
            (root/f"{interval}-{bpm}.ostf").write_bytes(rising(bpm, interval))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(root, name, interval) for name in ("extended", "compact")
                               for interval in (7, 3)]))
    source = (root/"7-500.ostf").read_bytes()
    edit(root/"short", source, "full")
    # Extend the opening before the same fast passage so the host can
    # retain a verified prefix outside the 33888-frame lookahead.
    data = json.loads(source)
    data["timeline"]["tempoChanges"][0]["bpm"] = 60
    edit(root/"long", encode(data), "partial")
