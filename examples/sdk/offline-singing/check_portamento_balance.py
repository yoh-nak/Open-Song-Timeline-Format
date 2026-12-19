"""Balance the receiving vowel without changing the portamento or later PCM."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import struct
import sys

from check_vowel_portamento import (capabilities, connected_singer, db, encode, matched, probe,
                                    resume, samples, take, unequal)
from continuous import _balance_slide_entry
from negotiate import _mix_pcm, _mix_plan, _prepare, _project_score

GATES = (60, 40, 65, 75)


def guards():
    for peak, body, previous in ((0, 0, 4000), (4000, 4000, 4000), (32767, 32767, 32768),
                                 (8000, 4000, 4000), (4000, 8000, 8000)):
        raw = struct.pack("<1440h", *([peak]*480+[body]*960))
        changes = []
        for frames in (1439, 1440, 1441, 1680, 1920):
            buf = bytearray(raw)
            _balance_slide_entry(buf, 0, frames, previous**2, 1.)
            assert buf[:2] == raw[:2] and buf[1920:] == raw[1920:]
            changes.append(abs(samples(buf)[240]-peak))
        assert changes[:3] == [0, 0, 0]
        if peak in (4000, 8000) and peak != body:
            assert 0 < changes[3] < changes[4]
        else:
            assert not any(changes)


def boundary(pcm, edge):
    x = samples(pcm)
    return abs(db(x[edge-480:edge])-db(x[edge:edge+480]))


def check(args):
    root, name = args
    flags = connected_singer(name)+["--phrase-v7", "--brief-nucleus", "--vowel-portamento"]
    configs = [capabilities(flags+extra) for extra in ([], ["--portamento-balance"])]
    assert configs[1]["range"]["stateFormat"] == configs[0]["range"]["stateFormat"]+"+portamento-level/1"
    pairs, rows = [], []
    for ms in GATES:
        source = (root/f"me-{ms}.ostf").read_bytes()
        assert source == unequal("m", 2*ms, 200)
        for v, req in enumerate(_project_score(source, (), None, False)[0]):
            jobs = [_prepare(req, c) for c in configs]
            assert jobs[0]["phonemes"] == jobs[1]["phonemes"]
            if ms == 60:
                pair = [take(req, c, name) for c in configs]
                pairs.append(pair)
                phases = []
                for j, s, p in pair:
                    assert [pt["frame"] for pt in s[7:10]] == [48000, 50880, 55680]
                    phases.append(resume((j, p, s), name, 7))
                    assert phases[-1][2880:] == resume((j, p, s), name, 8)
                assert phases[0] == phases[1]
                edge = 50880-jobs[0]["pcm"]["startFrame"]
                a, b = [t[2] for t in pair]
                assert a[:2*edge] == b[:2*edge] and a[2*(edge+960):] == b[2*(edge+960):]
            # Keep the two checkpoint layouts separate.
            (x, a, u, old), (y, b, w, new) = [
                probe(job, t[1][7], name) for job, t in zip(jobs, pairs[v], strict=True)]
            assert old == new and a == b
            edge = ms*48
            assert x[:2*(edge+1)] == y[:2*(edge+1)] and x[2*(edge+960):] == y[2*(edge+960):]
            assert max(map(abs, samples(y))) < 32767
            before, after = boundary(x, edge), boundary(y, edge)
            print(name, v, ms, round(before, 3), round(after, 3), flush=True)
            if ms == 75:
                assert x == y
            else:
                assert after < before and after < .7
                assert w <= u
            rows.append(dict(voice=v, ms=ms, boundaryDb=[before, after], peakStepDb=[u, w]))
    (root/f"{name}.json").write_bytes(encode(rows))
    return pairs


if __name__ == "__main__":
    guards()
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        root.mkdir(parents=True)
        for ms in GATES:
            (root/f"me-{ms}.ostf").write_bytes(unequal("m", 2*ms, 200))
    with ProcessPoolExecutor(max_workers=2) as pool:
        compact, extended = pool.map(check, [(root, name) for name in ("compact", "extended")])
    for tag, lead, lower in (("", compact, extended), ("-swap", extended, compact)):
        mixes = []
        for stems in zip(lead[0], lower[1], strict=True):
            plan = _mix_plan([(None, s[0]) for s in stems])
            mixes.append(samples(_mix_pcm(plan, stems)))
        matched(root/f"duet{tag}-ab.wav", mixes)
