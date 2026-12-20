"""Track the high nasal resonance across both sides of a descending n join."""
import json
from pathlib import Path
import secrets
import argparse
import math

from check_mu_release import (blind, check_pack, check_page, command, db, encode, excerpt, page,
                              previous, render_change, same, samples, save, source)
from check_rest_close_tail import take
from check_low_no import trace


def engine(name, revised):
    return command(name, True, "n")+(["--wide-n-descent"] if revised else [])


def score(falling):
    data = json.loads(source())
    clip = data["tracks"][0]["clips"][0]
    clip["notes"][10]["pitch"] = 82
    clip["notes"][11]["pitch"] = 78
    curves = clip["vocalPerformances"][0]["pitchCurves"]
    for i, points in (
        (10, [(4272, 0), (4392, 500 if falling else -500), (4488, 0)]),
        (11, [(4488, -200 if falling else 200), (4876, 0), (5264, 0)]),
    ):
        curves.append(dict(id=f"lead.bend.{i}", targetNoteId=f"lead.{i}", unit="cents",
                           interpolation="linear", points=[dict(at=t, value=v) for t,v in points]))
    return encode(data)


def pitch_error(phases, states, falling):
    # Glottal pulses are sampled after phase advance. Start one phone earlier
    # so both positions bounding the first nasal frame are available.
    start = states[21]["frame"]
    departure, arrival = (8700, 7600) if falling else (7700, 8000)
    errors, path = [], []
    for frame in range(153721, 166021):
        if frame < 157320:
            target = 8200+(departure-8200)*(frame-153720)/3600
        elif frame < 160200:
            t = (frame-157320)/2880
            target = departure+(arrival-departure)*t*t*(3-2*t)
        else:
            target = arrival+(7800-arrival)*(frame-160200)/5820
        k = frame-start
        hz = ((phases[k]-phases[k-1]) % 1)*48000
        measured = 6900+1200*math.log2(hz/440)
        errors.append(abs(measured-target))
        if frame % 120 == 0 or frame == 166020:
            path.append([frame, round(measured, 5)])
    assert max(errors) < .001
    return dict(frames=len(errors), maxErrorCents=max(errors), trajectory=path)


def plot(root, rows):
    # Solid curves are measured phase increments. Dashed segments show the
    # authored continuation of lead.10 after its vowel has already ended.
    def x(frame):
        return 76+(frame-153720)/16

    def y(cents):
        return 306-(cents-7500)*.20

    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 380">',
           '<title>OSTF · MIDI 82 → 78 · /i/ → /n/ → /ɯ/</title>',
           '<rect width="900" height="380" fill="#fafbfc"/>',
           '<g font-family="sans-serif" font-size="16" fill="#203449">',
           '<rect x="301" y="50" width="180" height="256" fill="#e5edf4"/>',
           '<text x="24" y="29">MIDI</text><text x="177" y="29">/i/</text>',
           '<text x="378" y="29">/n/</text><text x="655" y="29">/ɯ/</text>']
    for midi in (76, 78, 80, 82, 84, 87):
        h = y(midi*100)
        svg.append(f'<path d="M76 {h}H845" stroke="#c9d2da"/><text x="35" y="{h+5}">{midi}</text>')
    for ms in (-75, 0, 60, 120, 180):
        w = x(157320+ms*48)
        svg.append(f'<text x="{w}" y="332" text-anchor="middle">{ms}</text>')
    svg.append('<text x="853" y="332">ms</text>')
    for key, color, start, label, pos in (("rise", "#0a7567", 7700, "+300", 220),
                                          ("fall", "#a03d18", 8700, "−1100", 460)):
        points = " ".join(f"{x(f):.2f},{y(c):.2f}" for f,c in rows[1][key]["trajectory"])
        svg.append(f'<path d="M301 {y(start)}L481 {y(8200)}" stroke="{color}" stroke-dasharray="5 5" fill="none"/>')
        svg.append(f'<polyline points="{points}" stroke="{color}" stroke-width="3" fill="none"/>')
        svg.append(f'<text x="{pos}" y="365" fill="{color}">Δ {label} cents</text>')
    (root/"bend-n.svg").write_bytes(("".join(svg)+"</g></svg>").encode())


def render_pairs(root, curves=False):
    if curves:
        return render_change(root, score(False), score(True), engine)
    rise = source()
    data = json.loads(rise)
    data["tracks"][0]["clips"][0]["notes"][10]["pitch"] = 87
    render_change(root, rise, encode(data), engine)


def phrase(folder, part):
    return take(folder, part)[141120-25920:177840-25920]


