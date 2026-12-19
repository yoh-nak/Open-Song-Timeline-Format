"""Compare first-hearing leads with the preceding rendering recipe."""
import base64
from collections import defaultdict
import json
from pathlib import Path
from statistics import mean
import sys

from check_palatal_flow import compare, samples
from check_repeated_s import db
from check_s_inflection import pitch_error
from check_stop_ending import suffix
from continuous import PROFILES, render
from first_hearing import PHRASES, command, encode, previous, run, score
from mixed_entries import mapping


def step(x, edge):
    levels = [db(x[h:h+240]) for h in range(edge-480, edge+1440, 240)]
    return max(abs(a-b) for a, b in zip(levels, levels[1:]))


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    rows, errors = defaultdict(list), []
    added = {"--s-release", "--s-onset-level", "--air-onset-level", "--s-tract-bridge",
             "--s-rise-control"}
    for name in ("compact", "extended"):
        profile = PROFILES[name]
        old, _ = mapping([arg for arg in command(name) if arg not in added])
        for i in range(len(PHRASES)):
            assert (root/f"{i}.ostf").read_bytes() == score(i)
            job, pcm, states = previous(root/f"{i}-{name}", 0)
            caps = job["capabilities"]
            assert caps["airOnsetLevel"] and caps["engineId"] != old["engineId"]
            before = render(dict(job, capabilities=old), old, profile)
            assert before["checkpoints"] == states
            a, b = samples(base64.b64decode(before["audio"])), samples(pcm)
            origin = job["pcm"]["startFrame"]
            assert origin == 21600 and len(a) == len(b) == 65280
            cursor = 0
            for k, vowel in enumerate(job["phonemes"][1::2]):
                symbol = job["phonemes"][2*k]["symbol"]
                edge = vowel["startFrame"]-origin
                left = edge-288 if symbol == "s" else edge
                assert a[cursor:left+1] == b[cursor:left+1]
                assert max(map(abs, b[edge:edge+480])) <= max(map(abs, a[edge:edge+480]))
                cursor = edge+(960 if symbol == "s" else 288)
                rows[symbol].append((step(a, edge), step(b, edge)))
                mid = (edge+vowel["endFrame"]-origin)//2
                errors.append(abs(pitch_error(b, mid, job["notes"][k]["midi"])))
            assert a[cursor:] == b[cursor:]
            compare(output/f"{name}-{i}.wav", (a, b))
            if i in (1, 2):
                index = 9
                part = render(suffix(job, states[index], index), caps, profile)
                assert base64.b64decode(part["audio"]) == pcm[2*(states[index]["frame"]-origin):]
                assert part["checkpoints"] == states[index:]
    assert len(errors) == 112 and max(errors) < 1
    print("pitch", max(errors))
    for symbol, pairs in rows.items():
        x, y = map(mean, zip(*pairs))
        print(ascii(symbol), len(pairs), round(x, 2), round(y, 2),
              sum(a > b for a, b in pairs), sum(a < b for a, b in pairs))
        if symbol in ("s", "t"):
            assert y < x-2
    data = json.loads(score(1))
    data["tracks"][0]["clips"][0]["notes"][4]["pitch"] += 2
    edit, fresh = output/"edit", output/"fresh"
    reports = run(encode(data), edit, command("extended"), strict=True, mix=True,
                  reuse=root/"1-extended")
    assert [r["mode"] for r in reports] == ["partial", "reused"]
    run(encode(data), fresh, command("extended"), strict=True, mix=True)
    for voice in (0, 1):
        assert previous(edit, voice) == previous(fresh, voice)
    assert (edit/"mix.wav").read_bytes() == (fresh/"mix.wav").read_bytes()


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
