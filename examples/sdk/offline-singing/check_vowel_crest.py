"""Move the lower /ɯ/ pitch crest without moving phonemes or the tempo map."""
import json
import math
from pathlib import Path
import secrets
import sys

from check_vowel_turn import (NAME, blind, check_pack, check_page, check_timing, command,
                              encode, estimate, excerpt, page, previous, read, run, samples,
                              score, trace)


TICKS = (18, 24, 32, 40)


def moved(ticks):
    data = json.loads(score(400))
    curves = data["tracks"][1]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
    curve = next(c for c in curves if c["targetNoteId"] == "lower.11")
    curve["points"][1]["at"] = 4488+ticks
    return encode(data)


def render(root):
    root.mkdir(parents=True)
    for flag in (False, True):
        prior = None
        for ticks in TICKS:
            data = moved(ticks)
            if not flag:
                (root/f"{ticks}.ostf").write_bytes(data)
            folder = root/f"{ticks}-{'revised' if flag else 'base'}"
            reports = run(data, folder, command(flag), strict=True, mix=True, reuse=prior)
            print(folder.name, [r["mode"] for r in reports], flush=True)
            prior = folder


def residual(signal, k, hz, ms):
    h = 24*ms
    result = estimate(signal[k-h:k+h], window_ms=ms)
    if "hz" in result:
        result["cents"] = 1200*math.log2(result["hz"]/hz)
    return result


def compare(before, after, phase, turn):
    # A finite window can miss the apex even on a pure sine. Keep that
    # estimate separate rather than subtracting it from a different waveform.
    sine = [round(12000*math.sin(math.tau*t)) for t in phase[:turn+6400]]
    rows = []
    for k in sorted({*range(360, turn+6001, 120), turn, turn+151}):
        hz = (phase[k]-phase[k-1]) % 1 * 48000
        for ms in (9, 12):
            rows.append(dict(offset=k, ms=ms, phaseHz=hz, sine=residual(sine, k, hz, ms),
                             before=residual(before, k, hz, ms), after=residual(after, k, hz, ms)))
    return rows


def verify(root):
    results = []
    for ticks in TICKS:
        old, new = root/f"{ticks}-base", root/f"{ticks}-revised"
        assert (root/f"{ticks}.ostf").read_bytes() == moved(ticks)
        assert previous(old, 0)[1:] == previous(new, 0)[1:]
        ref, x, first = previous(old, 1)
        job, y, second = previous(new, 1)
        check_timing(job)
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert "-vowelturn3-" in job["capabilities"]["engineId"]
        assert first[23]["frame"] == second[23]["frame"] == 158344
        start = 158344-job["pcm"]["startFrame"]
        assert x[:2*start] == y[:2*start]
        assert x[2*(start+13567):] == y[2*(start+13567):]
        phase = trace(ref, first, 23, NAME, x)
        assert phase == trace(job, second, 23, NAME, y)
        turn = next(c for c in job["pitchCurves"] if c["targetNoteId"] == "lower.11")["points"][1]["frame"]-158344
        for k in range(1, turn+1):
            hz = (phase[k]-phase[k-1]) % 1 * 48000
            assert abs(6900+1200*math.log2(hz/440)-(6335+465*k/turn)) < .001
        rows = compare(samples(x)[start:], samples(y)[start:], phase, turn)
        for ms in (9, 12):
            peak, = [r for r in rows if r["offset"] == turn and r["ms"] == ms]
            print(ticks, turn, ms, [round(peak[key]["cents"], 2)
                                    for key in ("sine", "before", "after")], flush=True)
            assert abs(peak["after"]["cents"]) < abs(peak["before"]["cents"])
        results.append(dict(ticks=ticks, turn=turn, rows=rows))
        if ticks in (18, 40):
            frame = 158344+turn
            edges = (158344, frame, frame+144, frame+5280, 171911)
            chunks = [excerpt(new, 1, a, b, command(True))[0] for a,b in zip(edges, edges[1:])]
            assert b"".join(chunks) == y[2*start:2*(start+13567)]
    (root/"crest.json").write_bytes(encode(results))
    cases = [(str(t), part) for t in TICKS for part in ("lower", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=read)
    page(root, cases, frames=30791)
    check_pack(root, cases, reader=read, frames=30791)
    check_page(root, cases, frames=30791)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
