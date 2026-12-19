"""Measure marked pulses around a tempo change against a sustained lower voice."""
import base64
import json
import math
from pathlib import Path
import sys

from check_high_join import score
from check_join import rms
from check_mapping import COMPACT, EXTENDED
from check_palatal_flow import compare, samples
from check_short_hold import capabilities
from check_stop_ending import suffix
from check_vibrato_level import pitch_cents
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import _mix_pcm, _mix_plan, _prepare, _project_score

LENGTHS = (168, 120, 168, 120, 72, 96, 60, 108, 288)
BASE = ["--glottal", "--legato", "--nasal-m", "--phrase-dynamics", "--vowel-entry"]
MARKS = ["--short-hold-attack"] + ["--hold-attack=vowel."+str(i) for i in range(1, len(LENGTHS))]


def phrase(lengths_lead=LENGTHS):
    data = json.loads(score((67, 67, 67)))
    for v, lengths in enumerate((lengths_lead, (480, 720))):
        clip = data["tracks"][v]["clips"][0]
        perf = clip["vocalPerformances"][0]
        note = clip["notes"][0]
        phones = perf["phonemeEvents"]
        vowel = phones[-1]
        clip["notes"] = []
        clip["duration"] = sum(lengths)
        perf["phonemeEvents"] = [] if v else phones[:1]
        start = 0
        for i, length in enumerate(lengths):
            key = ("lower." if v else "lead.")+str(i)
            clip["notes"].append(dict(note, id=key, start=start, duration=length, pitch=60 if v else 67))
            event = ("lower.vowel." if v else "vowel.")+str(i)
            perf["phonemeEvents"].append(dict(vowel, id=event, noteId=key, start=start, duration=length))
            start += length
        ids = [n["id"] for n in clip["notes"]]
        perf["noteIds"] = ids
        data["lyrics"]["alignments"][v]["noteIds"] = ids
    return encode(data)


def take(request, command, profile, flags):
    caps = capabilities(command+BASE+flags)
    job = _prepare(request, caps)
    assert not job["unsupported"]
    response = render(job, caps, PROFILES[profile])
    audio = base64.b64decode(response["audio"])
    return job, response["checkpoints"], audio


def depths(plain, marked, splits):
    return [20*math.log10(rms(plain[i:i+192])/rms(marked[i:i+192])) for i in splits]


def mix(lead, lower):
    plan = _mix_plan([(None, lead[0]), (None, lower[0])])
    assert plan["pcm"]["startFrame"] == 21000 and plan["pcm"]["frameCount"] == 51480
    return samples(_mix_pcm(plan, [lead, lower]))


def measure(output, requests, lower, command, name):
    plain, marked, even = [take(requests[0], command, name, flags)
                           for flags in ([], MARKS, MARKS+["--even-hold-attack"])]
    job, states, raw = even
    assert len({r[0]["capabilities"]["engineId"] for r in (plain, marked, even)}) == 3
    assert job["pcm"] == lower[0]["pcm"] and job["pcm"]["frameCount"] == 51000
    assert [p["startFrame"] for p in job["phonemes"]] == [
        21000, 24000, 28200, 31200, 35400, 40800, 44400, 49200, 52200, 57600]
    assert [p["startFrame"] for p in lower[0]["phonemes"]] == [24000, 36000]
    assert [t["bpm"] for t in job["tempos"]] == [120, 60]
    splits = [p["startFrame"]-21000 for p in job["phonemes"][2:]]
    x, y, z = [samples(r[2]) for r in (plain, marked, even)]
    before, after = (depths(x, v, splits) for v in (y, z))
    print(name, before, after, flush=True)
    assert max(before)-min(before) > 4
    assert 2.2 < min(after) and max(after) < 2.6 and max(after)-min(after) < .16
    cursor = 0
    for i in splits:
        assert x[cursor:i-864] == y[cursor:i-864] == z[cursor:i-864]
        cursor = i+1344
    assert x[cursor:] == y[cursor:] == z[cursor:]
    # Include the nasal onset in the comparison, separate it from sustained G4.
    onset, body = [], []
    for center in (7200, 19000, 31000):
        a, b = (pitch_cents(v, center-620*48, 67) for v in (x, z))
        for k, (old, new) in enumerate(zip(a, b)):
            if center+(k-12)*480 < 4320:
                assert old == new
                onset.append(abs(new))
            else:
                body.append(abs(new))
    print(name, "onset/body cents", max(onset), max(body), flush=True)
    assert max(body) < 1
    assert len(states) == len(job["phonemes"]) == 10
    for index in range(2, len(states)):
        start = states[index]["frame"]
        assert start == job["phonemes"][index]["startFrame"]
        reply = render(suffix(job, states[index], index), job["capabilities"], PROFILES[name])
        assert base64.b64decode(reply["audio"]) == raw[2*(start-21000):]
        assert reply["checkpoints"] == states[index:]
    compare(output / (name+"-lead.wav"), [y, z])
    compare(output / (name+"-duet.wav"), [mix(marked, lower), mix(even, lower)])


def check_floor():
    # Keep the overall clip and the later tempo boundary fixed.
    levels = []
    for ticks in (96, 108, 120):
        lengths = (168, ticks, 288-ticks, *LENGTHS[3:])
        lead = _project_score(phrase(lengths), (), None, False)[0][0]
        x, y = [samples(take(lead, COMPACT, "compact", flags)[2])
                for flags in ([], MARKS+["--even-hold-attack"])]
        levels.append(depths(x, y, [7200])[0])
    print("floor", levels, flush=True)
    assert levels[0] == 0 and 0 < levels[1] < levels[2]


def verify(output):
    output.mkdir(parents=True, exist_ok=False)
    check_floor()
    source = phrase()
    (output / "even.ostf").write_bytes(source)
    requests, _ = _project_score(source, (), None, False)
    lower = take(requests[1], COMPACT, "compact", [])
    for command, name in ((COMPACT, "compact"), (EXTENDED, "extended")):
        measure(output, requests, lower, command, name)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
