"""Check spectral balance of final /e/ on the bilingual held duet."""
import base64
import json
import math
from pathlib import Path
import sys

from check_held_release import (PROFILES, compare, encode, held, observations, previous,
                                read_stem, render, run, samples, singer, suffix)


def prepare(root, output):
    output.mkdir(parents=True, exist_ok=False)
    for name in ("compact", "extended"):
        cmd = singer(name)+["--held-release", "--clear-final-e"]
        dest = output/name
        reports = run(held(7), dest, cmd, strict=True, mix=True, reuse=root/f"7-{name}-relax")
        assert [r["mode"] for r in reports] == ["full", "full"]
        print(name, flush=True)
    cmd = singer("extended")+["--held-release", "--clear-final-e"]
    data = json.loads(held(7))
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    edited, fresh = output/"edit", output/"fresh"
    reports = run(encode(data), edited, cmd, strict=True, mix=True, reuse=output/"extended")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    run(encode(data), fresh, cmd, strict=True, mix=True)
    for voice in (0, 1):
        assert previous(edited, voice) == previous(fresh, voice)
    assert (edited/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()


def balance(block):
    """Hann-windowed power at >=1800 Hz relative to lower bins, 20 Hz/bin."""
    assert len(block) == 2400
    x = [v*(.5-.5*math.cos(math.tau*i/2399)) for i, v in enumerate(block)]
    # Goertzel for the positive low bins. Parseval gives the remaining energy.
    low = sum(x)**2
    for k in range(1, 90):
        coeff = 2*math.cos(math.tau*k/2400)
        a = b = 0.
        for v in x:
            a, b = v+coeff*a-b, a
        low += 2*(a*a+b*b-coeff*a*b)
    return 10*math.log10((2400*sum(v*v for v in x)-low)/low)


def verify(root, output):
    rows = []
    for name in ("compact", "extended"):
        prior, current = root/f"7-{name}-relax", output/name
        for voice in (0, 1):
            before, raw, checkpoints = previous(prior, voice)
            job, pcm, states = previous(current, voice)
            caps = job["capabilities"]
            assert caps["clearFinalE"] and "-cleare" in caps["engineId"]
            assert before["pcm"] == job["pcm"] and len(raw) == len(pcm) == 226560
            assert before["phonemes"] == job["phonemes"] and states == checkpoints
            assert job["phonemes"][-1]["symbol"] == "e"
            assert raw[:2*100320] == pcm[:2*100320] and raw != pcm
            x, y = samples(raw), samples(pcm)
            assert max(map(abs, y)) < 32767
            midi = job["notes"][-1]["midi"]
            a, b = [observations(v, midi) for v in (x, y)]
            shift = max(abs(u-v) for u, v in zip(a["levels"], b["levels"]))
            assert shift < 1
            old, new = [[balance(v[j:j+2400]) for j in range(98400, 112800, 2400)]
                        for v in (x, y)]
            assert old[-1]-old[-2] > 5 and abs(new[-1]-new[-2]) < 2.5
            part = suffix(job, states[13], 13)
            reply = render(part, caps, PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*(76800-21600):]
            assert reply["checkpoints"] == states[13:]
            for i in (0, 5):
                other, audio, history = previous(root/f"{i}-{name}-relax", voice)
                result = render(suffix(other, history[13], 13), caps, PROFILES[name])
                assert base64.b64decode(result["audio"]) == audio[2*(76800-21600):]
            compare(output/f"{name}-{voice}.wav", (x, y))
            rows.append(dict(profile=name, midi=midi, oldDb=old, newDb=new,
                             maxLevelShiftDb=shift, prior=a, current=b))
            print(name, midi, old[-1]-old[-2], new[-1]-new[-2], shift, flush=True)
        compare(output/f"{name}-duet.wav", [read_stem(p/"mix.wav") for p in (prior, current)])
    (output/"balance.json").write_bytes(encode(rows))


if __name__ == "__main__":
    source, destination = map(Path, sys.argv[1:])
    prepare(source, destination)
    verify(source, destination)
