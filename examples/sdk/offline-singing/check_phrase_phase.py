"""Compare a voice-wide choice with offsets pinned to individual lyric phrases."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
from statistics import correlation, mean, pstdev
import subprocess
import sys

from check_phrase_v7 import capabilities
from check_staggered_vibrato import staggered
from check_z_opening import resume
from duet_vibrato import (choose, choose_phrases, connected_singer, edited, encode, matched, measure,
                          previous, read_stem, run, take, voice_choices)


def flags(choices):
    return [arg for key, choice in choices.items()
            for arg in ("--phrase-vibrato-phase", key, str(choice["degrees"]))]


def arrange(args):
    root, compact = args
    tag = "-swap" if compact else ""
    names = ["compact" if v == compact else "extended" for v in (0, 1)]
    take((root, "new", compact))
    baseline = root/("new"+tag)
    jobs = [previous(baseline, v)[0] for v in (0, 1)]
    uniform = choose(jobs, names)
    choices = choose_phrases(jobs, names)
    (root/f"phases{tag}.json").write_bytes(encode(choices))
    commands = [connected_singer(n)+["--phrase-v8"] for n in names]
    key = ("voice.lead", "voice.lower")[compact]
    for label, prior in (("uniform", baseline), ("phrases", baseline),
                         ("partial", root/("phrases"+tag)), ("fresh", None)):
        source = (root/("edit.ostf" if label in ("partial", "fresh") else "wind.ostf")).read_bytes()
        extra = ["--vibrato-phase", str(uniform["degrees"])] if label == "uniform" else flags(choices)
        reports = run(source, root/(label+tag), commands[1]+extra, routes={"voice.lead": commands[0]},
                      voice_choices={key: voice_choices(source, compact)}, strict=True, mix=True, reuse=prior)
        modes = [r["mode"] for r in reports]
        print(label+tag, modes, flush=True)
        assert modes == (["full", "full"] if not prior else
                         ["reused", "partial" if label == "partial" else "full"])


def generate(root):
    root.mkdir(parents=True)
    source = staggered()
    (root/"wind.ostf").write_bytes(source)
    (root/"edit.ostf").write_bytes(edited(source))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(arrange, [(root, v) for v in (0, 1)]))


def guards(choices):
    cmd = connected_singer("compact")+["--phrase-v8"]
    original = capabilities(cmd+flags(choices))
    assert original == capabilities(cmd+flags(dict(reversed(list(choices.items())))))
    assert original["engineId"] != capabilities(cmd+flags(choices)[:3])["engineId"]
    for tail in (["--vibrato-phase", "0"], ["--phrase-vibrato-phase", "repeat", "1"],
                 ["--phrase-vibrato-phase", "other", "nan"], ["--phrase-vibrato-phase", "other", "181"]):
        result = subprocess.run(cmd+flags(choices)+tail, input=b"", capture_output=True)
        assert result.returncode == 2 and b"error:" in result.stderr


def verify(root):
    assert (root/"wind.ostf").read_bytes() == staggered()
    assert (root/"edit.ostf").read_bytes() == edited(staggered())
    rows = []
    for compact, tag in enumerate(("", "-swap")):
        names = ["compact" if v == compact else "extended" for v in (0, 1)]
        base, uniform, phrases, partial, fresh = [root/(k+tag) for k in
                                                 ("new", "uniform", "phrases", "partial", "fresh")]
        lead = previous(base, 0)
        jobs = [lead[0], previous(base, 1)[0]]
        choices = choose_phrases(jobs, names)
        assert set(choices) == {"lite.lyric.phrase", "repeat"}
        assert (root/f"phases{tag}.json").read_bytes() == encode(choices)
        if not compact:
            guards(choices)
        a, b, c = [previous(d, 1) for d in (uniform, phrases, partial)]
        assert lead == previous(uniform, 0) == previous(phrases, 0)
        assert a[0]["capabilities"]["vibratoPhaseDegrees"] == choose(jobs, names)["degrees"]
        assert not choose_phrases([lead[0], b[0]], names)
        settings = {k: choice["degrees"] for k, choice in choices.items()}
        assert b[0]["capabilities"]["phraseVibratoDegrees"] == settings
        assert c[0]["capabilities"] == b[0]["capabilities"]
        assert [s["frame"] for s in a[2]] == [s["frame"] for s in b[2]]
        assert a[0]["phonemes"] == b[0]["phonemes"]
        assert b[1][:2*(254400-21600)] == c[1][:2*(254400-21600)] and b[1] != c[1]
        for v in (0, 1):
            assert previous(partial, v) == previous(fresh, v)
            report = json.loads((partial/f"{v}.report.json").read_bytes())
            assert report["mode"] == ("partial" if v else "reused")
        assert (partial/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
        resume(b, names[1], 60)
        mixes = [read_stem(d/"mix.wav") for d in (uniform, phrases)]
        matched(root/f"duet{tag}-ab.wav", mixes)
        matched(root/f"ending{tag}-ab.wav", [list(m[386400-21600:]) for m in mixes])
        for phrase, choice in choices.items():
            for start, stop in choice["windows"]:
                melody, _ = measure(lead, start, stop)
                (x, u), (y, w) = [measure(entry, start, stop) for entry in (a, b)]
                corr = [correlation(melody, t) for t in (x, y)]
                row = dict(lower=names[1], phrase=phrase, degrees=choice["degrees"], correlation=corr,
                           meanCents=mean(y), pitchSdDelta=pstdev(y)-pstdev(x), levelDeltaDb=mean(w)-mean(u))
                print(row, flush=True)
                assert abs(corr[1]) < abs(corr[0]) and abs(mean(y)) < 2
                assert abs(row["pitchSdDelta"]) < 1 and abs(row["levelDeltaDb"]) < .2
                rows.append(row)
    (root/"measurements.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
