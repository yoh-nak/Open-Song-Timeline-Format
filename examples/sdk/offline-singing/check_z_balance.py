"""Compare register-dependent /z/ friction on the same bilingual score."""
import base64
import json
import sys
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from check_front_step import pair
from check_palatal_flow import compare, samples
from check_sibilant import band_share
from check_stop_ending import suffix
from check_upper_n import whole
from check_wind_fall import melody
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import connected_singer, encode, lead_choices, supported_lead


def score(target):
    song = json.loads(melody(target+14))
    clip = song["tracks"][0]["clips"][0]
    clip["notes"][17]["pitch"] = target
    left, z = clip["vocalPerformances"][0]["phonemeEvents"][-4:-2]
    left["duration"] += 36
    z["start"] += 36
    z["duration"] -= 36
    return encode(song)


def sweep(job, states, name):
    part = deepcopy(suffix(job, states[27], 27))
    part["phonemes"] = part["phonemes"][:3]
    left, z, right = part["phonemes"]
    right["endFrame"] = 199200
    part["pcm"]["frameCount"] = right["endFrame"]-part["pcm"]["startFrame"]
    left["endFrame"] = z["startFrame"] = z["endFrame"]-2304
    edge = z["startFrame"]-part["pcm"]["startFrame"]
    profile, caps = PROFILES[name], job["capabilities"]
    rows = []
    for target in range(54, 70):
        part["notes"][16]["midi"] = target+14
        part["notes"][17]["midi"] = target
        a, b = pair(part, caps, profile, "zBalance")
        assert a[:edge+288] == b[:edge+288] and a[edge+2304:] == b[edge+2304:]
        shares = [100*band_share(x[edge+672:edge+1632]) for x in (a, b)]
        vowels = [100*band_share(b[i:i+960]) for i in (edge-1440, edge+3264)]
        delta = whole(b, edge, edge+2304)-whole(a, edge, edge+2304)
        rows.append((*shares, max(vowels), abs(delta)))
    old, new, vowels, changes = zip(*rows)
    print(name, "4-12 kHz %", min(old), max(old), min(new), max(new),
          "vowel max", max(vowels), "range change dB", max(changes), flush=True)
    assert max(new)-min(new) < .8*(max(old)-min(old))
    assert min(new) > max(vowels) and max(changes) < .5
    left["endFrame"] = z["startFrame"] = z["endFrame"]-1440
    a, b = pair(part, caps, profile, "zBalance")
    assert a == b


def check(output, root):
    source = score(67)
    (output/"register.ostf").write_bytes(source)
    (output/"lead.json").write_bytes(lead_choices(source))
    prior = None
    for name in ("extended", "compact-wide", "compact"):
        cmd = supported_lead(name)+["--nasal-slide", "--nasal-curve", "--nasal-register",
                                    "--rounded-level", "--wide-z-slide", "--z-balance"]

        def save(data, label, reuse=None):
            return run(data, root/label, connected_singer("compact-wide"), routes={"voice.lead": cmd},
                       voice_choices={"voice.lead": lead_choices(data)}, strict=True, mix=True,
                       reuse=root/reuse if reuse else None)

        modes = save(source, name, prior)
        if prior:
            assert [m["mode"] for m in modes] == ["full", "reused"]
            assert previous(root/prior, 1)[1] == previous(root/name, 1)[1]
        prior = name
        job, pcm, states = previous(root/name, 0)
        caps = job["capabilities"]
        assert caps["zBalance"] and states[28]["frame"] == 194550
        origin = job["pcm"]["startFrame"]
        edge = 194550-origin
        control = render(job, dict(caps, zBalance=False), PROFILES[name])
        before, after = samples(base64.b64decode(control["audio"])), samples(pcm)
        assert len(before) == len(after) == 211680 and origin == 21600
        # The Japanese and French lines each contain one voiced fricative.
        cursor = 0
        intervals = [(p["startFrame"], p["endFrame"]) for p in job["phonemes"] if p["symbol"] == "z"]
        assert intervals == [(85920, 88800), (194550, 196800)]
        for start, end in intervals:
            lo, hi = start-origin, end-origin
            assert before[cursor:lo+288] == after[cursor:lo+288]
            assert before[lo:hi] != after[lo:hi]
            cursor = hi
        assert before[cursor:] == after[cursor:] and control["checkpoints"] == states
        print(name, "score", [100*band_share(x[edge+645:edge+1605]) for x in (before, after)], flush=True)
        compare(output/f"{name}.wav", (before, after))
        resumed = render(suffix(job, states[28], 28), caps, PROFILES[name])
        assert base64.b64decode(resumed["audio"]) == pcm[2*edge:]
        sweep(job, states, name)
        if name == "extended":
            modes = save(score(63), "edited", name)
            assert [m["mode"] for m in modes] == ["partial", "reused"]
            save(score(63), "fresh")
            assert (root/"edited/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()


if __name__ == "__main__":
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=False)
    with TemporaryDirectory() as temp:
        check(output, Path(temp))
