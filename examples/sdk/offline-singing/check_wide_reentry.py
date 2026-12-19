"""Measure mapped slides in memory without caching whole vocal stems."""
import base64
import json
from pathlib import Path
import sys

from check_high_join import level
from check_palatal_flow import compare, samples
from check_plain_vowel import phrase
from check_reattack_support import FLAGS
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import COMPACT, render
from mixed_entries import SMALL, mapping
from negotiate import _plan_voice, _project_score, _read_map

COMMAND = SMALL+FLAGS+["--reattack=a.lead.3", "--reentry-slide", "--reattack-support"]
EDGE = 156000-21000


def source(step):
    song = json.loads(phrase(step))
    for note in song["tracks"][0]["clips"][0]["notes"][2:4]:
        note["pitch"] -= 4
    return encode(song)


def peaks(x, step):
    # Search the corresponding half of the interval plus 120 cents.
    # This avoids tracking the second harmonic on a descending octave.
    result = []
    mid = 7500+step*50
    for ms in (-60, -36, -12, 0, 12, 36, 60):
        other = 7500 if ms < 0 else 7500+step*100 if ms > 0 else mid
        low, high = sorted((mid, other))
        grid = range(low-120, high+121, 10)
        result.append(max(grid, key=lambda c: level(x, EDGE+48*ms, c/100)))
    return result


def verify(step, engines, output):
    score = source(step)
    requests, expansions = _project_score(score, (), None, False)
    pair = []
    for caps, policy in engines:
        job, audit = _plan_voice(requests[0], caps, {}, _read_map(policy), expansions, True, False)
        assert not job["unsupported"] and job["pcm"]["startFrame"] == 21000
        if pair:
            assert audit == original
        original = audit
        result = render(job, caps, COMPACT)
        data = base64.b64decode(result["audio"])
        assert len(data) == 231480*2
        pair.append(samples(data))
    if abs(step) <= 2 or abs(step) > 12:
        assert pair[0] == pair[1]
        print(step, "unchanged", flush=True)
        return
    assert pair[0][:EDGE-2304] == pair[1][:EDGE-2304]
    old, new = [peaks(x, step) for x in pair]
    print(step, old, new, flush=True)
    assert abs(new[0]-7500) <= 10 and abs(new[-1]-7500-step*100) <= 10
    assert abs(new[3]-7500-step*50) <= 40
    # A fifth settles at 36 ms. Its final two 10-cent bins may coincide.
    assert all(step*(b-a) > 0 for a, b in zip(new[1:5], new[2:6]))
    assert step*(new[-1]-new[-2]) >= 0
    assert abs(new[4]-new[2]) < .8*abs(old[4]-old[2])
    states = result["checkpoints"]
    assert states[5]["frame"] == 156000
    resumed = render(suffix(job, states[5], 5), caps, COMPACT)
    assert base64.b64decode(resumed["audio"]) == data[2*EDGE:]
    assert resumed["checkpoints"] == states[5:]
    label = ("up" if step > 0 else "down")+str(abs(step))
    (output/(label+".ostf")).write_bytes(score)
    compare(output/(label+".wav"), [x[EDGE-19200:EDGE+24000] for x in pair])


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    engines = [mapping(COMMAND+flags) for flags in ([], ["--wide-reentry-slide"])]
    assert engines[0][0]["engineId"] != engines[1][0]["engineId"]
    for step in (12, -12, 7, -7, 1, -2, 13):
        verify(step, engines, output)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
