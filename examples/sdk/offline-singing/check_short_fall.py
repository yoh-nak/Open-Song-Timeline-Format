"""Compare brief downward landings after the same marked reattack."""
import base64
import json
from math import log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_close_reattack import FLAGS, MARK
from check_join import rms
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from check_unison_core import unison
from check_voice_choices import encode
from continuous import COMPACT, EXTENDED, render
from mixed_entries import FULL, SMALL, mapping
from negotiate import _plan_voice, _project_score, _read_map, run
from reuse import previous


def falling_score(interval, gap=None):
    song = json.loads(unison(68, 48))
    clip = song["tracks"][0]["clips"][0]
    clip["notes"][-1]["pitch"] += interval
    if gap is not None:
        lyrics = song["lyrics"]
        lyrics["phrases"][0]["text"] += " ah"
        lyrics["units"].append(dict(lyrics["units"][1], id="u.5"))
        lyrics["alignments"].append(dict(id="link.lead.5", voiceId="voice.lead",
                                         noteIds=["lead.5"], unitIds=["u.5"]))
        start = 2124+gap
        clip["notes"].append(dict(id="lead.5", start=start, duration=240, pitch=64))
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        phones.append(dict(phones[2], id="a.lead.5", unitId="u.5", noteId="lead.5",
                           start=start, duration=240))
    return encode(song)


def verify(output, interval, singer=FULL, gap=None):
    score = falling_score(interval, gap)
    requests, expression = _project_score(score, (), None, False)
    flags = FLAGS+MARK+["--close-reattack", "--brief-reattack", "--reattack=a.lead.4", "--reattack-core"]
    caps, policy = mapping(singer+flags)
    profile, choices = (COMPACT, _read_map(policy)) if singer == SMALL else (EXTENDED, {})
    job, _ = _plan_voice(requests[0], caps, {}, choices, expression, True, False)
    result = render(job, caps, profile)
    states = result["checkpoints"]
    assert states[6]["frame"] == 114000
    edge = 114000-job["pcm"]["startFrame"]
    data = base64.b64decode(result["audio"])
    part = suffix(job, states[6], 6)
    resumed = render(part, caps, profile)
    assert base64.b64decode(resumed["audio"]) == data[2*edge:]
    assert resumed["checkpoints"] == states[6:]
    control = render(part, dict(caps, shortFallLanding=False), profile)
    old = data[:2*edge]+base64.b64decode(control["audio"])
    assert old[:2*(edge+288)] == data[:2*(edge+288)]
    assert old[2*(edge+1812):] == data[2*(edge+1812):]
    if gap is not None:
        assert states[7]["frame"] == 118200+gap*50
        assert not any(data[2*(edge+4200):2*(edge+4200+gap*50)])
        assert control["checkpoints"] == states[6:]
    if interval >= -2 or gap == 0:
        assert old == data
        return 0.
    pair = [samples(pcm) for pcm in (old, data)]

    def excess(x):
        def db(t):
            i = edge+48*t
            return 20*log10(rms(x[i-240:i+240]))
        return max(db(t) for t in range(12, 31))-db(39)

    a, b = map(excess, pair)
    name = "compact" if singer == SMALL else "extended"
    print(name, interval, gap, round(a, 3), round(b, 3), flush=True)
    assert 0 <= b <= a
    if gap is None or gap >= 12:
        assert a-b > .15
    if interval == -7 and gap in (None, 96):
        if gap is not None:
            name += "-rest"
        (output/f"{name}.ostf").write_bytes(score)
        end = edge+4200 if gap is None else edge+21000
        compare(output/f"{name}.wav", [x[edge-19200:end] for x in pair])
    return a-b


def verify_mix(root):
    cmd = FULL+FLAGS+MARK+["--close-reattack", "--brief-reattack", "--reattack=a.lead.4", "--reattack-core"]
    for label, interval in (("base", -5), ("edit", -7), ("fresh", -7)):
        song = json.loads(unison(68, 48))
        song["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += interval
        reports = run(encode(song), root/label, FULL+FLAGS, routes={"voice.lead": cmd},
                      strict=True, mix=True, reuse=root/"base" if label == "edit" else None)
        if label == "edit":
            assert [r["mode"] for r in reports] == ["partial", "reused"]
    assert previous(root/"base", 1)[1] == previous(root/"edit", 1)[1]
    assert previous(root/"edit", 0) == previous(root/"fresh", 0)
    mix = (root/"edit/mix.wav").read_bytes()
    assert mix == (root/"fresh/mix.wav").read_bytes() != (root/"base/mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    for interval in (-5, -7, -9, -2, 7):
        verify(output, interval)
    verify(output, -7, SMALL)
    with TemporaryDirectory() as temp:
        verify_mix(Path(temp))
