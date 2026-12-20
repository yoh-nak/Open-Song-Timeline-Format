"""Measure a fast lower-voice turn on /nɯ/ without moving authored pitch."""
import json
import math
from pathlib import Path
import secrets
import sys
import wave

from check_slow_clock import (NAME, blind, check_pack, check_page, check_timing, encode,
                              engine, estimate, excerpt, page, previous, run, samples, slow, trace)
from check_back_crossing import db


def score(peak):
    data = json.loads(slow(True))
    curves = data["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curve = next(c for c in curves if c["targetNoteId"] == "lower.11")
    curve["points"][1]["value"] = peak
    return encode(data)


def command(enabled):
    return engine(True)+(["--vowel-turn"] if enabled else [])


def render(root):
    root.mkdir(parents=True)
    for flag in (False, True):
        prior = None
        for peak in (25, 200, 300, 400):
            data = score(peak)
            if not flag:
                (root/f"{peak}.ostf").write_bytes(data)
            folder = root/f"{peak}-{'revised' if flag else 'base'}"
            reports = run(data, folder, command(flag), strict=True, mix=True, reuse=prior)
            print(folder.name, [r["mode"] for r in reports], flush=True)
            prior = folder


def read(folder, part):
    with wave.open(str(folder/("1.wav" if part == "lower" else "mix.wav")), "rb") as stream:
        stream.setpos(141120-25920)
        return samples(stream.readframes(30791))


def measure(pcm, phase):
    x = samples(pcm)
    start = 158344-25920
    assert max(map(abs, x)) < 32767
    rows = []
    for k in sorted({*range(240, 6721, 120), 809}):
        hz = (phase[k]-phase[k-1]) % 1 * 48000
        at = start+k
        out = dict(offset=k, phaseHz=hz, db=db(x[at-384:at+384]))
        for ms in (9, 12):
            h = 24*ms
            r = estimate(x[at-h:at+h], window_ms=ms)
            out[f"error{ms}"] = 1200*math.log2(r["hz"]/hz) if "hz" in r else None
        rows.append(out)
    return rows


def check_release():
    # A very short descending segment cannot carry a full-strength return.
    from continuous import _turn_release
    rate = 48
    assert _turn_release(200*rate, 180*rate) == (110*rate, 1.)
    assert _turn_release(60*rate, 180*rate) == (60*rate, 1.)
    assert _turn_release(90*rate, 60*rate) == (48*rate, 1.)
    assert _turn_release(18*rate, 60*rate) == (18*rate, .5)
    for frames in (0, 1, 8*rate):
        assert _turn_release(frames, 60*rate)[1] == 0.


def verify(root):
    check_release()
    results = []
    for peak in (25, 200, 300, 400):
        old, new = root/f"{peak}-base", root/f"{peak}-revised"
        assert (root/f"{peak}.ostf").read_bytes() == score(peak)
        assert previous(old, 0)[1:] == previous(new, 0)[1:]
        ref, x, first = previous(old, 1)
        job, y, second = previous(new, 1)
        check_timing(job)
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert "-vowelturn2-" in job["capabilities"]["engineId"]
        if peak == 25:
            assert x == y and first == second
            assert (old/"mix.wav").read_bytes() == (new/"mix.wav").read_bytes()
            continue
        for folder in (old, new):
            assert [json.loads((folder/f"{i}.report.json").read_bytes())["mode"]
                    for i in (0, 1)] == ["reused", "partial"]
        assert x != y
        assert x[:2*(158344-25920)] == y[:2*(158344-25920)]
        assert x[2*(171911-25920):] == y[2*(171911-25920):]
        phase = trace(ref, first, 23, NAME, x)
        assert phase == trace(job, second, 23, NAME, y)
        for k in range(1, 6721):
            hz = (phase[k]-phase[k-1]) % 1 * 48000
            if k <= 809:
                expected = 6335+(peak+65)*k/809
            elif k <= 3472:
                expected = 6400+peak*(1-79/364*(k-809)/2663)
            else:
                expected = 6400+peak*285/364*(7747-k)/4275
            assert abs(6900+1200*math.log2(hz/440)-expected) < .001
        before, after = (measure(p, phase) for p in (x, y))
        for rows in (before, after):
            print(peak, [(r["offset"], r["error9"], r["error12"]) for r in rows if r["offset"] == 809],
                  max(abs(r["error9"]) for r in rows if r["offset"] >= 960), flush=True)
        turn = next(i for i, r in enumerate(after) if r["offset"] == 809)
        for key in ("error9", "error12"):
            assert all(r[key] is not None for r in before+after)
            assert abs(after[turn][key]) < abs(before[turn][key])
            # Include the full recovery and 13 ms after the filter returns.
            assert sum(abs(r[key]) for r in after[turn+1:]) < sum(abs(r[key]) for r in before[turn+1:])
        results.append(dict(peak=peak, before=before, after=after))
        if peak == 300:
            edges = (158344, 159153, 161816, 164433, 166091)
            parts = [excerpt(new, 1, a, b, command(True))[0] for a,b in zip(edges, edges[1:])]
            assert b"".join(parts) == y[2*(edges[0]-25920):2*(edges[-1]-25920)]
    (root/"turn.json").write_bytes(encode(results))
    cases = [(str(p), part) for p in (200, 300, 400) for part in ("lower", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=read)
    page(root, cases, frames=30791)
    check_pack(root, cases, reader=read, frames=30791)
    check_page(root, cases, frames=30791)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
