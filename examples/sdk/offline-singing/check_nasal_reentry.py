"""Compare the voiced /o/ to /m/ handoff across a 62.5 ms rest."""
import base64
from pathlib import Path
import sys

from check_long_breath import db
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_tide import choices, encode, mix, save, tide
from continuous import PROFILES, render
from reuse import previous

BASE = ["--tap-ending", "--short-rest", "--vowel-entry", "--rest-entry"]
TRIAL = BASE+["--nasal-reentry"]


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "rest.ostf").write_bytes(tide(gap_ticks=60))
    (root / "lead.json").write_bytes(choices())
    for label, flags, prior, gap in (("before", BASE, None, 60),
                                     ("after", TRIAL, "before", 60),
                                     ("shorter", TRIAL, "after", 36),
                                     ("edit", TRIAL, "after", 60),
                                     ("fresh", TRIAL, None, 60)):
        final = 65 if label in ("edit", "fresh") else 64
        modes = save(root, label, flags, prior, final, gap)
        assert modes == (["partial", "reused"] if label == "edit" else ["full"]*2)


def probes(job, old, profile):
    # Renderer-only probes: leave enough of /o/ to establish a phrase.
    left, right = job["phonemes"][-4:-2]
    at = right["startFrame"]
    pcm = dict(job["pcm"], startFrame=at-9600, frameCount=14400)
    for gap in (0, 960, 1800, 3000, 4800, 6000):
        for symbol in ("m", "n"):
            phones = [dict(left, startFrame=at-9600, endFrame=at-gap), dict(right, symbol=symbol)]
            trial = dict(job, pcm=pcm, phonemes=phones)
            a, b = [base64.b64decode(render(trial, cap, profile)["audio"])
                    for cap in (old, job["capabilities"])]
            assert (a != b) == (960 < gap < 4800)
            assert a[:19200] == b[:19200] and a[2*(9600+2160):] == b[2*(9600+2160):]
            if gap == 3000:
                curve = dict(id="fixed", targetNoteId=right["resolvedNoteId"],
                             interpolation="step", points=[dict(frame=at, value=8)])
                guarded = dict(trial, pitchCurves=[curve])
                assert render(guarded, old, profile)["audio"] == render(
                    guarded, job["capabilities"], profile)["audio"]


def verify(root):
    rows = []
    for i, name in enumerate(("compact", "compact-wide")):
        old, raw, points = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        assert old["phonemes"] == job["phonemes"] and points == states
        assert job["pcm"]["startFrame"] == 19800 and job["pcm"]["frameCount"] == 226200
        assert job["capabilities"]["timing"] == old["capabilities"]["timing"]
        assert previous(root / "edit", i) == previous(root / "fresh", i)
        edge = 169200-19800
        assert states[-3]["frame"] == 169200
        x, y = samples(raw), samples(pcm)
        assert x[:edge+144] == y[:edge+144] and x[edge+2160:] == y[edge+2160:]
        assert not any(y[edge-3000:edge]) and any(y[edge-3960:edge-3000])
        levels = [[db(z, edge+offset, 480) for offset in (0, 480, 960)] for z in (x, y)]
        rises = [b-a for a, b, _ in levels]
        assert 1.5 < rises[0]-rises[1] < 2.5 and 0 < rises[1] < 4.5
        for label, gap in (("after", 3000), ("shorter", 1800)):
            req, data, saved = previous(root / label, i)
            assert req["phonemes"][-4]["endFrame"] == 169200-gap
            assert not any(data[2*(edge-gap):2*edge])
            part = suffix(req, saved[-3], len(saved)-3)
            reply = render(part, req["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == data[2*edge:]
            assert reply["checkpoints"] == saved[-3:]
        probes(job, old["capabilities"], PROFILES[name])
        rows.append(dict(profile=name, levels=levels, rises=rises))
        print(rows[-1], flush=True)
    assert mix(root / "fresh") == mix(root / "edit")
    pair = [mix(root / label) for label in ("before", "after")]
    compare(root / "rest.wav", pair)
    compare(root / "detail.wav", [z[edge-19200:edge+28800] for z in pair])
    (root / "results.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prepare(root)
    verify(root)
