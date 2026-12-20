"""Check the two sides of the /n/ second resonance and two crossings."""
import json
from pathlib import Path
import secrets
import sys

from check_back_crossing import (NAME, blind, check_pack, check_page, encode, engine,
                                 excerpt, page, phrase, previous, run, same)
from check_low_no import trace
from check_nasal_rate import timed
from check_short_descent import measure


# Sounding endpoints (including pitch curves), in cents relative to MIDI 0.
CASES = {"below": (8000, 7400), "near": (8150, 7600),
         "cross": (8200, 7600), "above": (8700, 8100)}


def interval(high, low):
    data = json.loads(timed(56))
    curves = data["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curves[0]["points"][1]["value"] = high-8200
    curves[1]["points"][0]["value"] = low-7800
    return encode(data)


def render_pairs(root):
    root.mkdir(parents=True)
    for flag in (False, True):
        prior = None
        for label, endpoints in CASES.items():
            data = interval(*endpoints)
            if not flag:
                (root/f"{label}.ostf").write_bytes(data)
            dest = root/f"{label}-{'revised' if flag else 'base'}"
            reports = run(data, dest, engine(flag), strict=True, mix=True, reuse=prior)
            if prior:
                assert reports[1]["mode"] == "reused"
            print(dest.name, [r["mode"] for r in reports], flush=True)
            prior = dest

    run(interval(*CASES["near"]), root/"fresh", engine(True), strict=True, mix=True)


def verify(root):
    same(root/"near-revised", root/"fresh")
    results = []
    for label, (high, low) in CASES.items():
        assert (root/f"{label}.ostf").read_bytes() == interval(high, low)
        old, new = root/f"{label}-base", root/f"{label}-revised"
        ref, x, first = previous(old, 0)
        job, y, second = previous(new, 0)
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert "-backcrossing4-" in job["capabilities"]["engineId"]
        assert previous(old, 1)[1:] == previous(new, 1)[1:]
        if label != "below":
            for folder in (old, new):
                modes = [json.loads((folder/f"{i}.report.json").read_bytes())["mode"] for i in (0, 1)]
                assert modes == ["partial", "reused"]
        origin = job["pcm"]["startFrame"]
        n, vowel = job["phonemes"][22:24]
        assert (n["symbol"], vowel["symbol"]) == ("n", "ɯ")
        assert (n["startFrame"], n["endFrame"]) == (158520, 160200)
        start = 158520-origin
        assert x[:2*start] == y[:2*start]
        assert x[2*(171840-origin):] == y[2*(171840-origin):]
        phase = trace(ref, first, 22, NAME, x)
        assert phase == trace(job, second, 22, NAME, y)
        a, b = [measure(p, start, 1680, phase, high, low) for p in (x, y)]
        for m in (a, b):
            assert m["weak9"] == 0
            m["maxRaw9Cents"] = max(abs(r["raw9"]["cents"]) for r in m["rows"])
        print(label, [{k:v for k,v in m.items() if k != "rows"} for m in (a,b)], flush=True)
        h2 = [880*2**((v-6900)/1200) for v in (high, low)]
        crosses = h2[0] > 1740 > h2[1]
        assert crosses == (label in ("near", "cross"))
        if crosses:
            assert b["maxRaw9Cents"] < a["maxRaw9Cents"]
            assert b["maxAlignedCents"] < a["maxAlignedCents"]
            assert abs(b["nasalDb"]-a["nasalDb"]) < .3
            assert abs(b["vowelDb"]-a["vowelDb"]) < .01
            assert [i for i,(u,v) in enumerate(zip(first, second, strict=True)) if u != v] == [23]
            excerpt(new, 0, 159360, 166020, engine(True))
        else:
            assert x == y and first == second
        results.append(dict(case=label, h2Hz=h2, before=a, after=b))
    (root/"intervals.json").write_bytes(encode(results))
    cases = [(label, part) for label in ("near", "cross") for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
