"""Measure short /h/ pressure in context without changing the score or note gates."""
import base64
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
from statistics import mean
import sys
from unittest.mock import patch

import first_hearing

from check_fast_air import (PROFILES, command, compare, db, encode, fast_score, inputs,
                            previous, read_stem, render, run, samples, suffix)


def prepare(args):
    root, output, i, tempos, name = args
    key = f"{i}-{tempos[0]}-{name}"
    original = root/key
    data = (original/"song.ostf").read_bytes()
    assert data == fast_score(i, tempos)
    cmd = command(name)+["--phrase-contour", "--long-air-blend", "--brief-h"]
    reports = run(data, output/key, cmd, strict=True, mix=True, reuse=original/"on")
    assert [r["mode"] for r in reports] == ["full", "full"]
    print(key, flush=True)


def generate(root, output):
    output.mkdir(parents=True, exist_ok=False)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, *args) for args in inputs(output)]))

def metrics(job, x, k):
    start = job["pcm"]["startFrame"]
    phones = job["phonemes"]

    def segment(event):
        return x[event["startFrame"]-start:event["endFrame"]-start]

    air = segment(phones[k])
    vowels = [db(segment(v)) for v in phones[1::2]]
    vowel = segment(phones[k+1])
    return dict(air=db(air), early=db(air[240:480]), tail=db(air[-480:]),
                contrast=db(air)-vowels[k//2], entry=db(vowel[:480]), vowels=vowels,
                phrase=db(x), peak=max(map(abs, x)))


def measure(root, output):
    rows = []
    for _, i, tempos, name in inputs(output):
        key = f"{i}-{tempos[0]}-{name}"
        off, on = root/key/"on", output/key
        k = 0 if i == 2 else 6
        for voice in (0, 1):
            old, raw, earlier = previous(off, voice)
            job, pcm, states = previous(on, voice)
            assert old["pcm"] == job["pcm"] and old["phonemes"] == job["phonemes"]
            assert len(raw) == len(pcm) and raw != pcm
            event = job["phonemes"][k]
            assert event["symbol"] == "h" and job["capabilities"]["briefH"]
            j = event["startFrame"]-job["pcm"]["startFrame"]
            assert raw[:2*j] == pcm[:2*j] and earlier[:k+1] == states[:k+1]
            x, y = samples(raw), samples(pcm)
            part = suffix(job, states[k+1], k+1)
            reply = render(part, job["capabilities"], PROFILES[name])
            offset = event["endFrame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(reply["audio"]) == pcm[2*offset:]
            assert reply["checkpoints"] == states[k+1:]
            a, b = [metrics(job, v, k) for v in (x, y)]
            delta = {field: b[field]-a[field] for field in ("early", "air", "tail", "entry", "phrase")}
            delta["maxVowel"] = max(abs(u-v) for u, v in zip(a["vowels"], b["vowels"]))
            assert delta["early"] > 0 and delta["air"] > 0 and b["peak"] < 32767
            assert abs(delta["entry"]) < .1 and delta["maxVowel"] < .1
            rows.append(dict(key=key, voice=voice, frames=event["endFrame"]-event["startFrame"],
                             before=a, after=b, delta=delta))
            compare(on/f"compare-{voice}.wav", (x, y))
        compare(on/"compare-duet.wav", [read_stem(folder/"mix.wav") for folder in (off, on)])
    for frames in sorted({r["frames"] for r in rows}):
        group = [r for r in rows if r["frames"] == frames]
        print(frames, {key: round(mean(r["delta"][key] for r in group), 3) for key in delta})
    print("peaks", {key: round(max(abs(r["delta"][key]) for r in rows), 3) for key in delta})
    (output/"metrics.json").write_bytes(encode(rows))


def edit_check(output):
    phrases = first_hearing.PHRASES.copy()
    phrases[4] = ("ことのは", "ko to no ha", "mi ma pa", "mi ma pa")
    with patch.object(first_hearing, "PHRASES", phrases):
        original = fast_score(4, (160, 200))
    cmd = command("extended")+["--phrase-contour", "--long-air-blend", "--brief-h"]
    initial, partial, fresh = [output/key for key in ("initial", "partial", "fresh")]
    run(original, initial, cmd, strict=True, mix=True)
    data = json.loads(original)
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    edited = encode(data)
    reports = run(edited, partial, cmd, strict=True, mix=True, reuse=initial)
    print([r["mode"] for r in reports], flush=True)
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    run(edited, fresh, cmd, strict=True, mix=True)
    for voice in (0, 1):
        assert previous(partial, voice) == previous(fresh, voice)
    assert (partial/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()
    job, _, states = previous(fresh, 0)
    part = suffix(job, states[12], 12)
    h, vowel = part["phonemes"]
    assert h["symbol"] == "h"
    # Control probes alter the local render request, never the saved score.
    for frames, private in ((480, False), (2160, False), (2400, False), (1440, True)):
        # Move the handoff at a fixed checkpoint instead of moving the checkpoint.
        end = h["startFrame"]+frames
        request = dict(part, phonemes=[dict(h, endFrame=end, namespace="private" if private else None),
                                       dict(vowel, startFrame=end)])
        caps = job["capabilities"]
        replies = [render(request, config, PROFILES["extended"])
                   for config in (dict(caps, briefH=False), caps)]
        assert replies[0]["audio"] == replies[1]["audio"]


if __name__ == "__main__":
    root, output = map(Path, sys.argv[1:])
    generate(root, output)
    measure(root, output)
    edit_check(output)
