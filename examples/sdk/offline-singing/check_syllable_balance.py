"""Check breath-to-vowel contrast and resumes on either side of note-on."""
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
from check_phrase_air import command, flowers
from continuous import PROFILES, render
from negotiate import run
from reuse import previous
from wind_song import encode


def contrast(x, at):
    edge = at+2880
    return 20*math.log10(rms(x[at:at+2160])/rms(x[edge+1440:edge+3840]))


def probe(job, profile, index, start, pitch, width=2880, duration=5760):
    c, v = job["phonemes"][index:index+2]
    edge = start+width
    note = dict(job["notes"][index//2], startFrame=edge, endFrame=edge+duration, midi=pitch)
    events = [dict(c, startFrame=start, endFrame=edge), dict(v, startFrame=edge, endFrame=edge+duration)]
    shape = dict(job["pcm"], startFrame=start, frameCount=width+duration)
    part = dict(job, notes=[note], phonemes=events, pcm=shape)
    result = render(part, job["capabilities"], profile)
    return samples(base64.b64decode(result["audio"]))


def sweep(old, job, profile, index):
    levels = [[], []]
    for start in (24000, 51746, 176603):
        for pitch in (53, 65, 72):
            pair = [probe(req, profile, index, start, pitch) for req in (old, job)]
            assert pair[0][2879:] == pair[1][2879:]
            for row, x in zip(levels, pair):
                row.append(contrast(x, 0))
    for width, duration in ((1440, 5760), (4800, 5760), (2880, 3840)):
        assert (probe(old, profile, index, 24000, 65, width, duration)
                == probe(job, profile, index, 24000, 65, width, duration))
    spans = [max(row)-min(row) for row in levels]
    print("pitch and position", spans, flush=True)
    assert spans[1] < spans[0]
    return spans


def verify(root):
    source = flowers()
    (root / "flowers.ostf").write_bytes(source)

    def save(label, data=source, prior=None, balance=True):
        args = ["--jet-balance"] + (["--syllable-balance"] if balance else [])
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
            pairs = [[contrast(z, at) for at in (a, b)] for z in (x, y)]
            gaps = [abs(first_db-echo_db) for first_db, echo_db in pairs]
            print(name, index, gaps, flush=True)
            assert gaps[1] < gaps[0]
            assert abs(correlation(y[a:a+2160], y[b:b+2160])) < .5
            metrics[name][first["symbol"]] = dict(contrastDb=pairs, differenceDb=gaps,
                                                     sweepDb=sweep(old, job, profile, index))
            for k in (index+4, index+5):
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
