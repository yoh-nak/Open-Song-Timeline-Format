"""Balance fresh tap entries at song start and after an internal rest."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import wave

from check_long_breath import db
from check_palatal_flow import compare, samples
from check_repeated_taps import TRIAL as BASE, encode, save, song
from check_stop_ending import suffix
from check_tap_release import opening
from continuous import PROFILES, render
from reuse import previous

TRIAL = BASE + ["--tap-entry"]


def score(last=62):
    data = json.loads(song())
    for track in data["tracks"]:
        clip = track["clips"][0]
        events = clip["vocalPerformances"][0]["phonemeEvents"]
        events[0].update(start=-168, duration=168)
        clip["notes"][0]["duration"] = events[1]["duration"] = 240
        events[2].update(start=312, duration=168)
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] = last
    return encode(data)


def prepare(root):
    (root / "entry.ostf").write_bytes(score())
    (root / "edit.ostf").write_bytes(score(65))
    for label, cmd, data, prior in (("base", BASE, score(), None),
                                     ("revised", TRIAL, score(), "base"),
                                     ("partial", TRIAL, score(65), "revised"),
                                     ("fresh", TRIAL, score(65), None)):
        reports = save(root, label, cmd, data, prior)
        print(label, [(r["mode"], r.get("resumedAt")) for r in reports], flush=True)


def probe(job, name):
    rows = []
    for ms in (12, 22, 26, 30, 40, 60, 90, 120, 135, 150):
        req = deepcopy(job)
        # Keep the entire following phrase. Move only the pre-note gate
        # and the PCM origin for this frame-domain renderer probe.
        width = ms*48
        start = 24000-width
        req["phonemes"][0]["startFrame"] = start
        req["pcm"].update(startFrame=start, frameCount=90000-start)
        pair = [render(req, dict(job["capabilities"], tapEntry=flag), PROFILES[name])
                for flag in (False, True)]
        assert pair[0]["checkpoints"] == pair[1]["checkpoints"]
        x, y = [samples(base64.b64decode(r["audio"])) for r in pair]
        assert x[width:12000+width-4200] == y[width:12000+width-4200]
        if ms <= 22 or ms >= 150:
            assert x[:width] == y[:width]
        a, b = [opening(z, width)["excess"] for z in (x, y)]
        assert b <= a+.001
        if a <= .55:
            assert x[width-288:width] == y[width-288:width]
        if ms >= 40:
            assert x[width-1056:width-480] == y[width-1056:width-480]
        rows.append(dict(ms=ms, before=a, after=b, changed=x[:width] != y[:width]))
    return rows


def guards(job, name):
    for case in ("pitch", "private", "gap"):
        req = deepcopy(job)
        tap, vowel = req["phonemes"][:2]
        if case == "pitch":
            req["pitchCurves"] = [dict(id="bend", targetNoteId=tap["resolvedNoteId"],
                                       interpolation="step", points=[dict(frame=24000, value=12)])]
        elif case == "private":
            vowel["namespace"] = "private"
        else:
            tap["endFrame"] -= 480
        a, b = [render(req, dict(job["capabilities"], tapEntry=flag), PROFILES[name])
                for flag in (False, True)]
        assert a["checkpoints"] == b["checkpoints"]
        assert base64.b64decode(a["audio"])[:8400] == base64.b64decode(b["audio"])[:8400]


def verify(root):
    results = {}
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, prior = previous(root / "base", i)
        job, pcm, states = previous(root / "revised", i)
        assert prior == states and old["pcm"] == job["pcm"]
        assert job["capabilities"]["timing"]["lookaheadFrames"] == old["capabilities"]["timing"]["lookaheadFrames"]+6720
        assert previous(root / "partial", i) == previous(root / "fresh", i)
        report = json.loads((root / f"partial/{i}.report.json").read_bytes())
        assert report["mode"] == ("reused" if i else "partial")
        x, y = samples(raw), samples(pcm)
        origin = job["pcm"]["startFrame"]
        assert origin == 19800 and len(y) == 70680
        assert x[4200:12000] == y[4200:12000] and x[16200:] == y[16200:]
        compare(root / f"{name}.wav", [x, y])
        rows = []
        for k, start in ((0, 0), (2, 12000)):
            edge = start+4200
            assert states[k]["frame"] == origin+start
            assert x[edge-1056:edge-480] == y[edge-1056:edge-480]
            levels = [db(z, start, 2856) for z in (x, y)]
            assert 3 < levels[0]-levels[1] < 9
            excess = [opening(z, edge)["excess"] for z in (x, y)]
            rows.append(dict(lead=levels, excess=excess))
            for index in (k, k+1):
                req = suffix(job, states[index], index)
                reply = render(req, job["capabilities"], PROFILES[name])
                assert base64.b64decode(reply["audio"]) == pcm[2*(states[index]["frame"]-origin):]
                assert reply["checkpoints"] == states[index:]
        print(name, rows, flush=True)
        guards(job, name)
        results[name] = dict(entries=rows, widths=probe(job, name))
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    pair = []
    for label in ("base", "revised"):
        with wave.open(str(root / label / "mix.wav"), "rb") as stream:
            pair.append(samples(stream.readframes(stream.getnframes())))
    compare(root / "duet.wav", pair)
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True, exist_ok=False)
    prepare(root)
    verify(root)
