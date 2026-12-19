"""Brief articulation gaps before Spanish m and s in a Japanese–Spanish duet."""
import base64
import json
import math
from pathlib import Path
import sys

from check_join import rms
from check_pulse_phase import pulse_positions
from check_mapping import COMPACT, EXTENDED
from check_mi_opening import take
from check_palatal_flow import compare, samples
from check_s_onset_level import FLAGS
from check_short_hold import capabilities
from check_stop_ending import suffix
from check_voice_choices import encode
from check_wave_release import song
from continuous import PROFILES, render
from negotiate import _mix_pcm, _mix_plan, _project_score

BASE = FLAGS+["--s-onset-level", "--friction-clock", "--s-flow", "--short-rest",
              "--rest-entry", "--rest-dynamics", "--soft-ending", "--breath-release",
              "--gradual-release", "--nasal-reentry"]


def score(ticks):
    data = json.loads(song())
    for track in data["tracks"]:
        clip = track["clips"][0]
        for index in (3, 5):
            phone = clip["vocalPerformances"][0]["phonemeEvents"][2*index+1]
            phone["duration"] -= ticks
            clip["notes"][index]["duration"] = phone["duration"]
    return encode(data)


def db(x):
    return 20*math.log10(max(1, rms(x))/32768)



def pair(request, caps, name):
    return [take(request, cap, name) for cap in caps]


def check_voice(request, caps, name, ticks):
    old, new = pair(request, caps, name)
    job, states, pcm = new
    assert old[1] == states and old[0]["pcm"] == job["pcm"]
    assert job["pcm"]["startFrame"] == 21600 and job["pcm"]["frameCount"] == 64800
    assert [t["bpm"] for t in job["tempos"]] == [120, 100]
    assert [u["phonetics"][0]["language"] for u in job["units"]] == ["ja"]*4+["es"]*3
    x, y = samples(old[2]), samples(pcm)
    assert len(x) == len(y) == 65280
    if ticks in (0, 64, 128):
        assert x == y
        return old, new
    cursor = 0
    gains = []
    for index, onset, symbol in ((7, 54720, "m"), (11, 73920, "s")):
        left, right = job["phonemes"][index:index+2]
        assert right["symbol"] == symbol and right["startFrame"] == onset
        stop = left["endFrame"]-21600
        assert onset-left["endFrame"] == 30*ticks
        assert x[cursor:stop-864] == y[cursor:stop-864]
        assert not any(y[stop-1:onset-21600])
        gain = db(y[stop-480:stop])-db(x[stop-480:stop])
        assert 1 < gain < 7
        gains.append(round(gain, 2))
        cursor = stop
    assert x[cursor:] == y[cursor:] and max(map(abs, y)) < 32767
    print(name, job["voice"]["id"], ticks, gains, flush=True)
    if ticks == 16:
        assert pulse_positions(old[0], old[2], name) == pulse_positions(job, pcm, name)
        for index in (7, 8, 11, 12):
            point = states[index]
            part = suffix(job, point, index)
            result = render(part, caps[1], PROFILES[name])
            assert base64.b64decode(result["audio"]) == pcm[2*(point["frame"]-21600):]
            assert result["checkpoints"] == states[index:]
    return old, new


def controls(caps):
    data = json.loads(score(0))
    clip = data["tracks"][0]["clips"][0]
    perf = clip["vocalPerformances"][0]
    left = perf["phonemeEvents"][3]
    left["duration"] -= 20
    clip["notes"][1]["duration"] = left["duration"]
    request = _project_score(encode(data), (), None, False)[0][0]
    a, b = pair(request, caps, "compact")
    assert a[0]["phonemes"][4]["symbol"] == "n" and a[2] != b[2]
    perf["pitchCurves"] = [dict(id="lead.bend", targetNoteId=left["noteId"], unit="cents",
                                interpolation="linear", points=[dict(at=320, value=0),
                                                                dict(at=480, value=25)])]
    request = _project_score(encode(data), (), None, False)[0][0]
    a, b = pair(request, caps, "compact")
    assert a[2] == b[2]

    # A separately authored phrase is allowed its own breath even at the same gap.
    del perf["pitchCurves"]
    lyrics = data["lyrics"]
    lyrics["phrases"][0]["text"] = "なみ"
    lyrics["phrases"].append(dict(lyrics["phrases"][0], id="phrase.second", text="のね、me mece"))
    for unit in lyrics["units"][2:]:
        unit["phraseId"] = "phrase.second"
    request = _project_score(encode(data), (), None, False)[0][0]
    a, b = pair(request, caps, "compact")
    assert a[2] == b[2]


def verify(root):
    root.mkdir(parents=True, exist_ok=False)
    (root / "gaps.ostf").write_bytes(score(16))
    for command, name in ((COMPACT, "compact"), (EXTENDED, "extended")):
        caps = [capabilities(command+BASE+flags) for flags in ([], ["--brief-gap-release"])]
        assert caps[0]["engineId"] != caps[1]["engineId"]
        assert caps[0]["timing"] == caps[1]["timing"]
        if name == "compact":
            controls(caps)
        for ticks in (0, 4, 16, 32, 64, 128):
            requests, _ = _project_score(score(ticks), (), None, False)
            voices = [check_voice(r, caps, name, ticks) for r in requests]
            if ticks == 16:
                mixes = []
                for stems in zip(*voices, strict=True):
                    plan = _mix_plan([(None, result[0]) for result in stems])
                    mixes.append(samples(_mix_pcm(plan, stems)))
                compare(root / (name+"-duet.wav"), mixes)
                compare(root / (name+"-lead.wav"), [samples(r[2]) for r in voices[0]])


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
