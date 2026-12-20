"""Short /nɯ/ descents: separate window bias from resonator memory."""
from bisect import bisect_right
import math
from pathlib import Path
import secrets
import sys

from check_back_crossing import (NAME, blind, check_pack, check_page, db, encode, engine,
                                 estimate, excerpt, page, phrase, previous, run, samples)
from check_low_no import trace
from check_nasal_rate import timed


TICKS = (48, 52, 56)


def render_pairs(root):
    root.mkdir(parents=True)
    for ticks in TICKS:
        data = timed(ticks)
        (root/f"{ticks}.ostf").write_bytes(data)
        for flag in (False, True):
            out = root/f"{ticks}-{'revised' if flag else 'base'}"
            run(data, out, engine(flag), strict=True, mix=True)


def straighten(x, cycles, center):
    # Use the authored glide to interpret period drift within a window.
    # This is a score-conditioned diagnostic, never an independent F0 test.
    step = cycles[center]-cycles[center-1]
    window = []
    for offset in range(-288, 288):
        target = cycles[center]+offset*step
        left = bisect_right(cycles, target)-1
        assert 0 <= left < len(x)-1
        fraction = (target-cycles[left])/(cycles[left+1]-cycles[left])
        window.append(x[left]+fraction*(x[left+1]-x[left]))
    return window


def measure(pcm, start, length, phase, high=8700, low=7600):
    x = samples(pcm)
    stop = start+length
    assert max(map(abs, x[start:stop+11640])) < 32767
    voice = x[start:stop]
    cycles = [0.]
    for k in range(1, length):
        t = k/length
        step = 440*2**((high-6900-(high-low)*t*t*(3-2*t))/1200)/48000
        assert abs((phase[k]-phase[k-1]) % 1-step) < 1e-9
        cycles.append(cycles[-1]+step)
    sine = [round(12000*math.sin(math.tau*v)) for v in cycles]
    rows = []
    for k in range(480, length-479, 120):
        hz = 48000*(cycles[k]-cycles[k-1])
        row = dict(offset=k)
        for label, window in (("raw9", voice[k-216:k+216]),
                              ("raw", voice[k-288:k+288]), ("sine", sine[k-288:k+288]),
                              ("aligned", straighten(voice, cycles, k)),
                              ("control", straighten(sine, cycles, k))):
            result = estimate(window, window_ms=len(window)//48)
            if "hz" in result:
                result["cents"] = 1200*math.log2(result["hz"]/hz)
            row[label] = result
        assert abs(row["control"]["cents"]) < 1
        rows.append(row)
    return dict(rows=rows, nasalDb=db(voice), vowelDb=db(x[stop:stop+11640]),
                weak9=sum(r["raw9"]["status"] == "weak" for r in rows),
                weak=sum(r["raw"]["status"] == "weak" for r in rows),
                maxAlignedCents=max(abs(r["aligned"]["cents"]) for r in rows),
                minAlignedCorrelation=min(r["aligned"]["correlation"] for r in rows))


def verify(root):
    results = []
    for ticks in TICKS:
        assert (root/f"{ticks}.ostf").read_bytes() == timed(ticks)
        old, new = root/f"{ticks}-base", root/f"{ticks}-revised"
        ref, x, first = previous(old, 0)
        job, y, second = previous(new, 0)
        assert previous(old, 1)[1:] == previous(new, 1)[1:]
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert "-backcrossing4-" in job["capabilities"]["engineId"]
        assert [i for i,(a,b) in enumerate(zip(first, second, strict=True)) if a != b] == [23]
        n, vowel = job["phonemes"][22:24]
        assert (n["symbol"], vowel["symbol"]) == ("n", "ɯ")
        start = 160200-30*ticks
        assert (n["startFrame"], n["endFrame"]) == (start, 160200)
        origin = job["pcm"]["startFrame"]
        assert x[:2*(start-origin)] == y[:2*(start-origin)]
        assert x[2*(171840-origin):] == y[2*(171840-origin):]
        phase = trace(ref, first, 22, NAME, x)
        assert phase == trace(job, second, 22, NAME, y)
        a, b = [measure(p, start-origin, ticks*30, phase) for p in (x, y)]
        print(ticks, [{k:v for k,v in m.items() if k != "rows"} for m in (a,b)], flush=True)
        assert b["weak9"] <= a["weak9"]
        assert b["maxAlignedCents"] < a["maxAlignedCents"]
        assert b["minAlignedCorrelation"] > a["minAlignedCorrelation"]
        assert abs(b["nasalDb"]-a["nasalDb"]) < .2
        assert abs(b["vowelDb"]-a["vowelDb"]) < .01
        results.append(dict(ticks=ticks, before=a, after=b))
        if ticks == 56:
            edges = (141120, start, start+840, 160200, 177840)
            parts = [excerpt(new, 0, lo, hi, engine(True))[0] for lo,hi in zip(edges, edges[1:])]
            assert b"".join(parts) == y[2*(edges[0]-origin):2*(edges[-1]-origin)]
    (root/"slides.json").write_bytes(encode(results))
    cases = [(str(t), part) for t in TICKS for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
