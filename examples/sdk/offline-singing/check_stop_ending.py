"""Measure a sung final vowel approaching a same-note unvoiced stop."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
import wave

from check_long_breath import db
from check_palatal_flow import compare, samples
from continuous import K_RELEASE, PROFILES, render
from reuse import previous
from wind_song import encode, sing, wind


def suffix(job, state, index):
    start = state["frame"]
    shape = job["pcm"]
    pcm = dict(shape, startFrame=start,
               frameCount=shape["frameCount"]+shape["startFrame"]-start)
    return dict(job, resume=state, phonemes=job["phonemes"][index:], pcm=pcm)


def check_guards(part, old, new, profile):
    def pair(probe):
        return [base64.b64decode(render(probe, caps, profile)["audio"]) for caps in (old, new)]

    for symbol in "ptk":
        probe = deepcopy(part)
        vowel, stop = probe["phonemes"]
        stop["symbol"] = symbol
        a, b = pair(probe)
        assert a != b
        # Keep the total duration while moving the closure too early
        # for the bounded lookahead or separating the two lyric units.
        stop["unit_id"] = probe["units"][0]["id"]
        a, b = pair(probe)
        assert a == b
        stop["unit_id"] = vowel["unit_id"]
        stop["startFrame"] = vowel["endFrame"] = stop["endFrame"]-12480
        a, b = pair(probe)
        assert a == b


def verify(root):
    source = wind()
    (root / "wind.ostf").write_bytes(source)
    sing(source, root / "duet", "extended")
    results, pairs = {}, []
    for i, name in enumerate(("extended", "compact-wide")):
        job, pcm, states = previous(root / "duet", i)
        profile = PROFILES[name]
        caps = job["capabilities"]
        old = dict(caps)
        assert old.pop("stopEnding")
        # Isolate vowel shaping. Both takes keep the same stop airflow.
        assert old["stopAir"]
        prior = render(job, old, profile)
        x, y = samples(base64.b64decode(prior["audio"])), samples(pcm)
        pairs.append((x, y))
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        vowel, stop = job["phonemes"][-2:]
        assert [vowel["symbol"], stop["symbol"]] == ["i", "k"]
        assert vowel["endFrame"] == stop["startFrame"] == 229200
        assert stop["endFrame"] == 232800
        at = 229200-origin
        burst = 232800-origin-K_RELEASE
        assert x[:at-7680] == y[:at-7680] and len(x) == len(y) == 211680
        assert prior["checkpoints"][:30] == states[:30]
        for k in (29, 30):
            part = suffix(job, states[k], k)
            answer = render(part, caps, profile)
            offset = states[k]["frame"]-origin
            assert base64.b64decode(answer["audio"]) == pcm[2*offset:]
            assert answer["checkpoints"] == states[k:]
        check_guards(suffix(job, states[29], 29), old, caps, profile)
        levels = [[db(z, at+48*ms, 480) for ms in (-160, -120, -80, -40, -20, -10)]
                  for z in (x, y)]
        jumps = [abs(z[at]-z[at-1]) for z in (x, y)]
        bursts = [db(z, burst, 960) for z in (x, y)]
        print(name, levels, jumps, bursts, flush=True)
        assert 3 < levels[0][3]-levels[1][3] < 5 and jumps[1] <= jumps[0]
        assert abs(bursts[0]-bursts[1]) < 1 and max(map(abs, y)) < 32767
        results[name] = dict(vowelDbfs=levels, edgeStep=jumps, burstDbfs=bursts)

    mixes = [[(a+b)//2 for a, b in zip(lead, lower, strict=True)] for lead, lower in zip(*pairs)]
    with wave.open(str(root / "duet/mix.wav"), "rb") as stream:
        assert list(samples(stream.readframes(stream.getnframes()))) == mixes[1]
    compare(root / "duet-ab.wav", mixes)
    score = json.loads(source)
    events = score["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[-2]["duration"] -= 12
    events[-1]["start"] -= 12
    events[-1]["duration"] += 12
    # A timing edit invalidates the lead's checkpoints. An isolated
    # pitch edit on that new timing can resume with bounded lookahead.
    moved = sing(encode(score), root / "moved", "extended", root / "duet")
    assert [m["mode"] for m in moved] == ["full", "reused"]
    score["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 1
    changed = encode(score)
    modes = sing(changed, root / "partial", "extended", root / "moved")
    assert [m["mode"] for m in modes] == ["partial", "reused"]
    sing(changed, root / "fresh", "extended")
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(results))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
