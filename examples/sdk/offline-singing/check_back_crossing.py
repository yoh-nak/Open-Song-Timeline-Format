"""Check a descending second harmonic crossing the nasal resonance before ɯ."""
import math
from pathlib import Path
from statistics import median
import secrets
import sys

from check_unrounded_join import (analyze, blind, check_pack, check_page, command, db, encode,
                                  estimate, excerpt, page, phrase, previous, same, samples, save, score)
from check_mu_release import run


NAME = "compact-unrounded"


def engine(revised):
    return command(NAME, True)+(["--back-crossing"] if revised else [])


def render_pairs(root):
    root.mkdir(parents=True)
    for falling, label in ((False, "rise"), (True, "fall")):
        data = score(falling)
        (root/(label+".ostf")).write_bytes(data)
        for mode in ("base", "revised"):
            folder = root/(label+"-"+mode)
            run(data, folder, engine(mode == "revised"), strict=True, mix=True)
            print(folder.name, flush=True)
    reports = run(score(True), root/"edit", engine(True), strict=True, mix=True, reuse=root/"rise-revised")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    same(root/"edit", root/"fall-revised")
    print("edit matched", flush=True)


def windows(x, center, hz):
    results = []
    for ms in (9, 12, 16, 20):
        half = 24*ms
        item = estimate(x[center-half:center+half], window_ms=ms)
        if item["status"] == "estimated":
            item["errorCents"] = 1200*math.log2(item["hz"]/hz)
        results.append(dict(ms=ms, **item))
    return results


def control():
    # Same 60 ms descent as the fixture with fixed harmonic weights.
    phase = 0.
    wave = []
    for i in range(2880):
        t = i/2880
        hz = 440*2**((8700-1100*t*t*(3-2*t)-6900)/1200)
        if i == 1800:
            reference = hz
        phase += math.tau*hz/48000
        wave.append(round(5000*(math.sin(phase)+.8*math.sin(2*phase))))
    rows = windows(wave, 1800, reference)
    assert abs(rows[1]["errorCents"]) < 2
    return rows


def verify(root):
    same(root/"edit", root/"fall-revised")
    for v in (0, 1):
        assert previous(root/"rise-base", v)[1:] == previous(root/"rise-revised", v)[1:]
    assert previous(root/"fall-base", 1)[1:] == previous(root/"fall-revised", 1)[1:]
    phases, results = [], []
    for mode in ("base", "revised"):
        folder = root/("fall-"+mode)
        job, raw, states = previous(folder, 0)
        rows, phase = analyze(folder, NAME)
        phases.append(phase)
        assert len(rows) == 49 and all(r["status"] == "estimated" for r in rows)
        focus = next(r for r in rows if r["frame"] == 159120)
        errors = [abs(r["errorCents"]) for r in rows if 157320 <= r["frame"] < 160200]
        assert len(errors) == 12
        x = samples(raw)
        a = 157320-job["pcm"]["startFrame"]
        assert max(map(abs,x[a:a+14520])) < 32767
        stats = dict(mode=mode, medianCents=median(errors), maxCents=max(errors),
                     nasalDb=db(x[a:a+2880]), vowelDb=db(x[a+2880:a+14520]),
                     windows=windows(x, a+1800, focus["phaseHz"]))
        results.append(stats)
        print(stats, flush=True)
        cmd = engine(mode == "revised")
        whole, report = excerpt(folder, 0, 141120, 177840, cmd)
        if mode == "revised":
            edges = [141120, 157320, 159120, 160200, 177840]
            assert b"".join(excerpt(folder, 0, a, b, cmd)[0]
                            for a,b in zip(edges, edges[1:])) == whole
        save(root/("fall-"+mode+"-phrase"), whole, report)
    assert phases[0] == phases[1]
    before, after = results
    assert before["maxCents"] > 50 and after["maxCents"] < 25
    assert abs(after["nasalDb"]-before["nasalDb"]) < .2
    assert abs(after["vowelDb"]-before["vowelDb"]) < .01
    for a,b in zip(before["windows"][:3], after["windows"][:3], strict=True):
        assert abs(b["errorCents"]) < abs(a["errorCents"])
    (root/"crossing.json").write_bytes(encode(dict(control=control(), takes=results)))
    cases = [("fall", "lead"), ("fall", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
