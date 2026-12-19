"""Check phrase-final pitch and level on long bilingual duet vowels."""
import base64
from pathlib import Path
from statistics import mean
import json
import sys

from check_palatal_flow import compare, samples
from check_repeated_s import db
from check_s_inflection import pitch_error
from check_stop_ending import suffix
from continuous import PROFILES, render
from duet_preview import read_stem
from first_hearing import command, encode, previous, run, score

CASES = (0, 5, 7)


def held(index):
    data = json.loads(score(index))
    for track in data["tracks"]:
        clip = track["clips"][0]
        clip["duration"] += 1600
        clip["notes"][-1]["duration"] += 1600
        clip["vocalPerformances"][0]["phonemeEvents"][-1]["duration"] += 1600
    return encode(data)


def singer(name):
    return command(name)+["--phrase-contour", "--evolving-vibrato", "--vibrato-level"]


def prepare(root):
    root.mkdir(parents=True, exist_ok=False)
    for i in CASES:
        data = held(i)
        (root/f"{i}.ostf").write_bytes(data)
        for name in ("compact", "extended"):
            run(data, root/f"{i}-{name}", singer(name), strict=True, mix=True)
            reports = run(data, root/f"{i}-{name}-relax", singer(name)+["--held-release"],
                          strict=True, mix=True, reuse=root/f"{i}-{name}")
            assert [r["mode"] for r in reports] == ["full", "full"]
            print(i, name, flush=True)


def observations(x, midi):
    end = 112800
    pitch = [pitch_error(x, end-ms*48, midi) for ms in (236, 196, 156, 116, 76, 36)]
    levels = [db(x[j:j+2400]) for j in range(end-14400, end, 2400)]
    assert all(a > b for a, b in zip(levels, levels[1:]))
    return dict(pitch=pitch, levels=levels, rebound=max(0., max(pitch[-2:])-pitch[-3]))


def verify(root):
    rows = []
    for i in CASES:
        assert (root/f"{i}.ostf").read_bytes() == held(i)
        for name in ("compact", "extended"):
            old, new = root/f"{i}-{name}", root/f"{i}-{name}-relax"
            for voice in (0, 1):
                before, raw, prior = previous(old, voice)
                job, pcm, states = previous(new, voice)
                assert before["pcm"] == job["pcm"] and len(raw) == len(pcm) == 226560
                assert job["pcm"]["startFrame"] == 21600 and job["pcm"]["frameCount"] == 112800
                assert before["phonemes"] == job["phonemes"] and prior == states
                assert [t["bpm"] for t in job["tempos"]] == [120, 100]
                assert raw[:2*(112800-12000)] == pcm[:2*(112800-12000)] and raw != pcm
                x, y = samples(raw), samples(pcm)
                assert max(map(abs, y)) < 32767
                midi = job["notes"][-1]["midi"]
                a, b = [observations(v, midi) for v in (x, y)]
                assert a["rebound"] > 14 and b["rebound"] < 6
                assert max(abs(u-v) for u, v in zip(a["levels"], b["levels"])) < 1
                rows.append(dict(score=i, profile=name, voice=voice, before=a, after=b))
                compare(root/f"{i}-{name}-{voice}.wav", (x, y))
                part = suffix(job, states[13], 13)
                result = render(part, job["capabilities"], PROFILES[name])
                assert base64.b64decode(result["audio"]) == pcm[2*(76800-21600):]
                assert result["checkpoints"] == states[13:]
                if i == 0 and voice == 0:
                    note = job["notes"][-1]
                    curve = dict(targetNoteId=note["id"], interpolation="linear",
                                 points=[dict(frame=note["startFrame"], value=-10),
                                         dict(frame=note["endFrame"], value=15)])
                    for request in (dict(part, pitchCurves=[curve]),
                                    dict(part, phonemes=[dict(part["phonemes"][0], namespace="private")])):
                        replies = [render(request, j["capabilities"], PROFILES[name]) for j in (before, job)]
                        assert replies[0]["audio"] == replies[1]["audio"]
            compare(root/f"{i}-{name}-duet.wav", [read_stem(folder/"mix.wav") for folder in (old, new)])
            print(i, name, flush=True)
    print([mean(r[key]["rebound"] for r in rows) for key in ("before", "after")],
          max(abs(a-b) for r in rows for a, b in zip(r["before"]["levels"], r["after"]["levels"])), flush=True)
    (root/"measurements.json").write_bytes(encode(rows))
    data = json.loads(held(5))
    data["tracks"][0]["clips"][0]["notes"][-1]["pitch"] += 2
    cmd = singer("extended")+["--held-release"]
    edited, fresh = root/"edit", root/"fresh"
    reports = run(encode(data), edited, cmd, strict=True, mix=True, reuse=root/"5-extended-relax")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    run(encode(data), fresh, cmd, strict=True, mix=True)
    for voice in (0, 1):
        assert previous(edited, voice) == previous(fresh, voice)
    assert (edited/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    verify(destination)
