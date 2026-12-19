"""Measure short vowels against longer same-note gates in まなびばで."""
import base64
import json
import math
from copy import deepcopy
from pathlib import Path
import sys

from check_long_breath import db
from check_waves import aligned_duet, mix
from check_palatal_flow import compare, samples
from check_nasal_support import source_phases
from check_short_tap import stream
from check_nasal_n import amplitude
from check_stop_ending import suffix
from check_tap_curve import BENT
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import run
from reuse import previous


def manabi(final=62):
    score = json.loads(stream("まなびばで", "マナビバデ", ("ma", "na", "bi", "ba", "de"),
                              (56, 48, 86, 90, 84, 0)))
    return aligned_duet(score, final)


BASE = BENT+["--nasal-curve", "--bilabial-b", "--alveolar-d", "--velar-g", "--b-opening"]


def save(root, label, flags=BASE, prior=None, final=62):
    low = ["compact-wide" if arg == "extended" else arg for arg in flags]
    reports = run(manabi(final), root / label, low, routes={"voice.lead": flags},
                  strict=True, mix=True, reuse=root / prior if prior else None)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    return modes


def spectrum(x, hz):
    harmonics = [amplitude(x, hz*k) for k in range(1, 1+min(18, int(3600/hz)))]
    length = math.hypot(*harmonics)
    return [v/length for v in harmonics]


def reference(job, states, name, index):
    # Delay only the next closure, keeping the vowel's attack, phase and F0.
    trial = deepcopy(suffix(job, states[index], index))
    vowel, consonant = trial["phonemes"][:2]
    vowel["endFrame"] += 1920
    consonant["startFrame"] += 1920
    assert consonant["startFrame"] < consonant["endFrame"]
    return samples(base64.b64decode(render(trial, job["capabilities"], PROFILES[name])["audio"]))


def distance(x, held, hz, width):
    return math.dist(spectrum(x[:width], hz), spectrum(held[:width], hz))


TRIAL = BASE+["--stop-vowel-core"]


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "manabi.ostf").write_bytes(manabi())
    (root / "edit.ostf").write_bytes(manabi(64))
    for label, flags, prior, final in (("base", BASE, None, 62),
                                       ("revised", TRIAL, "base", 62),
                                       ("edit", TRIAL, "revised", 64),
                                       ("fresh", TRIAL, None, 64)):
        modes = save(root, label, flags, prior, final)
        assert modes == (["partial", "reused"] if label == "edit" else ["full"]*2)


def guards(job, states, old_caps, name):
    # Compare the same checkpoint at the /i/ of bi, changing only the
    # conditions for the upcoming closure. Slice away later transitions.
    for case in ("b", "d", "ɡ", "outgoing", "incoming", "long", "gap", "bass"):
        trial = deepcopy(suffix(job, states[5], 5))
        trial["phonemes"] = trial["phonemes"][:2]
        vowel, stop = trial["phonemes"]
        trial["pcm"]["frameCount"] = stop["endFrame"]-vowel["startFrame"]
        if case in ("b", "d", "ɡ"):
            stop["symbol"] = case
        elif case in ("outgoing", "incoming"):
            owner = vowel if case == "outgoing" else stop
            trial["pitchCurves"] = [dict(id="fixed", targetNoteId=owner["resolvedNoteId"],
                                         interpolation="step", points=[dict(frame=owner["startFrame"], value=8)])]
        elif case == "gap":
            stop["startFrame"] += 48
        elif case == "bass":
            trial["notes"][2]["midi"] = 48
        else:
            vowel["endFrame"] = stop["startFrame"] = vowel["startFrame"]+2880
        a, b = [render(trial, caps, PROFILES[name])["audio"] for caps in (old_caps, job["capabilities"])]
        assert (a != b) == (case in ("b", "d", "ɡ")), case


def verify(root):
    results = {}
    assert (root / "manabi.ostf").read_bytes() == manabi()
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, prior = previous(root / "base", i)
        job, pcm, states = previous(root / "revised", i)
        assert previous(root / "edit", i) == previous(root / "fresh", i)
        for key in ("sourceSha256", "notes", "units", "phonemes", "pcm", "tempos", "pitchCurves"):
            assert old[key] == job[key]
        caps = job["capabilities"]
        for key in ("range", "timing"):
            assert caps[key] == old["capabilities"][key]
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        assert [s["frame"] for s in states] == [
            22600, 24000, 34800, 36000, 37700, 42000, 43500, 48000, 49800, 54000]
        x, y = samples(raw), samples(pcm)
        assert x[:13400] == y[:13400] and max(map(abs, y)) < 32767
        rows = []
        for k in (3, 5, 7):
            start = states[k]["frame"]
            offset = start-job["pcm"]["startFrame"]
            width = states[k+1]["frame"]-start
            hz = 440*2**((job["notes"][k//2]["midi"]-69)/12)
            errors = [distance(z[offset:], reference(req, saved, name, k), hz, width)
                      for z, req, saved in ((x, old, prior), (y, job, states))]
            delta = db(y, offset, width)-db(x, offset, width)
            assert errors[1] < errors[0] and abs(delta) < 1
            rows.append(dict(frame=start, width=width, distance=errors, levelChange=delta))
            part = suffix(job, states[k], k)
            reply = render(part, caps, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        print(name, rows, flush=True)
        results[name] = rows
        guards(job, states, old["capabilities"], name)
        compare(root / (name+".wav"), (x, y))
    assert mix(root / "edit") == mix(root / "fresh")
    compare(root / "duet.wav", [mix(root / label) for label in ("base", "revised")])
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prepare(root)
    verify(root)
