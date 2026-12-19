"""Measure source pitch and 10 ms PCM levels through a bilingual /e/ to /o/."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_brief_nucleus import capabilities, connected_singer, encode, matched, resume, samples, take, unequal
from check_phrase_v7 import db
from check_stop_ending import suffix
from negotiate import _mix_pcm, _mix_plan, _prepare, _project_score

GATES = (60, 40, 65, 75, 90, 120, 150)


def probe(job, state, name, *, audio_only=False):
    part = suffix(job, state, 7)
    part["phonemes"] = part["phonemes"][:2]
    part["pcm"]["frameCount"] = part["phonemes"][-1]["endFrame"]-state["frame"]
    phases = []
    pulse = continuous.glottal_pulse

    def observe(t, *args):
        phases.append(t)
        return pulse(t, *args)

    with patch.object(continuous, "glottal_pulse", observe):
        result = continuous.render(part, job["capabilities"], continuous.PROFILES[name])
    if audio_only:
        return result["audio"]
    edge = part["phonemes"][1]["startFrame"]-state["frame"]
    pitch = [6900+1200*math.log2((phases[i]-phases[i-1])%1*48000/440)
             for i in range(edge//2, edge+1)]
    assert abs(pitch[0]-100*job["notes"][3]["midi"]) < .001
    assert abs(pitch[-1]-100*job["notes"][4]["midi"]) < .001
    direction = 1 if pitch[0] > pitch[-1] else -1
    steps = [(a-b)*direction for a, b in zip(pitch, pitch[1:])]
    assert min(steps) > -.001
    pcm = base64.b64decode(result["audio"])
    x = samples(pcm)
    levels = [db(x[i:i+480]) for i in range(edge-1920, edge+960, 480)]
    return pcm, max(steps), max(abs(a-b) for a, b in zip(levels, levels[1:])), phases


def controls(jobs, state, name):
    rising = deepcopy(jobs)
    for job in rising:
        job["notes"][3]["midi"] = job["notes"][4]["midi"]-7
    a, b = [probe(j, state, name)[1] for j in rising]
    assert b < a and b <= 1.5*700/960
    for index in (3, 4):
        curved = deepcopy(jobs)
        for j in curved:
            note = j["notes"][index]
            j["pitchCurves"].append(dict(id="guard", targetNoteId=note["id"], unit="cents",
                                         interpolation="linear", points=[
                                             dict(frame=note["startFrame"], value=15),
                                             dict(frame=note["endFrame"], value=0)]))
        x, y = [probe(j, state, name, audio_only=True) for j in curved]
        assert x == y


def check(args):
    root, name = args
    flags = connected_singer(name)+["--phrase-v7", "--brief-nucleus"]
    configs = [capabilities(flags+extra) for extra in ([], ["--vowel-portamento"])]
    rows, pairs = [], []
    for ms in GATES:
        source = (root/f"me-{ms}.ostf").read_bytes()
        assert source == unequal("m", 2*ms, 200)
        for v, req in enumerate(_project_score(source, (), None, False)[0]):
            jobs = [_prepare(req, c) for c in configs]
            assert jobs[0]["phonemes"] == jobs[1]["phonemes"]
            if ms == 60:
                pair = [take(req, c, name) for c in configs]
                pairs.append(pair)
                assert pair[0][1][:8] == pair[1][1][:8]
                for j, s, p in pair:
                    assert [t["bpm"] for t in j["tempos"]] == [120, 125]
                    assert [pt["frame"] for pt in s[7:10]] == [48000, 50880, 55680]
                    assert resume((j, p, s), name, 7)[2880:] == resume((j, p, s), name, 8)
            state = pairs[v][0][1][7]
            if ms == 60:
                controls(jobs, state, name)
            (x, a, u, old), (y, b, w, new) = [probe(j, state, name) for j in jobs]
            print(name, v, ms, *[round(t, 3) for t in (a, b, u, w)], flush=True)
            if ms <= 65:
                assert w < 2.1
                assert b < a and b <= 1.5*700/min(16*ms, 960)
                steady = 48*ms-min(16*ms, 960)
                assert old[:steady] == new[:steady]
                # The existing level correction reads the entire tract overlap.
                prefix = 2*(48*ms-configs[1]["vowelLookaheadFrames"])
                assert x[:prefix] == y[:prefix]
            else:
                assert x == y
            rows.append(dict(voice=v, ms=ms, peakCentsPerFrame=[a, b], peakLevelStepDb=[u, w]))
    (root/f"{name}.json").write_bytes(encode(rows))
    return pairs


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        root.mkdir(parents=True)
        for ms in GATES:
            (root/f"me-{ms}.ostf").write_bytes(unequal("m", 2*ms, 200))
    with ProcessPoolExecutor(max_workers=2) as pool:
        compact, extended = pool.map(check, [(root, name) for name in ("compact", "extended")])
    for tag, lead, lower in (("", compact, extended), ("-swap", extended, compact)):
        mixes = []
        for stems in zip(lead[0], lower[1], strict=True):
            plan = _mix_plan([(None, s[0]) for s in stems])
            mixes.append(samples(_mix_pcm(plan, stems)))
        matched(root/f"duet{tag}-ab.wav", mixes)
