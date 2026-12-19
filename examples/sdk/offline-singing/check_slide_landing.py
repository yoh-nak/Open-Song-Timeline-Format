"""Measure the vowel after marked fifth and octave slides in memory."""
import base64
from math import log10
from pathlib import Path
import sys

from check_join import rms
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_wide_reentry import COMMAND, EDGE, peaks, source
from continuous import COMPACT, _settle_slide, render
from mixed_entries import mapping
from negotiate import _plan_voice, _project_score, _read_map


def level(x, ms):
    center = EDGE+48*ms
    return 20*log10(rms(x[center-288:center+288])/32768)


def excess(x):
    body = sorted(level(x, t) for t in (90, 102, 114, 126, 138))[2]
    return max(level(x, t) for t in range(20, 81))-body


def verify(output, step, engines):
    score = source(step)
    requests, expansions = _project_score(score, (), None, False)
    pair = []
    for caps, policy in engines:
        job, audit = _plan_voice(requests[0], caps, {}, _read_map(policy), expansions, True, False)
        assert not job["unsupported"] and job["pcm"]["startFrame"] == 21000
        result = render(job, caps, COMPACT)
        data = base64.b64decode(result["audio"])
        assert len(data) == 231480*2
        pair.append(samples(data))
        if len(pair) == 1:
            original = audit, result["checkpoints"]
            # Check the duration and interval guards on real PCM.
            for duration, cents in ((9600, 1200), (48000, 200)):
                probe = bytearray(data)
                _settle_slide(probe, EDGE, duration, cents)
                assert probe == data
        else:
            assert (audit, result["checkpoints"]) == original
    a, b = pair
    before, after = map(excess, pair)
    print(step, round(before, 3), round(after, 3), flush=True)
    if abs(step) == 7:
        assert a == b
        return
    left, right = EDGE+16*48, EDGE+84*48
    assert a[:left] == b[:left] and a[right:] == b[right:]
    assert all(abs(y) <= abs(x) for x, y in zip(a[left:right], b[left:right]))
    assert before > after and after < 1
    if step < 0:
        assert before-after > 1
    old, new = [peaks(x, step) for x in pair]
    print("pitch", old, new, flush=True)
    assert max(abs(x-y) for x, y in zip(old, new)) <= 10
    states = result["checkpoints"]
    assert states[5]["frame"] == 156000
    tail = render(suffix(job, states[5], 5), caps, COMPACT)
    assert base64.b64decode(tail["audio"]) == data[2*EDGE:]
    assert tail["checkpoints"] == states[5:]
    name = "down" if step < 0 else "up"
    (output/(name+".ostf")).write_bytes(score)
    compare(output/(name+".wav"), [x[EDGE-19200:EDGE+24000] for x in pair])


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    engines = [mapping(COMMAND+["--wide-reentry-slide"]+flags) for flags in ([], ["--slide-landing"])]
    assert engines[0][0]["engineId"] != engines[1][0]["engineId"]
    for step in (-12, 12, -7, 7):
        verify(output, step, engines)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
