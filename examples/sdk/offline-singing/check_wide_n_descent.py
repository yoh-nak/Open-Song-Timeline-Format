"""Track the high nasal resonance across both sides of a descending n join."""
import json
from pathlib import Path
import secrets
import sys

from check_mu_release import (blind, check_pack, check_page, command, db, encode, excerpt, page,
                              previous, render_change, same, samples, save, source)
from check_rest_close_tail import take
from check_low_no import trace


def engine(name, revised):
    return command(name, True, "n")+(["--wide-n-descent"] if revised else [])


def render_pairs(root):
    rise = source()
    data = json.loads(rise)
    data["tracks"][0]["clips"][0]["notes"][10]["pitch"] = 87
    render_change(root, rise, encode(data), engine)


def phrase(folder, part):
    return take(folder, part)[141120-25920:177840-25920]


def measure(root, name):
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
    assert [n["midi"] for n in job["notes"][10:12]] == [87, 76]
    n, vowel = job["phonemes"][22:24]
    assert n["symbol"] == "n" and vowel["symbol"] == ("u" if name == "compact" else "ɯ")
    assert [i for i, (a,b) in enumerate(zip(points, states, strict=True)) if a != b] == [22, 23]
    assert trace(ref, points, 21, name, prior) == trace(job, states, 21, name, raw)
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
    for mode, folder in (("base", old), ("revised", new)):
        cmd = engine(name, mode == "revised")
        whole, report = excerpt(folder, 0, 141120, 177840, cmd)
        if mode == "revised":
            edges = [141120, 157320, 157800, 160200, 177840]
            parts = [excerpt(folder, 0, left, right, cmd)[0] for left, right in zip(edges, edges[1:])]
            assert b"".join(parts) == whole
        save(root/(name+"-"+mode+"-phrase"), whole, report)
    return row


def verify(root):
    profiles = ("compact", "compact-unrounded")
    rows = [measure(root, name) for name in profiles]
    (root/"measurements.json").write_bytes(encode(rows))
    cases = [(name, part) for name in profiles for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
