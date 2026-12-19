"""Switch singers on one vowel line, keeping source IPA and distinct lyric attacks."""
import base64
from copy import deepcopy
from math import log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_high_join import level
from check_join import rms
from check_palatal_flow import compare, samples
from check_reattack_core import chain
from check_stop_ending import suffix
from check_unison_core import unison
from check_vowel_line import line
from continuous import COMPACT, render
from mixed_entries import FULL, LINE, SMALL, entries, line_route, mapping, sing_line
from negotiate import _plan_voice, _project_score, _read_map, run
from ostf_sdk._offline_singing import _requests
from reuse import previous


def guards():
    caps, policy = mapping(SMALL+LINE)
    request = _requests(chain())[0]
    assert not entries(request, caps, policy)
    assert entries(request, caps, policy, brief=True) == ["a.lead.3", "a.lead.4"]
    for change in (dict(symbol="i"), dict(namespace="custom")):
        trial = deepcopy(request)
        trial["phonemes"][5].update(change)
        assert not entries(trial, caps, policy, brief=True)
    for frames in (2399, 2400):
        trial = deepcopy(request)
        center, last = trial["phonemes"][5:7]
        center["endFrame"] = last["startFrame"] = center["startFrame"]+frames
        trial["notes"][-2]["endFrame"] = trial["notes"][-1]["startFrame"] = center["endFrame"]
        assert len(entries(trial, caps, policy, brief=True)) == (2 if frames == 2400 else 0)


def brief_audio():
    for score in (chain(), unison(68, 48)):
        requests, expansions = _project_score(score, (), None, False)
        command, policy = line_route(requests[0], "compact")
        caps, _ = mapping(command)
        assert caps["reattackEvents"] == ["a.lead.3", "a.lead.4"]
        job, _ = _plan_voice(requests[0], caps, {}, _read_map(policy), expansions, True, False)
        result = render(job, caps, COMPACT)
        x = samples(base64.b64decode(result["audio"]))
        for state in result["checkpoints"][5:7]:
            edge = state["frame"]-job["pcm"]["startFrame"]
            # Compare 8 ms RMS windows 21 ms either side of the join.
            left, center, right = [rms(x[i-192:i+192]) for i in (edge-1008, edge, edge+1008)]
            assert center > 0 and 6 < 10*log10(left*right/center**2) < 14


def measure(x, edge, middle):
    def db(t):
        i = edge+48*t
        return 20*log10(rms(x[i-240:i+240]))
    depth = .5*(db(-60)+db(60))-db(0)
    pitch = [max(range(-250, 251, 10), key=lambda c: level(x, edge+48*t, middle+c/100))
             for t in (-36, -18, -9, 0, 9, 18, 36)]
    print(round(depth, 2), pitch, flush=True)
    return depth, pitch


def check(output, root):
    score = line()
    (output/"line.ostf").write_bytes(score)
    sing_line(score, root/"native", "extended")
    native = previous(root/"native", 0)[0]
    cmd = SMALL+LINE
    run(score, root/"merged", FULL, routes={"voice.lead": cmd}, strict=True,
        ipa_map=mapping(cmd)[1], mix=True, reuse=root/"native")
    reports = sing_line(score, root/"marked", "compact", root/"native")
    assert [r["mode"] for r in reports] == ["full", "reused"]
    job, data, states = previous(root/"marked", 0)
    plain, old, _ = previous(root/"merged", 0)
    assert [p["symbol"] for p in native["phonemes"][4:7]] == ["i", "y", "i"]
    assert [p["symbol"] for p in job["phonemes"][4:7]] == ["i"]*3
    assert job["capabilities"]["reattackEvents"] == ["a.lead.3", "a.lead.4"]
    assert job["phonemes"] == plain["phonemes"]
    for key in ("units", "notes", "tempos", "pcm", "pitchCurves", "sourceSha256"):
        assert native[key] == job[key] == plain[key]
    assert previous(root/"native", 1)[1] == previous(root/"marked", 1)[1]
    origin = job["pcm"]["startFrame"]
    pair = samples(old), samples(data)
    for i, middle, direction in ((5, 69.5, 1), (6, 69, -1)):
        edge = states[i]["frame"]-origin
        before, step = measure(pair[0], edge, middle)
        after, slide = measure(pair[1], edge, middle)
        assert before < 4 and 6 < after < 14
        assert abs(slide[3]) <= 25
        assert abs(slide[4]-slide[2]) < abs(step[4]-step[2])
        assert all(direction*(b-a) >= -10 for a, b in zip(slide, slide[1:]))
        resumed = render(suffix(job, states[i], i), job["capabilities"], COMPACT)
        assert base64.b64decode(resumed["audio"]) == data[2*edge:]
        assert resumed["checkpoints"] == states[i:]
    compare(output/"compact.wav", [x[102000-origin:174000-origin] for x in pair])
    changed = sing_line(line(True), root/"edit", "compact", root/"marked")
    assert [r["mode"] for r in changed] == ["partial", "reused"]
    sing_line(line(True), root/"fresh", "compact")
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    assert (root/"edit/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert line() == score


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=False)
    guards()
    brief_audio()
    with TemporaryDirectory() as temp:
        check(folder, Path(temp))
