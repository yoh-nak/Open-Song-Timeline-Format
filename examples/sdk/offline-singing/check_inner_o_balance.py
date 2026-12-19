"""Measure the end of /o/ independently of its nucleus and the following /i/."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import struct
import sys

from check_inner_o import (CASES, COMPACT, EXTENDED, capabilities, compare, db, pulse_positions,
                           read_stem, samples, take, unequal)
from continuous import _balance_short_oi
from negotiate import _mix_pcm, _mix_plan, _project_score


def guards():
    for n in (240, 481, 767):
        for peak in (0, 900, 32767, -32768):
            x = [24000]*(n-n//2)+[1000]*(n//2)
            x[-n//6] = peak
            raw = struct.pack(f"<{n}h", *x)
            buf = bytearray(raw)
            _balance_short_oi(buf, n, n, 0., 1.)
            assert buf == raw
            _balance_short_oi(buf, n, n, 100., 1.)
            y = samples(buf)
            if abs(peak) >= 32767:
                assert buf == raw
            else:
                assert y[:n-n//3] == tuple(x[:n-n//3]) and y[-1] == x[-1]
                assert 1000 < max(y[-n//3:]) <= 1189


def check(args):
    root, name = args
    caps = capabilities((COMPACT if name == "compact" else EXTENDED)+["--phrase-v3"])
    old = dict(caps)
    assert old.pop("shortOIBalance")
    old["engineId"] = old["engineId"].replace("-shortoi2", "-shortoi")
    assert old["engineId"] != caps["engineId"]
    for symbol, ms in CASES:
        requests, _ = _project_score((root/f"{symbol}-{ms}.ostf").read_bytes(), (), None, False)
        stems = []
        for request in requests:
            before, after = [take(request, c, name) for c in (old, caps)]
            stems.append((before, after))
            job, points, pcm = after
            assert before[1] == points and job["pcm"] == before[0]["pcm"]
            start, end = [p["frame"]-job["pcm"]["startFrame"] for p in points[8:10]]
            mid = (start+end)//2
            x, y = samples(before[2]), samples(pcm)
            guard = end-(end-start)//3
            assert x[:guard] == y[:guard] and x[end-1:] == y[end-1:]
            a, b = [db(s[mid:end])-db(s[start:mid]) for s in (x, y)]
            if ms in (5, 16) or a >= 0:
                assert x == y
            else:
                assert a < b <= 0 and max(map(abs, y)) < 32767
            print(name, ms, job["voice"]["id"], round(a, 3), round(b, 3), flush=True)
            if ms in (10, 12):
                assert pulse_positions(before[0], before[2], name) == pulse_positions(job, pcm, name)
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
    guards()
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    for symbol, ms in CASES:
        (target/f"{symbol}-{ms}.ostf").write_bytes(unequal(symbol, 80, 2*ms))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(target, name) for name in ("compact", "extended")]))
