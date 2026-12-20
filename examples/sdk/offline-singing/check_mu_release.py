"""Verify m and n openings when just the preceding low note changes direction."""
import json
from pathlib import Path
import secrets

from check_mu_pole import (blind, change, check_pack, check_page, db, encode, engine, excerpt,
                           page, phrase, previous, run, same, samples, save, source)


def command(name, revised, nasal="m"):
    return engine(name, True)+([f"--{nasal}u-release"] if revised else [])


def render_pairs(root, nasal="m"):
    rise = change(source()) if nasal == "m" else source()
    data = json.loads(rise)
    data["tracks"][1]["clips"][0]["notes"][10]["pitch"] = 68 if nasal == "m" else 71
    fall = encode(data)
    render_change(root, rise, fall, lambda name, revised: command(name, revised, nasal))


def render_change(root, rise, fall, make_command):
    root.mkdir(parents=True)
    (root/"rise.ostf").write_bytes(rise)
    (root/"fall.ostf").write_bytes(fall)
    for name in ("compact", "compact-unrounded"):
        for revised in (False, True):
            cmd = make_command(name, revised)
            rules = None
            if name == "compact":
                key = run(fall, None, cmd, inspect_only=True)[0]["capabilities"]["engineId"]
                rules = encode({"format": "ipa-map/1", "engines": {
                    key: [{"language": "ja", "from": "ɯ", "to": "u"}]}})
            tag = "-revised" if revised else "-base"
            folder = root/(name+tag)
            run(fall, folder, cmd, strict=True, mix=True, ipa_map=rules)
            old = root/(name+"-rise"+tag)
            run(rise, old, cmd, strict=True, mix=True, ipa_map=rules)
            print(name, tag, flush=True)
            if revised:
                partial = root/(name+"-edit")
                reports = run(fall, partial, cmd, strict=True, mix=True, ipa_map=rules, reuse=old)
                print(name, [r["mode"] for r in reports], flush=True)
                same(folder, partial)


def steps(x, b):
    levels = [db(x[i:i+480]) for i in range(b-2400, b+480, 480)]
    return max(abs(y-z) for y,z in zip(levels, levels[1:]))


def verify(root, nasal="m"):
    rows = []
    profiles = ("compact", "compact-unrounded")
    for name in profiles:
        old, new = root/(name+"-base"), root/(name+"-revised")
        partial = root/(name+"-edit")
        same(new, partial)
        modes = [json.loads((partial/f"{v}.report.json").read_bytes())["mode"] for v in (0, 1)]
        assert modes == ["reused", "partial"]
        for v in (0, 1):
            rise, x, points = previous(root/(name+"-rise-base"), v)
            changed, y, states = previous(root/(name+"-rise-revised"), v)
            assert x == y and points == states
            assert rise["notes"][10]["midi"] == (72 if v == 0 else 60)
        assert previous(old, 0)[1:] == previous(new, 0)[1:]
        ref, prior, points = previous(old, 1)
        job, raw, states = previous(new, 1)
        assert points == states and job["capabilities"][nasal+"uRelease"]
        assert {k for k in ref if ref[k] != job[k]} == {"capabilities", "requestId"}
        assert job["capabilities"]["timing"] == ref["capabilities"]["timing"]
        assert [n["midi"] for n in job["notes"][10:12]] == [68 if nasal == "m" else 71, 64]
        onset, vowel = job["phonemes"][22:24]
        assert onset["symbol"] == nasal and vowel["symbol"] == ("u" if name == "compact" else "ɯ")
        a = onset["startFrame"]-job["pcm"]["startFrame"]
        b = onset["endFrame"]-job["pcm"]["startFrame"]
        x, y = samples(prior), samples(raw)
        assert x[:b-38*48] == y[:b-38*48] and x[b-6*48:] == y[b-6*48:]
        assert max(map(abs, y[a:b])) < 32767
        delta = db(y[a:b])-db(x[a:b])
        before, after = steps(x,b), steps(y,b)
        assert abs(delta) < .2 and before-after > 1
        row = dict(name=name, beforeDb=before, afterDb=after, changeDb=delta)
        print(row, flush=True)
        rows.append(row)
        for mode, folder in (("base", old), ("revised", new)):
            cmd = command(name, mode == "revised", nasal)
            whole, report = excerpt(folder, 1, 141120, 177840, cmd)
            if mode == "revised":
                left, _ = excerpt(folder, 1, 141120, 159240, cmd)
                right, _ = excerpt(folder, 1, 159240, 177840, cmd)
                assert left+right == whole
            save(root/(name+"-"+mode+"-phrase"), whole, report)
    (root/"measurements.json").write_bytes(encode(rows))
    cases = [(name, part) for name in profiles for part in ("low", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--nasal", choices=("m", "n"), default="m")
    args = parser.parse_args()
    render_pairs(args.root, args.nasal)
    verify(args.root, args.nasal)
