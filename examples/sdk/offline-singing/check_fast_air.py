"""Check aspiration and phrase levels under tempo changes on two bilingual scores."""
from concurrent.futures import ProcessPoolExecutor
import base64
import json
from pathlib import Path
from statistics import mean
import sys

from check_long_air import (PROFILES, command, compare, db, encode, previous, read_stem,
                            render, run, samples, score, suffix)

TEMPOS = ((160, 200), (200, 240), (240, 160))


def fast_score(i, tempos):
    data = json.loads(score(i))
    for change, bpm in zip(data["timeline"]["tempoChanges"], tempos, strict=True):
        change["bpm"] = bpm
    return encode(data)


def prepare(args):
    output, i, tempos, name = args
    path = output/f"{i}-{tempos[0]}-{name}"
    path.mkdir()
    data = fast_score(i, tempos)
    (path/"song.ostf").write_bytes(data)
    cmd = command(name)+["--phrase-contour"]
    run(data, path/"off", cmd, strict=True, mix=True)
    reports = run(data, path/"on", cmd+["--long-air-blend"], strict=True, mix=True, reuse=path/"off")
    assert [r["mode"] for r in reports] == ["full", "full"]
    print(path.name, flush=True)


def inputs(output):
    return [(output, i, tempos, name) for i in (2, 4) for tempos in TEMPOS
            for name in ("compact", "extended")]


def generate(output):
    output.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, inputs(output)))


def metrics(job, x, k):
    start = job["pcm"]["startFrame"]
    phones = job["phonemes"]
    edge = phones[k]["startFrame"]-start
    bins = [db(x[edge+t:edge+t+480]) for t in range(-480, 1440, 480)]
    vowels = [db(x[p["startFrame"]-start:p["endFrame"]-start]) for p in phones[1::2]]
    return dict(bins=bins, step=max(abs(b-a) for a, b in zip(bins, bins[1:])),
                vowels=vowels, spread=max(vowels)-min(vowels), phrase=db(x))


def measure(output):
    rows = []
    for _, i, tempos, name in inputs(output):
        path = output/f"{i}-{tempos[0]}-{name}"
        k = 1 if i == 2 else 7
        assert (path/"song.ostf").read_bytes() == fast_score(i, tempos)
        for voice in (0, 1):
            job, raw, states = previous(path/"off", voice)
            new, pcm, current = previous(path/"on", voice)
            assert job["pcm"] == new["pcm"] and len(raw) == len(pcm)
            assert job["phonemes"] == new["phonemes"] and states[:k+1] == current[:k+1]
            assert tuple(t["bpm"] for t in new["tempos"]) == tempos
            event = job["phonemes"][k]
            j = event["startFrame"]-job["pcm"]["startFrame"]
            assert raw[:2*j] == pcm[:2*j]
            n = event["endFrame"]-event["startFrame"]
            assert new["phonemes"][k-1]["symbol"] == "h"
            assert "-longair3" in new["capabilities"]["engineId"]
            part = suffix(new, current[k], k)
            reply = render(part, new["capabilities"], PROFILES[name])
            assert base64.b64decode(reply["audio"]) == pcm[2*j:]
            assert reply["checkpoints"] == current[k:]
            x, y = samples(raw), samples(pcm)
            assert max(map(abs, y)) < 32767
            a, b = metrics(job, x, k), metrics(new, y, k)
            assert abs(a["phrase"]-b["phrase"]) < .15
            assert abs(a["spread"]-b["spread"]) < .6
            rows.append(dict(score=i, tempos=tempos, profile=name, voice=voice, frames=n,
                             off=a, on=b, identical=raw == pcm))
            compare(path/f"voice-{voice}.wav", (x, y))
        compare(path/"duet.wav", [read_stem(path/key/"mix.wav") for key in ("off", "on")])
    (output/"metrics.json").write_bytes(encode(rows))
    for n in sorted({r["frames"] for r in rows}):
        group = [r for r in rows if r["frames"] == n]
        assert len(group) == 8 and mean(r["on"]["step"] for r in group) < mean(r["off"]["step"] for r in group)
        print(n, [mean(r[key]["step"] for r in group) for key in ("off", "on")],
              sum(r["on"]["step"] < r["off"]["step"] for r in group),
              sum(r["identical"] for r in group))
    for key in ("spread", "phrase"):
        print(key, max(abs(r["off"][key]-r["on"][key]) for r in rows))


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    generate(folder)
    measure(folder)
