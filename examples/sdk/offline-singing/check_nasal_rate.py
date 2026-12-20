"""Check a one-tick move across the 90 ms nasal slide limit."""
import json
import math
from pathlib import Path
import secrets
from statistics import median
import sys

from check_back_crossing import (NAME, blind, check_pack, check_page, db, encode, engine,
                                 estimate, excerpt, page, phrase, previous, run, same, samples,
                                 save, score)
from check_low_no import trace


def timed(ticks):
    data = json.loads(score(True))
    clip = data["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    vowel, nasal = perf["phonemeEvents"][21:23]
    cut = clip["notes"][11]["start"]-ticks
    vowel["duration"] = cut-vowel["start"]
    nasal.update(start=cut, duration=ticks)
    perf["pitchCurves"][0]["points"][1]["at"] = cut
    return encode(data)


def render_pairs(root):
    root.mkdir(parents=True)
    for ticks in (144, 145, 160):
        data = timed(ticks)
        (root/f"{ticks}.ostf").write_bytes(data)
        for revised in (False, True):
            folder = root/f"{ticks}-{'revised' if revised else 'base'}"
            run(data, folder, engine(revised), strict=True, mix=True)
            print(folder.name, flush=True)
    reports = run(timed(145), root/"edit", engine(True), strict=True, mix=True, reuse=root/"144-revised")
    print([r["mode"] for r in reports], flush=True)
    same(root/"edit", root/"145-revised")


def measure(folder, ticks):
    job, pcm, states = previous(folder, 0)
    phase = trace(job, states, 22, NAME, pcm)
    x = samples(pcm)
    n, vowel = job["phonemes"][22:24]
    assert n["symbol"] == "n" and vowel["symbol"] == "ɯ"
    assert n["startFrame"] == 160200-30*ticks and n["endFrame"] == 160200
    start = n["startFrame"]-job["pcm"]["startFrame"]
    stop = start+30*ticks
    # The pitch reaches the vowel target after 90 ms, even if the
    # consonant continues. Measure the same 18 window centers throughout.
    errors = []
    for offset in range(120, 4320, 240):
        at = start+offset
        result = estimate(x[at-288:at+288])
        assert result["status"] == "estimated"
        hz = (phase[offset]-phase[offset-1]) % 1 * 48000
        t = offset/4320
        expected = 8700-1100*t*t*(3-2*t)
        assert abs(6900+1200*math.log2(hz/440)-expected) < .001
        errors.append(abs(1200*math.log2(result["hz"]/hz)))
    assert max(map(abs, x[start:stop+11640])) < 32767
    return dict(maxCents=max(errors), medianCents=median(errors), nasalDb=db(x[start:stop]),
                vowelDb=db(x[stop:stop+11640])), phase


def verify(root):
    same(root/"edit", root/"145-revised")
    modes = [json.loads((root/"edit"/f"{v}.report.json").read_bytes())["mode"] for v in (0, 1)]
    assert modes == ["full", "reused"]
    rows = []
    for ticks in (144, 145, 160):
        old, new = root/f"{ticks}-base", root/f"{ticks}-revised"
        assert previous(old, 1)[1:] == previous(new, 1)[1:]
        ref, x, first = previous(old, 0)
        job, y, second = previous(new, 0)
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert "-backcrossing4" in job["capabilities"]["engineId"]
        assert ref["capabilities"]["timing"] == job["capabilities"]["timing"]
        assert [i for i,(a,b) in enumerate(zip(first, second, strict=True)) if a != b] == [23]
        start = 160200-ticks*30
        origin = job["pcm"]["startFrame"]
        assert x[:2*(start-origin)] == y[:2*(start-origin)]
        assert x[2*(171840-origin):] == y[2*(171840-origin):]
        before, phase = measure(old, ticks)
        after, revised = measure(new, ticks)
        assert phase == revised
        assert after["maxCents"] < 20 and before["maxCents"] > 30
        assert abs(after["nasalDb"]-before["nasalDb"]) < .2
        assert abs(after["vowelDb"]-before["vowelDb"]) < .01
        row = dict(ticks=ticks, durationMs=ticks*.625, before=before, after=after)
        print(row, flush=True)
        rows.append(row)
        if ticks > 144:
            cmd = engine(True)
            whole, report = excerpt(new, 0, 141120, 177840, cmd)
            edges = (141120, start, start+4320, 160200, 177840)
            assert b"".join(excerpt(new, 0, a, b, cmd)[0] for a,b in zip(edges, edges[1:])) == whole
            save(root/f"{ticks}-phrase", whole, report)
    (root/"rates.json").write_bytes(encode(dict(modes=modes, rows=rows)))
    cases = [(str(ticks), part) for ticks in (145, 160) for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
