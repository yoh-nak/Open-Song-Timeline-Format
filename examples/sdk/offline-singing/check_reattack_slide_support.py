"""Keep the onset of a mapped vowel audible during a selected pitch slide."""
import base64
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_high_join import level
from check_plain_vowel import phrase
from check_reattack_support import FLAGS
from check_reentry_slide import contour
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import COMPACT, render
from mixed_entries import FULL, SMALL, entries, mapping
from negotiate import run
from ostf_sdk._offline_singing import _requests
from reuse import previous


def save(folder, step, prior=None):
    source = phrase(step)
    cmd = SMALL+FLAGS
    ids = entries(_requests(source)[0], *mapping(cmd))
    assert ids == ["a.lead.3"]
    cmd += ["--reattack="+ids[0], "--reentry-slide", "--reattack-support"]
    reports = run(source, folder, FULL+FLAGS, routes={"voice.lead": cmd},
                  ipa_map=mapping(cmd)[1], strict=True, mix=True, reuse=prior)
    modes = [r["mode"] for r in reports]
    print(folder.name, modes, flush=True)
    return modes


def probe(folder, step):
    job, data, states = previous(folder, 0)
    edge = 156000-job["pcm"]["startFrame"]
    caps = job["capabilities"]
    assert caps["reattackSlideSupport"] and states[5]["frame"] == 156000
    control = dict(caps, reattackSlideSupport=False)
    part = suffix(job, states[4], 4)
    offset = states[4]["frame"]-job["pcm"]["startFrame"]
    dry = data[:2*offset]+base64.b64decode(render(part, control, COMPACT)["audio"])
    assert dry[:2*(edge-1440)] == data[:2*(edge-1440)]
    pair = samples(dry), samples(data)
    assert len(data) == len(dry) == 231480*2
    paths = []
    for index, x in enumerate(pair):
        levels = [level(x, edge+t*48, 79+step*p) for t, p in ((-48, 0), (0, .5), (48, 1))]
        path = contour(x, edge, range(52, 72))
        paths.append(path)
        dip = (levels[0]+levels[2])/2-levels[1]
        assert 7 < dip < 11 if index else dip > 25
        print(step, dip, [round(v, 2) for v in path], flush=True)
    # The outgoing vibrato is still settling at -36 ms.
    assert max(abs(a-b) for a, b in zip(*paths)) < .5
    assert all(step*(b-a) > 0 for a, b in zip(path[1:], path[2:]))
    assert abs(path[3]-440*2**((79+step/2-69)/12)) < 3
    assert abs(path[-1]-440*2**((79+step-69)/12)) < 1
    resumed = render(suffix(job, states[5], 5), caps, COMPACT)
    assert base64.b64decode(resumed["audio"]) == data[2*edge:]
    assert resumed["checkpoints"] == states[5:]
    return [x[edge-24000:edge+36000] for x in pair]


def check(output):
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        root = Path(temp)
        with TemporaryDirectory() as prior:
            down = Path(prior)/"down"
            save(down, -1)
            compare(output/"down.wav", probe(down, -1))
            assert save(root/"up", 1, down) == ["partial", "reused"]
            assert previous(down, 1)[1] == previous(root/"up", 1)[1]
        save(root/"fresh", 1)
        assert previous(root/"up", 0) == previous(root/"fresh", 0)
        assert (root/"up/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
        compare(output/"up.wav", probe(root/"up", 1))
    for name, step in (("down", -1), ("up", 1)):
        (output/(name+".ostf")).write_bytes(phrase(step))


if __name__ == "__main__":
    check(Path(sys.argv[1]))
