"""Two consecutive short vowels compared with aligned sustained references."""
from concurrent.futures import ProcessPoolExecutor
import math
from pathlib import Path
import sys

from check_brief_nucleus import (capabilities, connected_singer, encode, matched, resume,
                                 samples, spectrum, take, unequal)
from check_phrase_v7 import db
from negotiate import _mix_pcm, _mix_plan, _project_score

CASES = ((12, 12), (10, 10), (20, 12))


def requests(root, left, right):
    source = (root/f"me-{left}-{right}.ostf").read_bytes()
    assert source == unequal("m", 2*left, 2*right)
    return _project_score(source, (), None, False)[0]


def check(args):
    root, name = args
    caps = capabilities(connected_singer(name)+["--phrase-v7", "--brief-nucleus"])
    old = dict(caps, engineId=caps["engineId"].replace("-briefnucleus2", "-briefnucleus"))
    assert old.pop("linkedNuclei") and old["engineId"] != caps["engineId"]
    refs = [take(r, caps, name) for r in requests(root, 160, 160)]
    rows, pairs = [], []
    for left, right in CASES:
        for v, (req, longer) in enumerate(zip(requests(root, left, right),
                                             requests(root, left, 160), strict=True)):
            before, after = [take(req, c, name) for c in (old, caps)]
            job, states, pcm = after
            assert job["phonemes"] == before[0]["phonemes"]
            assert [s["frame"] for s in states] == [s["frame"] for s in before[1]]
            assert [p["symbol"] for p in job["phonemes"][7:10]] == ["e", "o", "i"]
            assert [t["bpm"] for t in job["tempos"]] == [120, 125]
            a, b, c = [s["frame"]-job["pcm"]["startFrame"] for s in states[7:10]]
            assert b-a == left*48 and c-b == right*48
            assert before[2][:2*a] == pcm[:2*a] and max(map(abs, samples(pcm))) < 32767
            x, y = samples(before[2]), samples(pcm)
            sustained = take(longer, caps, name)
            row = dict(voice=v, leftMs=left, rightMs=right)
            for phone, start, end, ref in (("e", a, b, refs[v]), ("o", b, c, sustained)):
                target = spectrum(samples(ref[2])[start:end])
                distances = [math.dist(spectrum(w[start:end]), target) for w in (x, y)]
                row[phone] = distances
                print(name, v, left, right, phone, *[round(d, 5) for d in distances], flush=True)
                assert distances[1] < distances[0]
            row["levelDeltaDb"] = [db(y[i:j])-db(x[i:j]) for i, j in ((a, b), (b, c), (c, c+960))]
            assert max(map(abs, row["levelDeltaDb"])) < 1
            assert max(map(abs, row["levelDeltaDb"][1:])) < .25
            if left == 12:
                phases = [resume((j, p, s), name, 7) for j, s, p in (before, after)]
                assert phases[0] == phases[1]
                for index, offset in ((8, b-a), (9, c-a)):
                    assert resume((job, pcm, states), name, index) == phases[1][offset:]
                pairs.append((before, after))
            rows.append(row)
    (root/f"{name}.json").write_bytes(encode(rows))
    return pairs


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        root.mkdir(parents=True)
        for left, right in (*CASES, (160, 160), *((l, 160) for l, _ in CASES)):
            (root/f"me-{left}-{right}.ostf").write_bytes(unequal("m", 2*left, 2*right))
    with ProcessPoolExecutor(max_workers=2) as pool:
        compact, extended = pool.map(check, [(root, name) for name in ("compact", "extended")])
    for tag, lead, lower in (("", compact, extended), ("-swap", extended, compact)):
        mixes = []
        for stems in zip(lead[0], lower[1], strict=True):
            plan = _mix_plan([(None, stem[0]) for stem in stems])
            assert plan["pcm"]["startFrame"] == 21600
            mixes.append(samples(_mix_pcm(plan, stems)))
        matched(root/f"duet{tag}-ab.wav", mixes)
