"""Check close-vowel register support and upper harmonics in a high duet."""
import base64
import json
import math
from pathlib import Path
import sys
import tempfile
import wave

from check_mixed_entries import frequency
from check_syllable_balance import probe
from check_join import rms
from check_palatal_flow import compare, samples
from check_phrase_air import command, flowers
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import encode


def harmonic(x, hz):
    # Hann-windowed projection of the stable vowel body.
    phase = math.tau*hz/48000
    window = [v*(1-math.cos(math.tau*i/2399)) for i, v in enumerate(x)]
    return math.hypot(sum(v*math.sin(phase*i) for i, v in enumerate(window)),
                      sum(v*math.cos(phase*i) for i, v in enumerate(window)))/len(x)


def sweep(old, job, profile, index):
    levels = [[], []]
    errors, upper, fundamental = [], [], []
    for pitch in (53, 63, *range(67, 79)):
        hz = 440*2**((pitch-69)/12)
        pair = [probe(req, profile, index, 24000, pitch, duration=7200) for req in (old, job)]
        if pitch <= 63:
            assert pair[0] == pair[1]
        for row, x in zip(levels, pair):
            row.append(rms(x[4320:6720]))
        if pitch >= 72:
            actual = frequency(pair[1], 4320, hz)
            errors.append(abs(1200*math.log2(actual/hz)))
            bodies = [x[4320:6720] for x in pair]
            for band, harmonics in ((fundamental, [1]), (upper, range(math.ceil(1800/hz), math.floor(4000/hz)+1))):
                a, b = [math.hypot(*(harmonic(x, n*hz) for n in harmonics)) for x in bodies]
                band.append(20*math.log10(b/a))
    spans = [20*math.log10(max(row)/min(row)) for row in levels]
    result = dict(spanDb=spans, worstCents=max(errors), minUpperDb=min(upper),
                  maxUpperDb=max(upper), minFundamentalDb=min(fundamental))
    print(index, result, flush=True)
    assert spans[1] < spans[0] and max(errors) < 10
    assert min(upper) > -2 and min(fundamental) > 0
    return result


def verify(root):
    score = json.loads(flowers())
    for track, pitches in zip(score["tracks"], ((69, 70, 74, 76, 75, 78), (62, 64, 72, 73, 72, 74)), strict=True):
        for i, note in enumerate(track["clips"][0]["notes"]):
            note["pitch"] = pitches[i//2]-2*(i%2)
    source = encode(score)
    (root / "flowers.ostf").write_bytes(source)

    def save(label, data=source, prior=None, balance=True):
        args = ["--jet-balance", "--syllable-balance"] + (["--close-support"] if balance else [])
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
        assert states[:9] == baseline[:9]
        x, y = samples(raw), samples(pcm)
        assert max(map(abs, y)) < 32767
        compare(root / (name+"-ab.wav"), (x, y))
        origin = job["pcm"]["startFrame"]
        metrics[name] = {}
        edge = job["phonemes"][8]["startFrame"]-origin
        assert x[:edge] == y[:edge] and x[edge:] != y[edge:]
        profile = PROFILES[name]
        for index in (8, 16):
            symbol = job["phonemes"][index+1]["symbol"]
            metrics[name][symbol] = sweep(old, job, profile, index)
            for k in (index+4, index+5, index+6):
                start = states[k]["frame"]
                offset = start-origin
                shape = dict(job["pcm"], startFrame=start, frameCount=job["pcm"]["frameCount"]-offset)
                part = dict(job, resume=states[k], pcm=shape, phonemes=job["phonemes"][k:])
                reply = render(part, job["capabilities"], profile)
                assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
                assert reply["checkpoints"] == states[k:]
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
    original, raw, _ = previous(root / "after", 0)
    _, updated, _ = previous(root / "partial", 0)
    at = original["phonemes"][20]["startFrame"]-original["pcm"]["startFrame"]
    assert raw[2*at:2*(at+2160)] != updated[2*at:2*(at+2160)]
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
