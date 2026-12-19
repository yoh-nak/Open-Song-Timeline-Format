"""Sustained pre-rest vowel release on both singer routes and tempo maps."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys
from unittest.mock import patch

import continuous

from check_phrase_v2 import V2, compare, db, encode, previous, read_stem, samples, score, slower, take
from check_pulse_phase import pulse_positions

FLAGS = V2+["--breath-tail"]


def prepare(args):
    base, folder = args
    source = (base/"song.ostf").read_bytes()
    assert source == (slower() if base.name.startswith("slow") else score())
    modes = take(source, folder, FLAGS, base.name.endswith("swap"), base/"new")
    assert modes == ["full", "full"]


def excitation(job, pcm, profile):
    air = []
    release = continuous._release_air

    def observe(amount, pressure, noise):
        sample = release(amount, pressure, noise)
        air.append(sample)
        return sample

    with patch.object(continuous, "_release_air", observe):
        phases = pulse_positions(job, pcm, profile)
    # Two internal rests. The final note has no following rest.
    assert len(air) == 2*2880
    return phases, air


def measure(base, folder):
    slow = base.name.startswith("slow")
    profiles = ("extended", "compact")
    if base.name.endswith("swap"):
        profiles = profiles[::-1]
    for voice, profile in enumerate(profiles):
        old, raw, _ = previous(base/"new", voice)
        job, pcm, _ = previous(folder, voice)
        assert job["capabilities"]["breathTail"] and job["requestId"] != old["requestId"]
        assert all(old[k] == job[k] for k in ("pcm", "notes", "phonemes", "tempos", "pitchCurves"))
        dry, wet = samples(raw), samples(pcm)
        outside = list(wet)
        origin = job["pcm"]["startFrame"]
        for i in (13, 27):
            p = job["phonemes"][i]
            a, b = [p[k]-origin for k in ("startFrame", "endFrame")]
            resume = job["phonemes"][i+1]["startFrame"]-origin
            assert resume > b and not any(wet[b-1:resume])
            if b-a <= 21600:
                assert dry[a:b] == wet[a:b]
                continue
            drops = [db(x[b-960:b-480])-db(x[b-480:b]) for x in (dry, wet)]
            print(base.name, voice, p["symbol"], [round(d, 2) for d in drops], flush=True)
            assert 0 < drops[1] < drops[0]
            if slow:
                assert drops[0]-drops[1] > 2
            outside[b-2880:b] = dry[b-2880:b]
        assert tuple(outside) == dry
        if slow:
            phases, air = excitation(old, raw, profile)
            shaped, breath = excitation(job, pcm, profile)
            assert phases == shaped
            for end in (2880, 5760):
                assert air[end-2880:end-864] == breath[end-2880:end-864]
                assert sum(v*v for v in breath[end-480:end]) > sum(v*v for v in air[end-480:end])
    if slow:
        for name, wav in (("lead", "0.wav"), ("lower", "1.wav"), ("duet", "mix.wav")):
            pair = [read_stem(path/wav) for path in (base/"new", folder)]
            target = folder/(name+".wav")
            compare(target, pair)
            ab = read_stem(target)
            n = len(pair[0])
            assert abs(db(ab[:n])-db(ab[-n:])) < .001


def edit(root):
    data = json.loads(slower())
    data["tracks"][0]["clips"][0]["notes"][13]["pitch"] += 2
    source = encode(data)
    modes = take(source, root/"partial", FLAGS, False, root/"slow")
    assert modes == ["partial", "reused"]
    take(source, root/"fresh", FLAGS, False)
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()
    assert (root/"partial/mix.wav").read_bytes() != (root/"slow/mix.wav").read_bytes()


def check(base, root):
    root.mkdir(parents=True, exist_ok=False)
    cases = [(base/name, root/name) for name in ("lead", "swap", "slow", "slow-swap")]
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, cases))
        list(pool.map(measure_pair, cases))
    edit(root)


def measure_pair(args):
    measure(*args)


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
