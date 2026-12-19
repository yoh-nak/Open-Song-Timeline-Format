"""Check the first 10 ms of a short vowel after IPA s, including short rests."""
import base64
from copy import deepcopy
import json
from math import log10
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_fricative_sh import pair
from check_join import rms
from check_palatal_flow import compare, samples
from check_stop_ending import suffix
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, supported_lead


def score(gap):
    song = json.loads(pair("s", 12))
    clip = song["tracks"][0]["clips"][0]
    phones = clip["vocalPerformances"][0]["phonemeEvents"]
    phones[1]["duration"] -= gap
    phones[-1]["duration"] = clip["notes"][-1]["duration"] = 48
    return encode(song)


def rise(x, edge):
    return 20*log10(rms(x[edge+240:edge+480])/rms(x[edge:edge+240]))


def sweep(job, name):
    trial = deepcopy(job)
    left, consonant, right = trial["phonemes"] = trial["phonemes"][1:]
    edge = 5400
    left["startFrame"] = trial["pcm"]["startFrame"] = 78000-edge
    caps = job["capabilities"]
    profile = PROFILES[name]
    results = []
    for gap in (0, 4, 30):
        left["endFrame"] = consonant["startFrame"]-gap*48
        for vowel in "aeiou":
            right["symbol"] = vowel
            for ms in (30, 50, 90):
                right["endFrame"] = trial["notes"][-1]["endFrame"] = 78000+ms*48
                trial["pcm"]["frameCount"] = edge+ms*48
                dry, wet = [render(trial, c, profile) for c in (dict(caps, briefSOnset=False), caps)]
                assert dry["checkpoints"] == wet["checkpoints"]
                a, b = [samples(base64.b64decode(r["audio"])) for r in (dry, wet)]
                assert a[:edge+1] == b[:edge+1] and a[edge+288:] == b[edge+288:]
                assert not any(b[4800-gap*48:4800])
                assert max(map(abs, b[edge:edge+480])) <= max(map(abs, a[edge:edge+480]))
                if ms == 90:
                    assert a == b
                else:
                    results.append((rise(a, edge), rise(b, edge)))
                    assert 0 <= results[-1][1] <= results[-1][0]
    print(name, "means", [sum(v)/len(v) for v in zip(*results)],
          "improved", sum(y < x for x, y in results), flush=True)
    assert sum(y < x for x, y in results) >= 25


def check(output, root):
    main, edit = score(0), score(24)
    (output/"kasa.ostf").write_bytes(main)
    (output/"rest.ostf").write_bytes(edit)
    for name in ("extended", "compact-wide", "compact"):
        cmd = supported_lead(name)+["--brief-s", "--s-release", "--s-onset-level"]

        def save(data, label, prior=None):
            return run(data, root/label, connected_singer("compact-wide"), routes={"voice.lead": cmd},
                       strict=True, mix=True, reuse=root/prior if prior else None)

        save(main, name)
        modes = save(edit, name+"edit", name)
        save(edit, name+"rest")
        print(name, [m["mode"] for m in modes], flush=True)
        # Changing the first vowel invalidates the opening k lookahead.
        assert [m["mode"] for m in modes] == ["full", "reused"]
        pitched = json.loads(edit)
        pitched["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
        modes = save(encode(pitched), name+"pitch", name+"rest")
        save(encode(pitched), name+"fresh")
        assert [m["mode"] for m in modes] == ["partial", "reused"]
        assert (root/(name+"pitch")/"mix.wav").read_bytes() == (root/(name+"fresh")/"mix.wav").read_bytes()
        assert (root/(name+"edit")/"mix.wav").read_bytes() == (root/(name+"rest")/"mix.wav").read_bytes()
        for tag in ("", "rest"):
            job, pcm, states = previous(root/(name+tag), 0)
            caps, profile = job["capabilities"], PROFILES[name]
            assert caps["briefSOnset"] and states[3]["frame"] == 78000
            edge = 78000-job["pcm"]["startFrame"]
            control = render(job, dict(caps, briefSOnset=False), profile)
            a, b = samples(base64.b64decode(control["audio"])), samples(pcm)
            assert a[:edge+1] == b[:edge+1] and a[edge+288:] == b[edge+288:]
            assert 0 < rise(b, edge) < rise(a, edge)
            if tag:
                assert not any(b[edge-1800:edge-600])
            for k in (2, 3):
                part = suffix(job, states[k], k)
                resumed = render(part, caps, profile)
                start = states[k]["frame"]-job["pcm"]["startFrame"]
                assert base64.b64decode(resumed["audio"]) == pcm[2*start:]
            print(name, tag, len(b), rise(a, edge), rise(b, edge), flush=True)
            compare(output/f"{name}{'-rest' if tag else ''}.wav", (a, b))
            if not tag:
                sweep(job, name)


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
