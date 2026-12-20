"""Measure upper /nu/ onsets and verify checkpoint recovery in a duet."""
import json
from pathlib import Path
import secrets
import sys

from check_unrounded_switch import engine, source, score, encode, run, previous, samples, db
from check_rest_close_tail import blind, check_pack, check_page, page, take
from checkpoint_excerpt import excerpt, save


def command(name, revised):
    return engine(name)+["--nasal-core"]+(["--nu-onset"] if revised else [])


def render_pairs(root):
    root.mkdir(parents=True)
    for name in ("compact", "extended"):
        data = source() if name == "compact" else score("u")
        (root/(name+".ostf")).write_bytes(data)
        for mode in ("base", "revised"):
            cmd = command(name, mode == "revised")
            rules = None
            if name == "compact":
                plan = run(data, None, cmd, inspect_only=True)
                key = plan[0]["capabilities"]["engineId"]
                rules = encode({"format": "ipa-map/1", "engines": {
                    key: [{"language": "ja", "from": "ɯ", "to": "u"}]}})
            run(data, root/(name+"-"+mode), cmd, strict=True, mix=True, ipa_map=rules)
            print(name, mode, flush=True)


def phrase(folder, part):
    return take(folder, part)[141120-25920:177840-25920]


def verify(root):
    rows = []
    for name in ("compact", "extended"):
        old, new = root/(name+"-base"), root/(name+"-revised")
        for voice in (0, 1):
            job, a, first = previous(old, voice)
            revised, b, second = previous(new, voice)
            for field in ("sourceSha256", "notes", "phonemes", "pitchCurves", "pcm"):
                assert job[field] == revised[field]
            assert "+nasal-core/2" in revised["capabilities"]["range"]["stateFormat"]
            assert [i for i, (p,q) in enumerate(zip(first, second, strict=True)) if p != q] == [23]
            assert second[23]["frame"] == 160200
            if voice:
                assert a == b
                continue
            n, u = revised["phonemes"][22:24]
            assert (n["symbol"], u["symbol"]) == ("n", "u")
            offset = u["startFrame"]-job["pcm"]["startFrame"]
            end = u["endFrame"]-job["pcm"]["startFrame"]
            x, y = samples(a), samples(b)
            assert x[:offset] == y[:offset] and x[end:] == y[end:]
            assert max(map(abs, y[offset:end])) < 32767

            def step(wave):
                levels = [db(wave[i:i+480]) for i in range(offset-480, offset+1440, 480)]
                return max(abs(p-q) for p,q in zip(levels, levels[1:]))

            assert step(y) < step(x)
            rows.append(dict(name=name, beforeDb=step(x), afterDb=step(y)))
            print(rows[-1], flush=True)
        cmd = command(name, True)
        whole, report = excerpt(new, 0, 141120, 177840, cmd)
        left, _ = excerpt(new, 0, 141120, 160200, cmd)
        middle, _ = excerpt(new, 0, 160200, 160680, cmd)
        right, _ = excerpt(new, 0, 160680, 177840, cmd)
        assert left+middle+right == whole
        save(root/(name+"-phrase"), whole, report)
    (root/"measurements.json").write_bytes(encode(rows))
    cases = [(name, part) for name in ("compact", "extended") for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render_pairs(root)
    verify(root)
