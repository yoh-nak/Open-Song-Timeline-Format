"""Contiguous nasal attacks in 波の間に across two registers."""
import base64
import json
from copy import deepcopy
from pathlib import Path
import sys
import wave

from check_long_breath import db
from check_palatal_flow import compare, samples
from check_nasal_support import source_phases
from check_short_tap import contour, stream
from check_stop_ending import suffix
from check_tap_curve import BENT
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def waves(final=62):
    score = json.loads(stream("なみのまに", "ナミノマニ", ("na", "mi", "no", "ma", "ni"),
                              (56, 48, 42, 54, 48, 0)))
    return aligned_duet(score, final)


def aligned_duet(score, final):
    """Give both tracks the same two IPA gates per note, retaining voice-local IDs."""
    lead, lower = [t["clips"][0] for t in score["tracks"]]
    lead["notes"][-1]["pitch"] = final
    phones = lower["vocalPerformances"][0]["phonemeEvents"]
    aligned = []
    for idx, vowel in enumerate(phones):
        for event in lead["vocalPerformances"][0]["phonemeEvents"][2*idx:2*idx+2]:
            aligned.append(dict(vowel, id="low."+event["id"], symbol=event["symbol"],
                                start=event["start"], duration=event["duration"]))
    phones[:] = aligned
    return encode(score)


BASE = BENT+["--nasal-curve", "--nasal-support", "--nasal-n-support"]


def save(root, label, flags=BASE, prior=None, final=62):
    low = ["compact-wide" if arg == "extended" else arg for arg in flags]
    reports = run(waves(final), root / label, low, routes={"voice.lead": flags},
                  strict=True, mix=True, reuse=root / prior if prior else None)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    return modes


TRIAL = BASE+["--nasal-register"]


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "waves.ostf").write_bytes(waves())
    (root / "edit.ostf").write_bytes(waves(64))
    for label, flags, prior, final in (("before", BASE, None, 62),
                                       ("after", TRIAL, "before", 62),
                                       ("edit", TRIAL, "after", 64),
                                       ("fresh", TRIAL, None, 64)):
        modes = save(root, label, flags, prior, final)
        assert modes == (["partial", "reused"] if label == "edit" else ["full"]*2)


def mix(folder):
    with wave.open(str(folder / "mix.wav"), "rb") as stream:
        assert stream.getparams()[:4] == (1, 2, 48000, 67880)
        return samples(stream.readframes(67880))


def levels(x):
    return [db(x, 22700+48*k, 960) for k in (-35, 0, 20, 60)]


def sweep(job, old, name):
    rows = {}
    for midi in (64, 67, 69, 71, 74):
        # Same pitch throughout the line, isolating the register from slides.
        probe = deepcopy(job)
        for note in probe["notes"]:
            note["midi"] = midi
        pair = [samples(base64.b64decode(render(probe, cap, PROFILES[name])["audio"]))
                for cap in (old, job["capabilities"])]
        a, b = map(levels, pair)
        if midi in (64, 74):
            assert pair[0] == pair[1]
        else:
            assert a[1] < b[1] < b[0] and a[2] < b[2]
        rows[midi] = [a, b]
        print(name, midi, round(b[1]-a[1], 2), flush=True)
    return rows


def verify(root):
    results = {}
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, _ = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        assert previous(root / "edit", i) == previous(root / "fresh", i)
        for key in ("pcm", "notes", "phonemes", "units", "tempos", "pitchCurves", "sourceSha256"):
            assert job[key] == old[key]
        assert [p["frame"] for p in states] == [
            22600, 24000, 34800, 36000, 39900, 42000, 45300, 48000, 51600, 54000]
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        x, y = samples(raw), samples(pcm)
        assert max(map(abs, y)) < 32767
        if i:
            assert raw == pcm
        else:
            a, b = levels(x), levels(y)
            assert 2 < b[1]-a[1] < 3 and b[2] > a[2]
            trajectory = contour(y, 22700, 25400)
            assert abs(trajectory[0]-69) < .2 and abs(trajectory[-1]-64) < .2
            assert all(p > q for p, q in zip(trajectory, trajectory[1:]))
            results["lead"] = dict(before=a, after=b, midi=trajectory)
            compare(root / "lead.wav", (x, y))
        for k in (5, 6, 7):
            part = suffix(job, states[k], k)
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*(states[k]["frame"]-22600):]
            assert reply["checkpoints"] == states[k:]
        results[name] = sweep(job, old["capabilities"], name)
    assert mix(root / "edit") == mix(root / "fresh")
    compare(root / "waves.wav", [mix(root / folder) for folder in ("before", "after")])
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prepare(root)
    verify(root)
