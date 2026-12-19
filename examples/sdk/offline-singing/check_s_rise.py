"""Isolate post-s rise control on bilingual phrases and pitched vowel probes."""
import base64
from copy import deepcopy
from pathlib import Path
import sys

from check_air_onset import step
from check_palatal_flow import compare, samples
from check_repeated_s import db
from check_stop_ending import suffix
from continuous import PROFILES, render
from first_hearing import command, previous
from mixed_entries import mapping


def jumps(x, edge):
    for width in (48, 96, 144, 192, 240):
        levels = [db(x[i:i+width]) for i in range(edge-width, edge+960, width)]
        yield max(abs(a-b) for a, b in zip(levels, levels[1:]))


def probes(part, profile, old, new):
    def pair(req):
        return [samples(base64.b64decode(render(req, caps, profile)["audio"])) for caps in (old, new)]

    changed = 0
    edge = part["phonemes"][1]["startFrame"]-part["pcm"]["startFrame"]
    for symbol in "aeiou":
        for pitch in (50, 57, 62, 69, 76):
            req = deepcopy(part)
            vowel = req["phonemes"][1]
            vowel["symbol"] = symbol
            note = next(n for n in req["notes"] if n["id"] == vowel["resolvedNoteId"])
            note["midi"] = pitch
            x, y = pair(req)
            assert x[:edge+121] == y[:edge+121] and x[edge+959:] == y[edge+959:]
            if x != y:
                changed += 1
                assert all(abs(v) <= abs(u) for u, v in zip(x, y))
                assert step(y, edge) <= step(x, edge), (symbol, pitch)
    print("changed probes", changed, "of 25", flush=True)
    assert changed
    for case in ("curve", "short", "private", "gap"):
        req = deepcopy(part)
        vowel = req["phonemes"][1]
        if case == "curve":
            req["pitchCurves"] = [dict(targetNoteId=vowel["resolvedNoteId"], interpolation="linear",
                                       points=[dict(frame=vowel["startFrame"], value=0),
                                               dict(frame=vowel["endFrame"], value=25)])]
        elif case == "short":
            vowel["endFrame"] = vowel["startFrame"]+960
        elif case == "private":
            vowel["namespace"] = "private"
        else:
            req["phonemes"][0]["endFrame"] -= 1
        x, y = pair(req)
        assert x == y, case


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    for name in ("compact", "extended"):
        profile = PROFILES[name]
        old, _ = mapping([arg for arg in command(name) if arg != "--s-rise-control"])
        new, _ = mapping(command(name))
        assert old["engineId"] != new["engineId"]
        for i in (0, 2, 3, 6):
            job, pcm, states = previous(root/f"{i}-{name}", 0)
            assert job["capabilities"] == new
            k, = [n for n, p in enumerate(job["phonemes"]) if p["symbol"] == "s"]
            edge = states[k+1]["frame"]-job["pcm"]["startFrame"]
            before = render(dict(job, capabilities=old), old, profile)
            assert before["checkpoints"] == states
            a, b = samples(base64.b64decode(before["audio"])), samples(pcm)
            if i != 2:
                assert a == b
                continue
            assert a[:edge+121] == b[:edge+121] and a[edge+959:] == b[edge+959:]
            for x in (a, b):
                print(name, [round(v, 3) for v in jumps(x, edge)], flush=True)
            assert all(v <= u for u, v in zip(jumps(a, edge), jumps(b, edge)))
            assert step(b, edge) < step(a, edge)-2
            compare(output/f"{name}.wav", (a, b))
            resumed = render(suffix(job, states[k+1], k+1), new, profile)
            assert base64.b64decode(resumed["audio"]) == pcm[2*edge:]
            assert resumed["checkpoints"] == states[k+1:]
            probes(suffix(job, states[k], k), profile, old, new)


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
