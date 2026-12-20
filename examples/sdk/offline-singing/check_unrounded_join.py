"""Estimate lead pitch from mono PCM before comparing with glottal phase."""
import json
import math
from statistics import median
from pathlib import Path
import secrets
import sys
from check_wide_n_descent import (blind, check_pack, check_page, db, encode, engine, excerpt,
                                  page, phrase, previous, render_change, same, samples, save,
                                  score, trace)


def command(name, revised):
    return engine(name, True)+(["--unrounded-join"] if revised else [])


def render_pairs(root):
    render_change(root, score(False), score(True), command)


def estimate(window, *, window_ms=12):
    """Centered normalized difference, 9–20 ms at 48 kHz. No pitch target."""
    if window_ms not in (9, 12, 16, 20) or len(window) != 48*window_ms:
        raise ValueError("expected 9, 12, 16 or 20 ms of 48 kHz PCM")
    span = len(window)-216
    mean = sum(window)/len(window)
    x = [v-mean for v in window]
    if sum(v*v for v in x) < len(x)*32**2:
        return dict(status="quiet")

    def similarity(lag):
        start = (len(x)-lag-span)//2
        left = x[start:start+span]
        right = x[start+lag:start+lag+span]
        power = sum(a*a+b*b for a,b in zip(left,right))
        return 2*sum(a*b for a,b in zip(left,right))/power if power else 0.

    scores = [similarity(lag) for lag in range(19, 202)]
    peaks = [k for k in range(1, len(scores)-1) if scores[k-1] < scores[k] >= scores[k+1]]
    best = max((scores[k] for k in peaks), default=0.)
    if best < .82:
        return dict(status="weak", correlation=best)
    k = next(k for k in peaks if scores[k] >= .94*best)
    a,b,c = scores[k-1:k+2]
    lag = k+19+.5*(a-c)/(a-2*b+c)
    return dict(status="estimated", hz=48000/lag, correlation=b)


def analyze(folder, name):
    import cmath
    job, pcm, states = previous(folder, 0)
    x = samples(pcm)
    origin = job["pcm"]["startFrame"]
    frames = range(154080, 165601, 240)
    # No reference pitch, phase, or preceding estimate enters the period search.
    rows = [dict(frame=f, **estimate(x[f-origin-288:f-origin+288])) for f in frames]
    phase = trace(job, states, 21, name, pcm)
    for row in rows:
        f = row["frame"]
        k = f-states[21]["frame"]
        ref = (phase[k]-phase[k-1]) % 1 * 48000
        row["phaseHz"] = ref
        if row["status"] == "estimated":
            diff = 1200*math.log2(row["hz"]/ref)
            row["errorCents"] = diff
            if abs(abs(diff)-1200) < 100:
                row["status"] = "octave-disagreement"
        # Project the same window onto the independently recorded source phase.
        i = f-origin
        window = [v*math.sin(math.pi*n/575)**2 for n,v in enumerate(x[i-288:i+288])]
        phasors = [cmath.exp(-2j*math.pi*t) for t in phase[k-288:k+288]]
        f0 = abs(sum(v*z for v,z in zip(window, phasors, strict=True)))
        h2 = abs(sum(v*z*z for v,z in zip(window, phasors, strict=True)))
        row["h2OverF0Db"] = 20*math.log10(h2/f0) if f0 and h2 else None
    return rows, phase


def controls():
    import random
    rng = random.Random(91)
    for dc in (0, 10000):
        assert estimate([dc]*576)["status"] == "quiet"
        assert estimate([dc+rng.randint(-3000, 3000) for _ in range(576)])["status"] == "weak"
        for hz in (260, 440, 659.25, 1174.66, 1320, 1800):
            for h2 in (0, .7, 2):
                phase = [math.tau*hz*i/48000 for i in range(576)]
                result = estimate([dc+round(6000*(math.sin(t)+h2*math.sin(2*t))) for t in phase])
                assert result["status"] == "estimated" and abs(1200*math.log2(result["hz"]/hz)) < 2


def verify(root):
    controls()
    name = "compact-unrounded"
    for profile in ("compact", name):
        same(root/(profile+"-edit"), root/(profile+"-revised"))
        modes = [json.loads((root/(profile+"-edit")/f"{v}.report.json").read_bytes())["mode"]
                 for v in (0, 1)]
        assert modes == ["partial", "reused"]
        for tag in ("", "-rise"):
            for voice in (0, 1):
                old, a, _ = previous(root/(profile+tag+"-base"), voice)
                new, b, _ = previous(root/(profile+tag+"-revised"), voice)
                assert "+nasal-core/3" in new["capabilities"]["range"]["stateFormat"]
                assert {k for k in old if old[k] != new[k]} == {"capabilities", "requestId"}
                if profile == "compact" or voice:
                    assert a == b
                else:
                    x, y = samples(a), samples(b)
                    cut = 160200-new["pcm"]["startFrame"]
                    assert x[:cut-1200] == y[:cut-1200] and x[cut+11640:] == y[cut+11640:]
                    assert max(map(abs,y[cut-1200:cut+11640])) < 32767
    results = []
    for tag in ("", "-rise"):
        phases = []
        for mode in ("base", "revised"):
            folder = root/(name+tag+"-"+mode)
            rows, phase = analyze(folder, name)
            phases.append(phase)
            accepted = [abs(r["errorCents"]) for r in rows if r["status"] == "estimated"]
            disagreements = [r["frame"] for r in rows if r["status"] == "octave-disagreement"]
            join = [r for r in rows if abs(r["frame"]-160200) <= 360]
            assert len(rows) == 49 and len(accepted) >= 45
            assert disagreements == ([159840, 160080, 160320] if not tag and mode == "base" else [])
            row = dict(take=folder.name, accepted=len(accepted), octaveFrames=disagreements,
                       medianAbsCents=median(accepted), maxAbsCents=max(accepted),
                       joinH2Db=median(r["h2OverF0Db"] for r in join))
            print(row, flush=True)
            results.append(dict(row, windows=rows))
        assert phases[0] == phases[1]
    assert results[0]["joinH2Db"]-results[1]["joinH2Db"] > 2
    (root/"pcm-pitch.json").write_bytes(encode(results))
    for mode in ("base", "revised"):
        folder = root/(name+"-"+mode)
        cmd = command(name, mode == "revised")
        whole, report = excerpt(folder, 0, 141120, 177840, cmd)
        if mode == "revised":
            edges = [141120, 159840, 160200, 160320, 177840]
            assert b"".join(excerpt(folder, 0, a, b, cmd)[0]
                            for a,b in zip(edges, edges[1:])) == whole
        save(root/(name+"-"+mode+"-phrase"), whole, report)
    cases = [(name+tag, part) for tag in ("", "-rise") for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
