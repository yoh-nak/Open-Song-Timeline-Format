"""A returning pitch curve, an exhaled ending and the next Japanese phrase."""
import base64
from copy import deepcopy
import json
import math
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from blue_sky import engine
from check_bent_sustain import ending, guards
from check_palatal_flow import compare, samples
from check_pasito import BASE
from check_pulse_phase import pulse_positions
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_lines import excess
from continuous import PROFILES, _sustain_curve_weight, render
from duet_preview import read_stem
from negotiate import run
from reuse import previous


def reprise(edit=False):
    data = json.loads(ending())
    lyrics = data["lyrics"]
    data["song"]["title"] += "、きみと"
    lyrics["phrases"].append(dict(lyrics["phrases"][0], id="reprise", text="きみと"))
    for u in lyrics["units"][:3]:
        lyrics["units"].append(dict(u, id=u["id"]+".again", phraseId="reprise"))
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        curve = perf["pitchCurves"][-1]
        peak = -30 if v else (42 if edit else 30)
        curve["points"] = [dict(at=3480+dt, value=value)
                           for dt, value in ((0, 0), (224, peak), (448, 0), (840, 0))]
        clip["duration"] = 6016
        for n in clip["notes"][:3]:
            key = n["id"]+".again"
            clip["notes"].append(dict(n, id=key, start=n["start"]+4816))
            link = next(a for a in lyrics["alignments"] if a["noteIds"] == [n["id"]])
            lyrics["alignments"].append(dict(link, id=link["id"]+".again", noteIds=[key],
                                              unitIds=[link["unitIds"][0]+".again"]))
        for p in perf["phonemeEvents"][:6]:
            perf["phonemeEvents"].append(dict(p, id=p["id"]+".again", start=p["start"]+4816,
                                               unitId=p["unitId"]+".again", noteId=p["noteId"]+".again"))
    return encode(data)


def boundary(part, name):
    # One tick is 30 frames at 100 BPM. Keep the two slopes identical.
    levels = []
    for tick in (255, 256, 257):
        job = deepcopy(part)
        curve = job["pitchCurves"][-1]
        for p, delta, value in zip(curve["points"], (0, tick, 2*tick, 840),
                                   (0, tick/8, 0, 0), strict=True):
            p.update(at=3480+delta, frame=120600+30*delta, value=value)
        weight = _sustain_curve_weight(curve, 120600)
        assert .999 < weight <= 1
        pair = []
        for enabled in (False, True):
            caps = dict(job["capabilities"], bentSustain=enabled)
            result = render(job, caps, PROFILES[name])
            pair.append(excess(samples(base64.b64decode(result["audio"])), 0))
        levels.append(pair[0]-pair[1])
    print(name, "correction dB", [round(d, 4) for d in levels], flush=True)
    assert min(levels) > .4 and max(levels)-min(levels) < .01


def verify(folder, v, name):
    old, before, prior = previous(folder/"off", v)
    job, after, states = previous(folder/"on", v)
    assert job["pcm"] == old["pcm"] and len(after) == 175560*2
    assert prior == states and job["pitchCurves"] == old["pitchCurves"]
    assert [s["frame"] for s in states[16:19]] == [120600, 157800, 160680]
    languages = {u["id"]: u["phonetics"][0]["language"] for u in job["units"]}
    assert [languages[p["unit_id"]] for p in job["phonemes"]] == ["ja"]*6+["es"]*11+["ja"]*6
    x, y = samples(before), samples(after)
    assert x[:99480] == y[:99480] and x[102840:] == y[102840:]
    assert not any(y[124200:136200]) and any(y[136200:139080])
    a, b = excess(x, 99000), excess(y, 99000)
    print(name, round(a, 3), round(b, 3), flush=True)
    assert .8 < b < 1 and b < a-.5
    phases = pulse_positions(job, after, name)
    target = 440*2**((job["notes"][8]["midi"]-69)/12)
    for i in range(25200):
        k = 95400+i
        cents = 1200*math.log2((phases[k]-phases[k-1])%1*48000/target)
        expected = (-30 if v else 30)*max(0., 1-abs(i-6720)/6720)
        assert abs(cents-expected) < .001
    for index in (16, 17):
        part = suffix(job, states[index], index)
        start = states[index]["frame"]-21600
        result = render(part, job["capabilities"], PROFILES[name])
        assert base64.b64decode(result["audio"]) == after[2*start:]
        assert result["checkpoints"] == states[index:]
        if index == 16:
            dry = render(part, dict(job["capabilities"], breathRelease=False), PROFILES[name])
            z = samples(base64.b64decode(dry["audio"]))
            assert z[:22320] == y[start:start+22320] and z[25200:] == y[start+25200:]
            assert z[22320:25200] != y[start+22320:start+25200]
            boundary(part, name)
    assert previous(folder/"edit", v) == previous(folder/"fresh", v)


def check(output):
    guards()
    output.mkdir(parents=True, exist_ok=False)
    (output/"reprise.ostf").write_bytes(reprise())
    with TemporaryDirectory() as temp:
        folder = Path(temp)
        for label in ("off", "on", "edit", "fresh"):
            flags = BASE+["--bent-air-level"]+([] if label == "off" else ["--bent-sustain"])
            reports = run(reprise(label in ("edit", "fresh")), folder/label, engine("compact")+flags,
                          routes={"voice.lower": engine("extended")+flags}, strict=True, mix=True,
                          reuse=folder/"on" if label == "edit" else None)
            modes = [r["mode"] for r in reports]
            print(label, modes, flush=True)
            assert modes == (["partial", "reused"] if label == "edit" else ["full", "full"])
        for v, name in enumerate(("compact", "extended")):
            verify(folder, v, name)
        assert (folder/"edit/mix.wav").read_bytes() == (folder/"fresh/mix.wav").read_bytes()
        assert (folder/"edit/mix.wav").read_bytes() != (folder/"on/mix.wav").read_bytes()
        for label, filename in (("lead", "0.wav"), ("duet", "mix.wav")):
            compare(output/(label+".wav"), [read_stem(folder/k/filename) for k in ("off", "on")])


if __name__ == "__main__":
    check(Path(sys.argv[1]))
