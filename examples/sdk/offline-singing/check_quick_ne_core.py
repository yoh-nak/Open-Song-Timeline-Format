"""Compare /ne/ before /o/ to an aligned 160 ms /ne/ on the same note."""
import base64
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from check_direct_fast_glide import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db,
                                     quick, read_stem, render, samples, suffix, take)
from check_pulse_phase import pulse_positions
from negotiate import _mix_pcm, _mix_plan, _project_score

TICKS = (50, 80, 100, 118, 120, 320)


def error(x, ref):
    # Relative waveform error in the middle third of the short gate.
    a, b = len(x)//3, 2*len(x)//3
    residual = sum((u-v)**2 for u, v in zip(x[a:b], ref[a:b], strict=True))
    return 10*math.log10((1+residual)/(1+sum(v*v for v in ref[a:b])))


def check(args):
    root, name = args
    caps = capabilities((COMPACT if name == "compact" else EXTENDED)+["--phrase-v3"])
    old = dict(caps)
    assert old.pop("quickVowelCore")
    assert old.pop("earlyVowelCore")
    assert old.pop("shortOI")
    assert old.pop("shortOIBalance")
    old["engineId"] = old["engineId"].replace("-quickcore2-shortoi2", "")
    assert old["engineId"] != caps["engineId"]

    def requests(ticks):
        return _project_score((root/f"{ticks}.ostf").read_bytes(), (), None, False)[0]

    refs = [take(r, caps, name) for r in requests(320)]
    for ticks in TICKS[:-1]:
        stems = []
        for req, ref in zip(requests(ticks), refs, strict=True):
            before, after = [take(req, c, name) for c in (old, caps)]
            stems.append((before, after))
            job, states, pcm = after
            origin = job["pcm"]["startFrame"]
            start, end = [s["frame"]-origin for s in states[7:9]]
            assert start == ref[1][7]["frame"]-origin and end-start == ticks*24
            assert job["phonemes"] == before[0]["phonemes"]
            assert [p["symbol"] for p in job["phonemes"][6:9]] == ["n", "e", "o"]
            assert before[2][:2*start] == pcm[:2*start] == ref[2][:2*start]
            if ticks == 120:
                assert before[2] == pcm
                continue
            x, y, z = [samples(t[2])[start:end] for t in (before, after, ref)]
            a, b = error(x, z), error(y, z)
            print(name, ticks/2, job["voice"]["id"], round(a, 2), round(b, 2), flush=True)
            assert b < a and max(map(abs, samples(pcm))) < 32767
            if ticks <= 80:
                assert y[:len(y)//2] == z[:len(y)//2]
                assert pulse_positions(before[0], before[2], name) == pulse_positions(job, pcm, name)
                for i in (7, 8):
                    part = suffix(job, states[i], i)
                    result = render(part, caps, PROFILES[name])
                    assert base64.b64decode(result["audio"]) == pcm[2*(states[i]["frame"]-origin):]
                    assert result["checkpoints"] == states[i:]
        if ticks <= 80:
            mixes = []
            for voices in zip(*stems, strict=True):
                plan = _mix_plan([(None, v[0]) for v in voices])
                mixes.append(samples(_mix_pcm(plan, voices)))
            path = root/f"{name}-{ticks}.wav"
            compare(path, mixes)
            pair = read_stem(path)
            n = len(mixes[0])
            assert abs(db(pair[:n])-db(pair[-n:])) < .001


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    for ticks in TICKS:
        (target/f"{ticks}.ostf").write_bytes(quick(ticks, -12))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(target, name) for name in ("compact", "extended")]))
