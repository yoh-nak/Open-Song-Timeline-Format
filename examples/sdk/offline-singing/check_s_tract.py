"""Isolate the final five milliseconds of tract colouring before the /s/ taper."""
import base64
from copy import deepcopy
import json
from pathlib import Path
from statistics import mean
import sys

from check_air_onset import step
from check_palatal_flow import compare, samples
from check_repeated_s import db
from check_stop_ending import suffix
from continuous import PROFILES, render
from first_hearing import command, encode, previous, run, score
from mixed_entries import mapping


def balance(x):
    # Eight-sample moving average and first difference are spectral proxies.
    smooth = [sum(x[i:i+8])/8 for i in range(len(x)-7)]
    diff = [b-a for a, b in zip(x, x[1:])]
    return db(smooth), db(diff)


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    rows = []
    for name in ("compact", "extended"):
        profile = PROFILES[name]
        old, _ = mapping([flag for flag in command(name) if flag != "--s-tract-bridge"])
        new, _ = mapping(command(name))
        assert new["engineId"] != old["engineId"] and new["timing"]["lookaheadFrames"] >= 2208
        for i in (0, 2, 3, 6):
            job, pcm, states = previous(root/f"{i}-{name}", 0)
            assert new == job["capabilities"]
            k, = [n for n, p in enumerate(job["phonemes"]) if p["symbol"] == "s"]
            origin = job["pcm"]["startFrame"]
            edge = states[k+1]["frame"]-origin
            before = render(dict(job, capabilities=old), old, profile)
            assert before["checkpoints"] == states
            a, b = samples(base64.b64decode(before["audio"])), samples(pcm)
            assert a[:edge-288] == b[:edge-288] and a[edge-48:] == b[edge-48:]
            assert max(map(abs, b)) == max(map(abs, a)) < 32767
            compare(output/f"{name}-{i}.wav", (a, b))
            (low, high), (opening, hiss) = [balance(x[edge-288:edge-48]) for x in (a, b)]
            rows.append((step(a, edge), step(b, edge), opening-low, hiss-high))
            print(name, i, [round(v, 3) for v in rows[-1]], flush=True)
            part = suffix(job, states[k], k)
            resumed = render(part, new, profile)
            assert base64.b64decode(resumed["audio"]) == pcm[2*(states[k]["frame"]-origin):]
            assert resumed["checkpoints"] == states[k:]
            if i == 0:
                for case in ("gap", "short", "curve"):
                    req = deepcopy(part)
                    vowel = req["phonemes"][1]
                    if case == "gap":
                        req["phonemes"][0]["endFrame"] -= 1
                    elif case == "short":
                        vowel["endFrame"] = vowel["startFrame"]+960
                    else:
                        req["pitchCurves"] = [dict(targetNoteId=vowel["resolvedNoteId"],
                            interpolation="linear", points=[dict(frame=vowel["startFrame"], value=0),
                                                            dict(frame=vowel["endFrame"], value=10)])]
                    assert render(req, old, profile)["audio"] == render(req, new, profile)["audio"]
    assert all(after <= before and low > 0 and abs(high) < .25
               for before, after, low, high in rows)
    assert sum(after < before for before, after, _, _ in rows) >= 6
    print("mean", list(map(mean, zip(*rows))))
    data = json.loads(score(2))
    data["tracks"][0]["clips"][0]["notes"][4]["pitch"] += 2
    edit, fresh = output/"edit", output/"fresh"
    reports = run(encode(data), edit, command("extended"), strict=True, mix=True,
                  reuse=root/"2-extended")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    run(encode(data), fresh, command("extended"), strict=True, mix=True)
    for voice in (0, 1):
        assert previous(edit, voice) == previous(fresh, voice)
    assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
