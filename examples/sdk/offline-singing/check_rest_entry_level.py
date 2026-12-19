"""Measure the voiced crest separately from the initial aspiration."""
import base64
import json
from math import log10
from pathlib import Path
import sys

from check_close_reattack import FLAGS, MARK
from check_high_join import level
from check_join import rms
from check_palatal_flow import compare, samples
from check_rest_fall import check_edit
from check_short_fall import falling_score
from check_stop_ending import suffix
from check_voice_choices import encode
from continuous import COMPACT, EXTENDED, render
from mixed_entries import FULL, SMALL, mapping
from negotiate import _plan_voice, _project_score, _read_map, exchange


def crest(x, start):
    def db(t):
        i = start+48*t
        return 20*log10(rms(x[i-384:i+384]))
    return max(db(t) for t in range(8, 61, 2))-sum(db(t) for t in (72, 88, 104))/3


def check(output, singer):
    cmd = singer+FLAGS+MARK+["--close-reattack", "--brief-reattack", "--reattack=a.lead.4", "--reattack-core"]
    enabled = cmd+["--rest-entry-level"]
    old, old_policy = mapping(cmd)
    caps, policy = mapping(enabled)
    assert caps["engineId"] != old["engineId"]
    assert caps["timing"]["lookaheadFrames"] == old["timing"]["lookaheadFrames"]+5040
    profile, name = (COMPACT, "compact") if singer == SMALL else (EXTENDED, "extended")
    cases = [(96, 64), (6, 64), (48, 64), (240, 64)]
    if singer == FULL:
        cases += [(96, midi) for midi in (52, 57, 60, 68, 72, 76, 80)]
    for gap, midi in cases:
        song = json.loads(falling_score(-7, gap))
        song["tracks"][0]["clips"][0]["notes"][-1]["pitch"] = midi
        score = encode(song)
        requests, expansions = _project_score(score, (), None, False)

        def plan(engine, rules):
            choices = _read_map(rules) if singer == SMALL else {}
            return _plan_voice(requests[0], engine, {}, choices, expansions, True, False)[0]

        job = plan(caps, policy)
        result = render(job, caps, profile)
        data = base64.b64decode(result["audio"])
        states = result["checkpoints"]
        edge = 118200+gap*50-job["pcm"]["startFrame"]
        part = suffix(job, states[7], 7)
        tail = render(part, caps, profile)
        assert states[7]["frame"] == 118200+gap*50
        assert tail["checkpoints"] == states[7:] and base64.b64decode(tail["audio"]) == data[2*edge:]
        prior = data[:2*edge]+base64.b64decode(render(part, old, profile)["audio"])
        assert prior[:2*(edge+672)] == data[:2*(edge+672)]
        assert prior[2*(edge+3360):] == data[2*(edge+3360):]
        if gap == 6 or midi == 80:
            assert prior == data
        pair = [samples(pcm) for pcm in (prior, data)]
        a, b = [crest(x, edge) for x in pair]
        print(name, gap, midi, round(a, 3), round(b, 3), flush=True)
        assert b <= a+.001
        if gap >= 96 and midi == 64:
            assert a-b > .25 and b < 1
        if gap == 96 and midi == 64:
            baseline = plan(old, old_policy)
            for key in ("pcm", "notes", "phonemes", "pitchCurves", "units", "tempos"):
                assert job[key] == baseline[key]
            assert base64.b64decode(exchange(cmd, baseline)["audio"]) == prior
            assert base64.b64decode(exchange(enabled, job)["audio"]) == data
            for x in pair:
                cents = max(range(-100, 101, 5), key=lambda c: level(x, edge+48*40, midi+c/100))
                assert abs(cents) <= 10
            (output/f"{name}.ostf").write_bytes(score)
            compare(output/f"{name}.wav", [x[edge-12000:edge+12000] for x in pair])


def check_curve():
    song = json.loads(falling_score(-7, 96))
    clip = song["tracks"][0]["clips"][0]
    note = clip["notes"][-1]
    at = note["start"]
    clip["vocalPerformances"][0]["pitchCurves"].append(dict(
        id="bend.5", targetNoteId=note["id"], unit="cents", interpolation="linear",
        points=[dict(at=at, value=-60), dict(at=at+note["duration"], value=50)]))
    requests, expansions = _project_score(encode(song), (), None, False)
    pair = []
    for extra in ([], ["--rest-entry-level"]):
        caps, _ = mapping(FULL+FLAGS+extra)
        job, _ = _plan_voice(requests[0], caps, {}, {}, expansions, True, False)
        assert job["pitchCurves"][-1]["targetNoteId"] == note["id"]
        pair.append(render(job, caps, EXTENDED)["audio"])
    assert pair[0] == pair[1]


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    for singer in (FULL, SMALL):
        check(folder, singer)
    check_curve()
    check_edit(entry_level=True)
