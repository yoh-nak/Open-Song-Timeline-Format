"""Measure both sides of a brief rounded vowel at equal high pitch."""
import base64
import json
from pathlib import Path
import sys
from math import log10
from tempfile import TemporaryDirectory

from check_high_join import level
from check_join import rms
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_unison_core import unison
from check_voice_choices import encode
from continuous import COMPACT_WIDE, EXTENDED, render
from mixed_entries import BASE, LINE, OPTIONS, mapping, sing_line
from negotiate import _plan_voice, _project_score
from reuse import previous


def span(x, edge):
    values = [20*log10(rms(x[i-192:i+192])) for i in range(edge-576, edge+577, 96)]
    return max(values)-min(values)


def sweep(singer, profile):
    cmd = BASE+[singer]+OPTIONS+LINE+["--short-vowels", "--brief-overlap",
                                     "--vowel-core", "--short-close-support"]
    caps = mapping(cmd)[0]
    for midi in (72, 73, 74, 76, 79, 81):
        for ticks in (24, 48):
            requests, exp = _project_score(unison(midi, ticks), (), None, False)
            job, _ = _plan_voice(requests[0], caps, {}, {}, exp, True, False)
            phones = job["phonemes"][3:7]
            part = dict(job, phonemes=phones, pcm=dict(job["pcm"], startFrame=102000,
                                                       frameCount=phones[-1]["endFrame"]-102000))

            def pair():
                return [samples(base64.b64decode(render(part, c, profile)["audio"]))
                        for c in (dict(caps, briefCoreJoin=False), caps)]

            old, new = pair()
            if midi == 72:
                assert old == new
                continue
            for edge in (9600, 9600+ticks*50):
                assert span(new, edge) < span(old, edge), (singer, midi, ticks, edge)
            if midi == 79:
                phones[2] = dict(phones[2], symbol="u")
                a, b = pair()
                assert a == b
    print(singer, "20 edge ranges reduced", flush=True)


def verify(output, root):
    score = unison(76, 24)
    (output/"high.ostf").write_bytes(score)
    sing_line(score, root/"base", "compact-wide")
    job, data, states = previous(root/"base", 0)
    caps = job["capabilities"]
    assert caps["briefCoreJoin"]
    origin = job["pcm"]["startFrame"]
    old = render(job, dict(caps, briefCoreJoin=False), COMPACT_WIDE)
    pair = [samples(p) for p in (base64.b64decode(old["audio"]), data)]
    for index in (5, 6):
        edge = states[index]["frame"]-origin
        assert states[index]["frame"] == (111600 if index == 5 else 112800)
        a, b = [span(x, edge) for x in pair]
        print(index, round(a, 3), round(b, 3), flush=True)
        assert b < 1 and a > 4
        tail = render(suffix(job, states[index], index), caps, COMPACT_WIDE)
        assert base64.b64decode(tail["audio"]) == data[2*edge:]
        assert tail["checkpoints"] == states[index:]
    mid = 112200-origin
    for offset in (-24, 0, 24):
        cents = max(range(-100, 101, 5), key=lambda c: level(pair[1], mid+offset*48, 76+c/100))
        print(offset, cents, flush=True)
        assert abs(cents) <= 15
    compare(output/"high.wav", [x[mid-14400:mid+14400] for x in pair])
    song = json.loads(score)
    song["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    edited = encode(song)
    modes = sing_line(edited, root/"edit", "compact-wide", root/"base")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    sing_line(edited, root/"fresh", "compact-wide")
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert previous(root/"edit", 1)[1] == previous(root/"base", 1)[1]
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert previous(root/"edit", 0)[1] != data


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    for name, profile in (("extended", EXTENDED), ("compact-wide", COMPACT_WIDE)):
        sweep(name, profile)
    with TemporaryDirectory() as temp:
        verify(output, Path(temp))
