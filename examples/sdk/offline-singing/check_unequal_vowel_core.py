"""Measure short Spanish /me/ and /se/ before a longer or shorter /o/."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
import math
from copy import deepcopy
from pathlib import Path
import sys

from check_quick_ne_core import (COMPACT, EXTENDED, PROFILES, capabilities, compare, db, error,
                                 pulse_positions, quick, read_stem, render, samples, suffix, take)
from check_direct_fast_glide import encode
from negotiate import _mix_pcm, _mix_plan, _project_score


def unequal(symbol, left, right):
    data = json.loads(quick(left, -7))
    lyrics = data["lyrics"]
    unit = lyrics["units"][3]
    unit.update(text=symbol+"e", pronunciation=symbol+"e")
    unit["phonetics"][0].update(language="es", symbols=[symbol, "e"])
    lyrics["phrases"][0]["text"] = data["song"]["title"] = "なみの "+symbol+"e oía"
    for track in data["tracks"]:
        clip = track["clips"][0]
        phones = clip["vocalPerformances"][0]["phonemeEvents"]
        phones[6]["symbol"] = symbol
        phones[8]["duration"] = clip["notes"][4]["duration"] = right
        for gate in (phones[9], clip["notes"][5]):
            gate.update(start=960+left+right, duration=960-left-right)
    return encode(data)


# Half-millisecond ticks after the tempo change. Controls straddle the fade.
CASES = ((40, 160), (30, 80), (39, 50), (80, 20), (24, 160), (41, 160))


def one_frame(job, points, caps):
    # Change the shared boundary in the engine clock while holding both
    # outer edges fixed. Compare the first two thirds of the 20 ms gate.
    part = deepcopy(suffix(job, points[7], 7))
    part["phonemes"] = part["phonemes"][:2]
    start = points[7]["frame"]
    part["pcm"]["frameCount"] = part["phonemes"][1]["endFrame"]-start
    waves = []
    for n in (959, 960, 961):
        part["phonemes"][0]["endFrame"] = part["notes"][3]["endFrame"] = start+n
        part["phonemes"][1]["startFrame"] = part["notes"][4]["startFrame"] = start+n
        reply = render(part, caps, PROFILES["compact"])
        waves.append(samples(base64.b64decode(reply["audio"]))[:640])
    power = sum(x*x for x in waves[1])
    return [10*math.log10((1+sum((x-y)**2 for x, y in zip(w, waves[1])))/(1+power))
            for w in (waves[0], waves[2])]


def check(args):
    root, name, symbol = args
    caps = capabilities((COMPACT if name == "compact" else EXTENDED)+["--phrase-v3"])
    old = dict(caps)
    assert old.pop("earlyVowelCore")
    assert old.pop("shortOI")
    assert old.pop("shortOIBalance")
    old["engineId"] = old["engineId"].replace("-quickcore2-shortoi2", "-quickcore")
    assert old["engineId"] != caps["engineId"]

    def requests(left, right):
        return _project_score((root/f"{symbol}-{left}-{right}.ostf").read_bytes(), (), None, False)[0]

    refs = [take(req, caps, name) for req in requests(320, 160)]
    for left, right in CASES:
        stems = []
        for req, reference in zip(requests(left, right), refs, strict=True):
            before, after = [take(req, c, name) for c in (old, caps)]
            stems.append((before, after))
            job, points, pcm = after
            origin = job["pcm"]["startFrame"]
            a, b, c = [p["frame"]-origin for p in points[7:10]]
            assert b-a == left*24 and c-b == right*24
            assert job["phonemes"] == before[0]["phonemes"]
            assert [p["symbol"] for p in job["phonemes"][6:9]] == [symbol, "e", "o"]
            # The existing /s/ release balances its final 6 ms against the
            # first ms of the vowel. No earlier sample may change.
            guard = a-(288 if symbol == "s" else 0)
            assert pcm[:2*guard] == before[2][:2*guard] == reference[2][:2*guard]
            assert pcm[2*a-2:2*a] == before[2][2*a-2:2*a]
            if symbol == "s":
                tail = [samples(t[2])[guard:a] for t in (before, after)]
                change = abs(db(tail[0])-db(tail[1]))
                print("s release", name, left, right, round(change, 4), flush=True)
                assert change < .5
            if left in (24, 41):
                assert pcm == before[2]
                continue
            x, y, ref = [samples(t[2])[a:b] for t in (before, after, reference)]
            original, current = error(x, ref), error(y, ref)
            print(name, symbol, left/2, right/2, job["voice"]["id"],
                  round(original, 2), round(current, 2), flush=True)
            assert current < original and max(map(abs, samples(pcm))) < 32767
            if left == 40:
                if symbol == "m" and name == "compact" and job["voice"]["id"] == "voice.lead":
                    prior = one_frame(before[0], before[1], old)
                    updated = one_frame(job, points, caps)
                    print("one frame", prior, updated, flush=True)
                    assert prior[1] > -15 and max(updated) < -50
                assert pulse_positions(before[0], before[2], name) == pulse_positions(job, pcm, name)
                for i in (7, 8):
                    part = suffix(job, points[i], i)
                    reply = render(part, caps, PROFILES[name])
                    offset = points[i]["frame"]-origin
                    assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                    assert reply["checkpoints"] == points[i:]
        if left == 40:
            mixes = []
            for voices in zip(*stems, strict=True):
                plan = _mix_plan([(None, v[0]) for v in voices])
                mixes.append(samples(_mix_pcm(plan, voices)))
            path = root/f"{name}-{symbol}e.wav"
            compare(path, mixes)
            pair = read_stem(path)
            n = len(mixes[0])
            assert abs(db(pair[:n])-db(pair[-n:])) < .001


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    for symbol in ("m", "s"):
        for left, right in (*CASES, (320, 160)):
            (target/f"{symbol}-{left}-{right}.ostf").write_bytes(unequal(symbol, left, right))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(check, [(target, name, symbol) for symbol in ("m", "s")
                              for name in ("compact", "extended")]))
