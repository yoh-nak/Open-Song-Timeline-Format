"""Follow the three quick /i/ vowels of ひびき聴く in two registers."""
import base64
from copy import deepcopy
import json
import math
import random
import struct
from pathlib import Path
import sys

from check_long_breath import db
from check_manabi import distance
from check_nasal_support import source_phases
from check_palatal_flow import compare, samples
from check_periodic_i import BASE as VOICED
from check_stop_ending import suffix
from check_vida import save, vida
from check_waves import mix
from continuous import PROFILES, _trim_air_i, render
from reuse import previous
from wind_song import encode, lead_choices


def echo(pitches=(67, 69, 72, 69, 67)):
    data = json.loads(vida())
    lyrics = data["lyrics"]
    data["song"]["title"] = lyrics["phrases"][0]["text"] = "ひびき聴く"
    for i, ipa in enumerate(("çi", "bi", "ki", "ki", "kɯ")):
        variants = [ipa, "ku"] if i == 4 else [ipa]
        lyrics["units"][i].update(text="ひびき聴く"[i], pronunciation="ヒビキキク"[i],
                                  phonetics=[dict(language="ja", alphabet="ipa", symbols=list(v))
                                             for v in variants])
        for j, track in enumerate(data["tracks"]):
            clip = track["clips"][0]
            clip["notes"][i]["pitch"] = pitches[i]-12*j
            events = clip["vocalPerformances"][0]["phonemeEvents"]
            for k, symbol in enumerate(ipa):
                events[2*i+k]["symbol"] = symbol
    return encode(data)


BASE = VOICED+["--quick-voicing", "--air-level"]
TRIAL = BASE+["--periodic-i"]


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    data = echo()
    edit = echo((67, 69, 72, 69, 65))
    (root / "hibiki.ostf").write_bytes(data)
    (root / "edit.ostf").write_bytes(edit)
    (root / "lead.json").write_bytes(lead_choices(data))
    for label, flags in (("base", BASE), ("trial", TRIAL)):
        for name in ("extended", "compact"):
            prior = label+"-extended" if name == "compact" else None
            modes = save(root, label+"-"+name, name, flags, prior, data)
            assert modes == ["full", "reused" if prior else "full"]
    for label, prior in (("edit", "trial-compact"), ("fresh", None)):
        modes = save(root, label, "compact", TRIAL, prior, edit)
        assert modes == (["partial"]*2 if prior else ["full"]*2)


def controls():
    rng = random.Random(42)
    for kind in ("tone", "quiet", "noise", "short", "long", "dc", "high"):
        hz = 440 if kind == "high" else 260
        n = {"short": 960, "long": 3360}.get(kind, 1700)
        size = 1500 if kind == "quiet" else 18000
        x = [round(size*math.sin(math.tau*k*hz/48000)) for k in range(n)]
        if kind == "dc":
            x = [12000]*n
        if kind == "noise":
            x = [rng.randint(-25000, 25000) for _ in x]
        raw = struct.pack(f"<{n}h", *x)
        audio = bytearray(raw)
        _trim_air_i(audio, 0, n, 1., hz)
        assert (audio != raw) == (kind == "tone")
        assert audio[:2] == raw[:2] and audio[-2:] == raw[-2:]


def sweep(job, points, name):
    # Use the same saved /k/ attack for every note in the pitch sweep.
    part = deepcopy(suffix(job, points[4], 4))
    part["phonemes"] = part["phonemes"][:3]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-points[4]["frame"]
    caps = job["capabilities"]
    rows = {}
    for midi in (55, 57, 60, 62, 64, 65, 67, 68, 69, 72, 74, 76, None):
        part["notes"][2]["midi"] = midi or 60
        if midi is None:
            part["pitchCurves"] = [dict(id="bend", targetNoteId=part["notes"][2]["id"],
                                         interpolation="linear", points=[dict(frame=42000, value=0),
                                                                         dict(frame=43400, value=70)])]
        a, b = [samples(base64.b64decode(render(part, cfg, PROFILES[name])["audio"]))
                for cfg in (dict(caps, airIBalance=False), caps)]
        assert a[:4301] == b[:4301] and a[5799:] == b[5799:]
        if midi is None or midi >= 69:
            assert a == b
        if midi is not None:
            levels = [db(z, 4300, 1500) for z in (a, b)]
            assert 0 <= levels[0]-levels[1] < 3.01
            if 57 <= midi <= 64:
                assert levels[0]-levels[1] > 1
            rows[midi] = levels
    return rows


def verify(root):
    controls()
    assert (root / "hibiki.ostf").read_bytes() == echo()
    for i in (0, 1):
        assert previous(root / "edit", i) == previous(root / "fresh", i)
    assert mix(root / "edit") == mix(root / "fresh")
    results = {}
    for name, i in (("extended", 0), ("compact", 0), ("compact-wide", 1)):
        singer = "extended" if i else name
        old, raw, prior = previous(root / ("base-"+singer), i)
        job, pcm, states = previous(root / ("trial-"+singer), i)
        assert prior == states and job["capabilities"]["airIBalance"]
        for key in ("pcm", "phonemes", "tempos", "pitchCurves", "notes", "units", "sourceSha256"):
            assert old[key] == job[key]
        assert old["capabilities"]["timing"] == job["capabilities"]["timing"]
        assert source_phases(old, name, raw) == source_phases(job, name, pcm)
        assert [s["frame"] for s in states] == [
            22600, 24000, 34800, 36000, 37700, 42000, 43500, 48000, 49800, 54000]
        x, y = samples(raw), samples(pcm)
        assert x[:19400] == y[:19400] and x[20900:25400] == y[20900:25400] and x[27200:] == y[27200:]
        levels = [[], []]
        errors = []
        for k in (3, 5, 7):
            offset = states[k]["frame"]-22600
            width = states[k+1]["frame"]-states[k]["frame"]
            hz = 440*2**((job["notes"][k//2]["midi"]-69)/12)
            for row, z in zip(levels, (x, y)):
                row.append(db(z, offset, width))
            errors.append(distance(x[offset:], y[offset:], hz, width))
            part = suffix(job, states[k], k)
            reply = render(part, job["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        spans = [max(row)-min(row) for row in levels]
        assert max(errors) < .001 and spans[1] < min(1.5, spans[0])
        print(name, spans, flush=True)
        results[name] = dict(levels=levels, spans=spans, distances=errors,
                             sweep=sweep(job, states, name))
        compare(root / (name+".wav"), (x, y))
    for name in ("extended", "compact"):
        compare(root / (name+"-duet.wav"), [mix(root / (m+"-"+name)) for m in ("base", "trial")])
    (root / "results.json").write_bytes(encode(results))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    prepare(root)
    verify(root)
