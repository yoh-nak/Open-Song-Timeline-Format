"""Repeated bare vowels should not replay the same aspiration after a rest."""
import base64
import json
import math
from pathlib import Path
import struct
import sys
import tempfile

from check_join import rms
from check_legato import matched
from check_melisma import pitch
from check_rest_dynamics import CARRY, phrase
from check_voice_choices import encode
from continuous import EXTENDED, _breath_onset, render
from negotiate import run
from reuse import previous

VARIED = CARRY + ["--breath-variation"]


def repeat(midi=66):
    score = json.loads(phrase(240))
    clip = score["tracks"][0]["clips"][0]
    performance = clip["vocalPerformances"][0]
    performance["pitchCurves"] = []
    for note, event in zip(clip["notes"][:3], performance["phonemeEvents"][:3], strict=True):
        note["pitch"] = 64
        event["duration"] = 720
    clip["notes"][3]["pitch"] = midi
    return encode(score)


def correlation(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))/(len(a)*rms(a)*rms(b))


def verify(root):
    def save(label, data, engine=VARIED, prior=None):
        return run(data, root / label, CARRY, routes={"voice.lead": engine}, strict=True,
                   mix=True, reuse=root / prior if prior else None)

    song = repeat()
    (root / "amai.ostf").write_bytes(song)
    save("fixed", song, CARRY)
    modes = save("varied", song, prior="fixed")
    assert [r["mode"] for r in modes] == ["full", "reused"]
    old, new = matched(root, ("fixed", "varied")).values()
    job, pcm, states = previous(root / "varied", 0)
    control = previous(root / "fixed", 0)[0]
    for key in ("sourceSha256", "units", "notes", "phonemes", "pitchCurves", "pcm", "tempos"):
        assert job[key] == control[key]
    assert previous(root / "fixed", 1)[1] == previous(root / "varied", 1)[1]
    events = job["phonemes"]
    starts = [e["startFrame"]-job["pcm"]["startFrame"] for e in events[:3]]
    assert starts == [0, 36000, 84000]
    a, b = starts[1:]
    assert old[a:a+2016] == old[b:b+2016]
    assert len({new[i:i+2016] for i in starts}) == 3
    metrics = {}
    for name, x in (("fixed", old), ("varied", new)):
        corr = correlation(x[a:a+240], x[b:b+240])
        levels = [20*math.log10(rms(x[i:i+480])/32768) for i in starts]
        hz = [pitch(x, i+4800) for i in starts]
        metrics[name] = dict(correlation=corr, dbfs=levels, hz=hz)
        print(name, metrics[name], flush=True)
        assert all(abs(p-329.63) < 1 for p in hz)
        assert max(levels)-min(levels) < 6
    assert abs(metrics["varied"]["correlation"]) < .8
    for index in (1, 2):
        split = starts[index]
        gap = events[index]["startFrame"]-events[index-1]["endFrame"]
        assert gap == 12000 and not any(new[split-gap:split])
        shape = dict(job["pcm"], startFrame=events[index]["startFrame"], frameCount=job["pcm"]["frameCount"]-split)
        suffix = dict(job, resume=states[index], pcm=shape, phonemes=events[index:])
        result = render(suffix, job["capabilities"], EXTENDED)
        assert base64.b64decode(result["audio"]) == pcm[2*split:]
        assert result["checkpoints"] == states[index:]
    for i in range(256):
        seed, level, crossover = _breath_onset("lead", str(i))
        assert seed != _breath_onset("lower", str(i))[0]
        assert abs(20*math.log10(level/.17)) <= 1.00001 and .72 <= crossover <= .84
    # A connected or dry entry must not depend on the second event's ID.
    for gap in (0, 960, 961, 2400, 4800):
        edge = events[1]["startFrame"]
        # Keep the vowel below the independent event-seeded vibrato threshold.
        phones = [dict(events[0], endFrame=edge-gap), dict(events[1], endFrame=edge+9600)]
        shape = dict(job["pcm"], frameCount=phones[1]["endFrame"]-job["pcm"]["startFrame"])
        local = dict(job, pcm=shape, phonemes=phones)
        first = render(local, job["capabilities"], EXTENDED)
        phones[1] = dict(phones[1], id="alternative")
        second = render(local, job["capabilities"], EXTENDED)
        if gap == 961:
            # One frame into the ramp, sub-LSB variation may cross a rounding boundary.
            def samples(reply):
                data = base64.b64decode(reply["audio"])
                return struct.unpack(f"<{len(data)//2}h", data)
            peak = max(abs(x-y) for x, y in zip(samples(first), samples(second), strict=True))
            print("first ramp frame", peak, flush=True)
            assert peak <= 1
        else:
            assert (first["audio"] == second["audio"]) == (gap <= 960)
    modes = save("partial", repeat(64), prior="varied")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", repeat(64))
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))
    print("Verified repeated entries, rests, two resumes, lower voice and partial mix")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
