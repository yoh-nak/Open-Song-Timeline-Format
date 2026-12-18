"""Separate timeline-dependent turbulence levels from repeated word accents."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile
import wave

from check_breath_variation import correlation
from check_join import rms
from check_palatal_flow import compare, samples
from check_phrase_air import command, flowers, gap_levels
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import encode


def probe(job, profile, index, start, pitch, width=2880):
    c, v = job["phonemes"][index:index+2]
    edge = start+width
    note = dict(job["notes"][index//2], startFrame=edge, endFrame=edge+3120, midi=pitch)
    events = [dict(c, startFrame=start, endFrame=edge), dict(v, startFrame=edge, endFrame=edge+3120)]
    shape = dict(job["pcm"], startFrame=start, frameCount=width+3120)
    part = dict(job, notes=[note], phonemes=events, pcm=shape)
    result = render(part, job["capabilities"], profile)
    return samples(base64.b64decode(result["audio"]))


def sweep(old, job, profile, index):
    levels = [[], []]
    for n in range(12):
        start = 24000+n*13873
        pair = [probe(req, profile, index, start, 65) for req in (old, job)]
        assert pair[0][2879:] == pair[1][2879:]
        for row, x in zip(levels, pair):
            row.append(rms(x[:2160]))
        if n in (0, 6, 11):
            for pitch in (53, 72):
                shifted = probe(job, profile, index, start, pitch)
                assert shifted[:2880] == pair[1][:2880]
                assert shifted[2880:] != pair[1][2880:]
    for width in (480, 1440):
        assert probe(old, profile, index, 24000, 65, width) == probe(job, profile, index, 24000, 65, width)
    spans = [20*math.log10(max(row)/min(row)) for row in levels]
    assert spans[1] < spans[0] and spans[1] < 1
    return spans


def verify(root):
    source = flowers()
    (root / "flowers.ostf").write_bytes(source)

    def save(label, data=source, prior=None, balance=True):
        args = ["--jet-balance"] if balance else []
        return run(data, root / label, command("compact-wide", True)+args, strict=True, mix=True,
                   routes={"voice.lead": command("extended", True)+args}, reuse=root / prior if prior else None)

    save("before", balance=False)
    modes = save("after", prior="before")
    assert [r["mode"] for r in modes] == ["full", "full"]
    metrics = {}
    for i, name in enumerate(("extended", "compact-wide")):
        old, raw, baseline = previous(root / "before", i)
        job, pcm, states = previous(root / "after", i)
        for field in ("sourceSha256", "units", "notes", "phonemes", "pcm", "pitchCurves"):
            assert old[field] == job[field]
        assert states == baseline
        x, y = samples(raw), samples(pcm)
        assert max(map(abs, y)) < 32767
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        metrics[name] = {}
        cursor = 0
        for index in (0, 8, 16):
            first, echo = job["phonemes"][index:index+5:4]
            a, b = first["startFrame"]-origin, echo["startFrame"]-origin
            for at in (a, b):
                assert x[cursor:at+1] == y[cursor:at+1]
                cursor = at+2879
            profile = PROFILES[name]
            spans = sweep(old, job, profile, index)
            echoes = [20*math.log10(rms(z[b:b+2160])/rms(z[a:a+2160])) for z in (x, y)]
            assert abs(correlation(y[a:a+2160], y[b:b+2160])) < .5
            recovery = gap_levels(job, name, index+4)
            assert -3 < recovery < -1
            metrics[name][first["symbol"]] = dict(positionDb=spans, echoDb=echoes, shortRestDb=recovery)
            print(name, index, spans, echoes, recovery, flush=True)
            k = index+4
            start = states[k]["frame"]
            offset = start-origin
            shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
            part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
            reply = render(part, job["capabilities"], profile)
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k:]
        assert x[cursor:] == y[cursor:]
    mixes = []
    for label in ("before", "after"):
        with wave.open(str(root / label / "mix.wav"), "rb") as stream:
            assert stream.getparams()[:3] == (1, 2, 48000)
            mixes.append(samples(stream.readframes(stream.getnframes())))
    compare(root / "duet-ab.wav", mixes)
    edited = json.loads(source)
    edited["tracks"][0]["clips"][0]["notes"][10]["pitch"] += 2
    changed = encode(edited)
    modes = save("partial", changed, "after")
    assert [r["mode"] for r in modes] == ["partial", "reused"]
    save("fresh", changed)
    assert previous(root / "partial", 0) == previous(root / "fresh", 0)
    assert (root / "partial/mix.wav").read_bytes() == (root / "fresh/mix.wav").read_bytes()
    (root / "measurements.json").write_bytes(encode(metrics))


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        verify(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            verify(Path(folder))
