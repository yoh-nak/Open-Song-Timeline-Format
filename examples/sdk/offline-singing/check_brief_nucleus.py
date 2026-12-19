"""Measure short Spanish /e/ after Japanese lyrics with the v7 engine."""
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from check_phrase_v7 import capabilities, connected_singer, encode, matched, samples
from check_quick_ne_core import error, take
from check_unequal_vowel_core import unequal
from check_z_opening import resume
from negotiate import _mix_pcm, _mix_plan, _project_score


def spectrum(x):
    # Relative magnitudes below 4 kHz in the first two thirds of the
    # vowel. A uniform gain change cannot improve this comparison.
    n = 2*len(x)//3
    window = [v*(.5-.5*math.cos(math.tau*i/(n-1))) for i, v in enumerate(x[:n])]
    bins = []
    for k in range(1, n//12+1):
        c = 2*math.cos(math.tau*k/n)
        p = q = 0.
        for v in window:
            p, q = v+c*p-q, p
        bins.append(math.sqrt(max(0., p*p+q*q-c*p*q)))
    norm = math.hypot(*bins)
    return [v/norm for v in bins]


def check(args):
    root, name = args
    flags = connected_singer(name)+["--phrase-v7"]
    base, protected = [capabilities(flags+extra) for extra in ([], ["--brief-nucleus"])]

    def requests(ms):
        source = (root/f"me-{ms}.ostf").read_bytes()
        assert source == unequal("m", 2*ms, 160)
        return _project_score(source, (), None, False)[0]

    refs = [take(r, base, name) for r in requests(160)]
    rows = []
    for ms in (12, 10, 20):
        pairs = []
        for req, ref in zip(requests(ms), refs, strict=True):
            before, after = [take(req, caps, name) for caps in (base, protected)]
            pairs.append((before, after))
            job, states, pcm = after
            assert job["phonemes"] == before[0]["phonemes"]
            assert [s["frame"] for s in states] == [s["frame"] for s in before[1]]
            assert [t["bpm"] for t in job["tempos"]] == [120, 125]
            assert [p["symbol"] for p in job["phonemes"][6:9]] == ["m", "e", "o"]
            start, end = [s["frame"]-job["pcm"]["startFrame"] for s in states[7:9]]
            assert end-start == 48*ms
            if ms == 20:
                assert pcm == before[2]
                continue
            assert pcm[:2*start] == before[2][:2*start] == ref[2][:2*start]
            x, y, z = [samples(t[2])[start:end] for t in (before, after, ref)]
            a, b = error(x, z), error(y, z)
            voice = job["voice"]["id"]
            print(name, voice, ms, round(a, 2), round(b, 2), flush=True)
            assert b < a and y[:len(y)//2] == z[:len(y)//2]
            assert max(map(abs, samples(pcm))) < 32767
            if ms == 12:
                phases = [resume((j, p, s), name, 7) for j, s, p in (before, after)]
                assert phases[0] == phases[1]
                assert resume((job, pcm, states), name, 8) == phases[1][end-start:]
            reference = spectrum(z)
            distances = [math.dist(spectrum(w), reference) for w in (x, y)]
            assert distances[1] < distances[0], distances
            rows.append(dict(voice=voice, ms=ms, baseErrorDb=a, protectedErrorDb=b,
                             spectralDistances=distances))
        if ms == 12:
            mixes = []
            for stems in zip(*pairs, strict=True):
                plan = _mix_plan([(None, stem[0]) for stem in stems])
                mixes.append(samples(_mix_pcm(plan, stems)))
            matched(root/f"{name}-ab.wav", mixes)
    (root/f"{name}.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        root.mkdir(parents=True)
        for ms in (10, 12, 20, 160):
            (root/f"me-{ms}.ostf").write_bytes(unequal("m", 2*ms, 160))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(root, name) for name in ("compact", "extended")]))
