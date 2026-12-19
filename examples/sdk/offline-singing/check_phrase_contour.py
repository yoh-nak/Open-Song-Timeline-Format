"""Measure the optional breath contour against the same bilingual scores."""
import base64
from collections import defaultdict
import json
from pathlib import Path
from statistics import mean
import sys

from check_palatal_flow import compare, samples
from check_s_inflection import pitch_error
from check_stop_ending import suffix
from continuous import PROFILES, render
from first_hearing import PHRASES, command, encode, previous, run, score
from mixed_entries import mapping


def measure(job, a, b, rows):
    origin = job["pcm"]["startFrame"]
    assert origin == 21600 and len(a) == len(b) == 65280
    assert [t["bpm"] for t in job["tempos"]] == [120, 100]
    for k, (p, note) in enumerate(zip(job["phonemes"][1::2], job["notes"], strict=True)):
        s, e = p["startFrame"]-origin, p["endFrame"]-origin
        symbol = job["phonemes"][2*k]["symbol"]
        windows = [(symbol, s+240), ("center", (s+e)//2-720)]
        if k == len(job["notes"])-1:
            windows.append(("end", e-1728))
        for label, at in windows:
            rows[label].append(tuple(pitch_error(x, at, note["midi"]) for x in (a, b)))


def guards(job, pcm, states, old, profile):
    caps = job["capabilities"]
    for index in (1, 10, 13):
        resumed = render(suffix(job, states[index], index), caps, profile)
        offset = states[index]["frame"]-job["pcm"]["startFrame"]
        assert base64.b64decode(resumed["audio"]) == pcm[2*offset:]
        assert resumed["checkpoints"] == states[index:]
    # Supply a bend on every note, including the first onset and release.
    curves = [dict(targetNoteId=n["id"], interpolation="linear",
                   points=[dict(frame=n["startFrame"], value=-17),
                           dict(frame=n["endFrame"], value=23)]) for n in job["notes"]]
    bent = dict(job, pitchCurves=curves)
    a = render(dict(bent, capabilities=old), old, profile)
    b = render(bent, caps, profile)
    assert a["audio"] == b["audio"] and a["checkpoints"] == b["checkpoints"]
    assert base64.b64decode(b["audio"]) != pcm


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    rows = defaultdict(list)
    for name in ("compact", "extended"):
        cmd = command(name)
        old, _ = mapping(cmd)
        new, _ = mapping(cmd+["--phrase-contour"])
        assert old["engineId"] != new["engineId"] and old["timing"] == new["timing"]
        profile = PROFILES[name]
        for i in range(len(PHRASES)):
            assert (root/f"{i}.ostf").read_bytes() == score(i)
            job, pcm, states = previous(root/f"{i}-{name}", 0)
            assert job["capabilities"] == new and not job["pitchCurves"]
            before = render(dict(job, capabilities=old), old, profile)
            a, b = samples(base64.b64decode(before["audio"])), samples(pcm)
            measure(job, a, b, rows)
            compare(output/f"{name}-{i}.wav", (a, b))
            if i == 0:
                guards(job, pcm, states, old, profile)
            print(name, i, flush=True)
    for label, pairs in rows.items():
        x, y = zip(*pairs)
        print(ascii(label), len(pairs), round(mean(x), 2), round(mean(y), 2),
              round(min(y), 2), round(max(y), 2), flush=True)
        if label in ("k", "t", "p", "h"):
            assert 5 < mean(y)-mean(x) < 15
        elif label == "center":
            assert len(y) == 112 and max(map(abs, y)) < 1
        elif label == "end":
            assert len(y) == 16 and -26 < min(y) <= max(y) < -12
        else:
            assert abs(mean(y)-mean(x)) < 1
    (output/"cents.json").write_bytes(encode(dict(rows)))
    data = json.loads(score(0))
    data["tracks"][0]["clips"][0]["notes"][5]["pitch"] += 2
    cmd = command("extended")+["--phrase-contour"]
    edit, fresh = output/"edit", output/"fresh"
    reports = run(encode(data), edit, cmd, strict=True, mix=True, reuse=root/"0-extended")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    run(encode(data), fresh, cmd, strict=True, mix=True)
    for voice in (0, 1):
        assert previous(edit, voice) == previous(fresh, voice)
    assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
