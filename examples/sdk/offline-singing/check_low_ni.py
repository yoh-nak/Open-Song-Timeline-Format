"""Compare low /n/ releases in full glottal cycles and in fixed 5 ms windows."""
import base64
import json
import math
from pathlib import Path
import sys
from unittest.mock import patch

import continuous
from check_join import rms
from check_linked_nasals import FLAGS, mix, song, steps
from check_mapping import COMPACT, EXTENDED
from check_mi_opening import take
from check_palatal_flow import compare, samples
from check_short_hold import capabilities
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import PROFILES, render
from negotiate import _project_score

BASE = FLAGS+["--mi-opening", "--ni-opening"]
EDGE = 67200-21600


def source(midi, bend=False, short=False):
    data = json.loads(song())
    clip = data["tracks"][1]["clips"][0]
    note = clip["notes"][-1]
    note["pitch"] = midi
    if short:
        previous, nasal = clip["vocalPerformances"][0]["phonemeEvents"][9:11]
        previous["duration"] += 28
        nasal["start"] += 28
        nasal["duration"] -= 28  # 42.5 ms, with only 26.5 ms available for opening.
    if bend:
        clip["vocalPerformances"][0]["pitchCurves"] = [
            dict(id="lower.bend", targetNoteId=note["id"], unit="cents", interpolation="linear",
                 points=[dict(at=1600, value=0), dict(at=1760, value=25), dict(at=1920, value=0)])]
    return encode(data)


def observe(request, cap, name):
    phases = []
    pulse = continuous.glottal_pulse

    def track(position, *args):
        phases.append(position)
        return pulse(position, *args)

    with patch.object(continuous, "glottal_pulse", track):
        result = take(request, cap, name)
    assert len(phases) == len(result[2])//2 == 55680
    return result, phases


def cycle_steps(pcm, phases, edge=EDGE):
    wave = samples(pcm)
    peaks = []
    for offset in (0, .25, .5, .75):
        edges = [i for i in range(edge-2600, edge+1200)
                 if (phases[i]-offset)%1 < (phases[i-1]-offset)%1]
        levels = [20*math.log10(rms(wave[a:b])) for a, b in zip(edges, edges[1:])]
        peaks.append(max(abs(a-b) for a, b in zip(levels, levels[1:])))
    return peaks


def measure(output, name, command):
    old, new = [capabilities(command+BASE+extra) for extra in ([], ["--low-ni-opening"])]
    assert old["engineId"] != new["engineId"]
    for midi in (48, 50, 52, 53, 55, 57, 60):
        lead, lower = _project_score(source(midi), (), None, False)[0]
        before, phases = observe(lower, old, name)
        after, changed = observe(lower, new, name)
        assert phases == changed
        job, states, raw = after
        assert job["pcm"] == before[0]["pcm"] and job["pcm"]["startFrame"] == 21600
        assert raw[:2*(EDGE-2112)] == before[2][:2*(EDGE-2112)]
        if midi in (48, 60):
            assert raw == before[2]
            continue
        a, b = (cycle_steps(result[2], phases) for result in (before, after))
        print(name, midi, [round(v, 3) for v in a], [round(v, 3) for v in b], flush=True)
        assert all(v < u for u, v in zip(a, b, strict=True))
        if midi == 52:
            print("5 ms", steps(before)[-1], steps(after)[-1], flush=True)
            assert states[11]["frame"] == 67200
            reply = render(suffix(job, states[11], 11), new, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == raw[2*EDGE:]
            assert reply["checkpoints"] == states[11:]
            top = take(lead, old, name)
            assert top[2] == take(lead, new, name)[2]
            compare(output / (name+"-lower.wav"), [samples(t[2]) for t in (before, after)])
            compare(output / (name+"-duet.wav"), [mix([top, t]) for t in (before, after)])
    for control in (source(52, bend=True), source(52, short=True)):
        request = _project_score(control, (), None, False)[0][1]
        assert take(request, old, name)[2] == take(request, new, name)[2]


def verify(output):
    output.mkdir(parents=True, exist_ok=False)
    (output / "low.ostf").write_bytes(source(52))
    for name, command in (("compact", COMPACT), ("extended", EXTENDED)):
        measure(output, name, command)


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