def measure(root, name, curves=False):
    old, new = root/(name+"-base"), root/(name+"-revised")
    partial = root/(name+"-edit")
    same(new, partial)
    modes = [json.loads((partial/f"{v}.report.json").read_bytes())["mode"] for v in (0, 1)]
    assert modes == ["partial", "reused"]
    for v in (0, 1):
        assert previous(root/(name+"-rise-base"), v)[1:] == previous(root/(name+"-rise-revised"), v)[1:]
    assert previous(old, 1)[1:] == previous(new, 1)[1:]
    ref, prior, points = previous(old, 0)
    job, raw, states = previous(new, 0)
    assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
    assert job["capabilities"]["wideNDescent"]
    assert job["capabilities"]["timing"] == ref["capabilities"]["timing"]
    assert [n["midi"] for n in job["notes"][10:12]] == ([82, 78] if curves else [87, 76])
    n, vowel = job["phonemes"][22:24]
    assert n["symbol"] == "n" and vowel["symbol"] == ("u" if name == "compact" else "ɯ")
    assert [i for i, (a,b) in enumerate(zip(points, states, strict=True)) if a != b] == [22, 23]
    phases = trace(job, states, 21, name, raw)
    assert trace(ref, points, 21, name, prior) == phases
    origin = job["pcm"]["startFrame"]
    a, b = n["startFrame"]-origin, vowel["endFrame"]-origin
    x, y = samples(prior), samples(raw)
    assert x[:a-1152] == y[:a-1152] and x[b:] == y[b:]
    assert x[a-1152:a] != y[a-1152:a] and max(map(abs, y[a-1152:b])) < 32767

    def opening(wave):
        levels = [db(wave[i:i+480]) for i in range(a-960, a+1920, 480)]
        return levels[2], max(abs(p-q) for p,q in zip(levels, levels[1:]))

    before, step = opening(x)
    after, revised = opening(y)
    assert 10 < after-before < 18 and step-revised > 4
    assert abs(db(x[a+2880:b])-db(y[a+2880:b])) < .1
    row = dict(name=name, beforeDb=before, afterDb=after, stepDb=step, revisedStepDb=revised)
    print(row, flush=True)
    if curves:
        rise, audio, saved = previous(root/(name+"-rise-revised"), 0)
        assert rise["notes"] == job["notes"] and rise["phonemes"] == job["phonemes"]
        assert rise["pitchCurves"] != job["pitchCurves"]
        row["rise"] = pitch_error(trace(rise, saved, 21, name, audio), saved, False)
        row["fall"] = pitch_error(phases, states, True)
        print(name, row["rise"]["maxErrorCents"], row["fall"]["maxErrorCents"], flush=True)
    for mode, folder in (("base", old), ("revised", new)):
        cmd = engine(name, mode == "revised")
        whole, report = excerpt(folder, 0, 141120, 177840, cmd)
        if mode == "revised":
            edges = [141120, 157320, 157800, 160200, 177840]
            parts = [excerpt(folder, 0, left, right, cmd)[0] for left, right in zip(edges, edges[1:])]
            assert b"".join(parts) == whole
        save(root/(name+"-"+mode+"-phrase"), whole, report)
    return row


def step_boundary(root):
    from check_mu_release import run
    name = "compact-unrounded"
    cmd = engine(name, True)
    for falling, label in ((False, "rise"), (True, "fall")):
        data = json.loads(score(falling))
        curves = data["tracks"][0]["clips"][0]["vocalPerformances"][0]["pitchCurves"]
        curves[0]["interpolation"] = "step"
        raw = encode(data)
        (root/f"step-{label}.ostf").write_bytes(raw)
        dest = root/f"step-{label}"
        plan = run(raw, None, cmd, inspect_only=True, pitch_plan=True)[0]["pitchPlan"]
        left, right = plan["notes"][10]["segments"]
        assert left["endFrame"] == right["startFrame"] == 157320
        assert left["lastCents"] == 0 and right["firstCents"] == (500 if falling else -500)
        run(raw, dest, cmd, strict=True, mix=True)
        job, pcm, states = previous(dest, 0)
        phases = trace(job, states, 21, name, pcm)
        start = 157320-states[21]["frame"]
        # A step exactly at the cut is not part of the departing vowel.
        for offset, target in ((-1, 8200), (0, 8200), (1440, 7900 if falling else 8100),
                               (2880, 7600 if falling else 8000)):
            k = start+offset
            hz = (phases[k]-phases[k-1]) % 1 * 48000
            assert abs(6900+1200*math.log2(hz/440)-target) < .001
        print(label, "step boundary matched", flush=True)


def verify(root, curves=False):
    profiles = ("compact", "compact-unrounded")
    rows = [measure(root, name, curves) for name in profiles]
    if curves:
        plot(root, rows)
        step_boundary(root)
    (root/"measurements.json").write_bytes(encode(rows))
    cases = [(name, part) for name in profiles for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--curves", action="store_true", help="test two linear pitch curves and a step at the nasal boundary")
    args = parser.parse_args()
    render_pairs(args.root, args.curves)
    verify(args.root, args.curves)
