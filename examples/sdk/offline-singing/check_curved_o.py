"""Compare a curved /o/ before /i/ with identical pitch and filter checkpoints."""
import base64
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_rising_curves import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, dip,
                                 read_stem, rising, samples, step, suffix, take)
from negotiate import _mix_pcm, _mix_plan, _project_score


def verify(args):
    root, name, interval = args
    command = EXTENDED if name == "extended" else COMPACT
    caps = capabilities(command+["--phrase-v3", "--vowel-arrival"])
    for bpm in (500, 400, 320):
        requests, _ = _project_score((root/f"{interval}-{bpm}.ostf").read_bytes(), (), None, False)
        pairs = []
        for v, req in enumerate(requests):
            with patch.object(continuous, "_support_curved_o", lambda *args: None):
                old = take(req, caps, name)
            new = take(req, caps, name)
            pairs.append((old, new))
            job, states, pcm = new
            assert old[:2] == new[:2] and not job["unsupported"]
            origin = job["pcm"]["startFrame"]
            edge, stop = [s["frame"]-origin for s in states[8:10]]
            mid = (edge+stop)//2
            x, y = samples(old[2]), samples(pcm)
            assert x[:edge+1] == y[:edge+1] and x[mid:] == y[mid:]
            assert max(map(abs, y)) < 32767
            dips = [dip(z, edge) for z in (x, y)]
            steps = [step(z, edge) for z in (x, y)]
            assert dips[1] <= dips[0] and steps[1] <= steps[0]
            print(name, interval, bpm, v, int(x != y), *(round(z, 4) for z in dips+steps), flush=True)
            if bpm == 320:
                assert x == y
            if bpm == 500 and interval == 7:
                if v:
                    assert dips[1] < dips[0]
                else:
                    assert x == y
            if x != y:
                for i in (8, 9):
                    part = suffix(job, states[i], i)
                    reply = continuous.render(part, caps, PROFILES[name])
                    offset = states[i]["frame"]-origin
                    assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                    assert reply["checkpoints"] == states[i:]
        if bpm == 500 and interval == 7:
            mixes = []
            for voices in zip(*pairs, strict=True):
                plan = _mix_plan([(None, v[0]) for v in voices])
                mixes.append(samples(_mix_pcm(plan, voices)))
            for label, pair in (("mix", mixes), ("lower", [samples(r[2]) for r in pairs[1]])):
                path = root/f"{name}-{label}.wav"
                compare(path, pair)
                ab = read_stem(path)
                n = len(pair[0])
                assert len(ab) == 2*n+24000 and not any(ab[n:n+24000])
                assert abs(db(ab[:n])-db(ab[-n:])) < .001


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    for interval in (3, 7):
        for bpm in (500, 400, 320):
            (root/f"{interval}-{bpm}.ostf").write_bytes(rising(bpm, interval))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(verify, [(root, name, interval) for name in ("extended", "compact")
                               for interval in (3, 7)]))
