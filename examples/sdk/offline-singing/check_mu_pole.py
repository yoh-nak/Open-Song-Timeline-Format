"""Compare labial resonance before native and explicitly mapped back vowels."""
import json
import math
from pathlib import Path
import secrets
import sys

from check_nasal_edit import change, command, source, encode, run, previous, same, samples
from check_rest_close_tail import blind, check_pack, check_page, page, db
from check_m_closure import read_stem
from checkpoint_excerpt import excerpt, save


def engine(name, revised):
    return command(name, True)+["--m-closure"]+(["--mu-pole"] if revised else [])


def render_pairs(root):
    root.mkdir(parents=True)
    original = source()
    data = change(original)
    (root/"nu.ostf").write_bytes(original)
    (root/"mu.ostf").write_bytes(data)
    for name in ("compact", "compact-unrounded"):
        for revised in (False, True):
            cmd = engine(name, revised)
            rules = None
            if name == "compact":
                key = run(data, None, cmd, inspect_only=True)[0]["capabilities"]["engineId"]
                rules = encode({"format": "ipa-map/1", "engines": {
                    key: [{"language": "ja", "from": "ɯ", "to": "u"}]}})
            folder = root/(name+("-revised" if revised else "-base"))
            run(data, folder, cmd, strict=True, mix=True, ipa_map=rules)
            print(folder.name, flush=True)
            if revised:
                old, partial = root/(name+"-nu"), root/(name+"-edit")
                run(original, old, cmd, strict=True, mix=True, ipa_map=rules)
                reports = run(data, partial, cmd, strict=True, mix=True, ipa_map=rules, reuse=old)
                assert [r["mode"] for r in reports] == ["partial", "partial"]
                same(folder, partial)
                print(name, "edit", flush=True)


def peak(x):
    # Fit the strongest low partial during the rising approach, before the vowel.
    import cmath
    assert len(x) == 960
    window = [v*math.sin(math.pi*i/959)**2 for i,v in enumerate(x)]

    def amplitude(hz):
        z = cmath.exp(-2j*math.pi*hz/48000)
        y = 0j
        for v in window:
            y = y*z+v
        return abs(y)

    hz = max(range(200, 401), key=amplitude)
    return hz, 20*math.log10(amplitude(4*hz)/amplitude(hz))


def bands(x):
    # Hann window, one bin per 50 Hz for a 20 ms analysis window.
    import cmath
    assert len(x)==960
    window = [v*(.5-.5*math.cos(2*math.pi*i/960)) for i,v in enumerate(x)]
    power = []
    for k in range(1,81):
        z = cmath.exp(-2j*math.pi*k/960)
        y = 0j
        for v in window:
            y = y*z+v
        power.append(abs(y)**2)
    return [10*math.log10(sum(power[a:b])/sum(power)) for a,b in ((0,15),(15,27),(27,42),(42,80))]


def phrase(folder, part):
    path = folder/("1.wav" if part == "low" else "mix.wav")
    return read_stem(path)[141120-25920:177840-25920]


def verify(root):
    rows = []
    profiles = ("compact", "compact-unrounded")
    for name in profiles:
        old, new = root/(name+"-base"), root/(name+"-revised")
        same(new, root/(name+"-edit"))
        assert previous(old, 0)[1:] == previous(new, 0)[1:]
        ref, prior, points = previous(old, 1)
        job, raw, states = previous(new, 1)
        assert points == states
        assert {key for key in ref if ref[key] != job[key]} == {"capabilities", "requestId"}
        assert job["capabilities"]["muPole"] and not ref["capabilities"].get("muPole")
        assert ref["capabilities"]["timing"] == job["capabilities"]["timing"]
        m, vowel = job["phonemes"][22:24]
        assert m["symbol"] == "m" and vowel["symbol"] == ("u" if name == "compact" else "ɯ")
        a = m["startFrame"]-job["pcm"]["startFrame"]
        b = m["endFrame"]-job["pcm"]["startFrame"]
        assert b-a == 2880
        x, y = samples(prior), samples(raw)
        assert x[:a+144] == y[:a+144] and x[b-1152:] == y[b-1152:]
        assert max(map(abs, y[a:b])) < 32767
        delta = db(y[a:b])-db(x[a:b])
        assert abs(delta) < .01
        before, after = x[a+480:a+1440], y[a+480:a+1440]
        f, old_h4 = peak(before)
        g, new_h4 = peak(after)
        assert 250 < f < 330 and abs(f-g) <= 1 and 1 < new_h4-old_h4 < 4
        old_band, new_band = bands(before)[1], bands(after)[1]
        assert 1 < new_band-old_band < 4
        row = dict(name=name, beforeHz=f, afterHz=g, beforeH4=old_h4, afterH4=new_h4,
                   beforeBand=old_band, afterBand=new_band, levelChangeDb=delta)
        rows.append(row)
        print(row, flush=True)
        for mode, folder in (("base", old), ("revised", new)):
            cmd = engine(name, mode == "revised")
            whole, report = excerpt(folder, 1, 141120, 177840, cmd)
            if mode == "revised":
                left, _ = excerpt(folder, 1, 141120, 158280, cmd)
                right, _ = excerpt(folder, 1, 158280, 177840, cmd)
                assert left+right == whole
            save(root/(name+"-"+mode+"-phrase"), whole, report)
    (root/"measurements.json").write_bytes(encode(rows))
    cases = [(name, part) for name in profiles for part in ("low", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
