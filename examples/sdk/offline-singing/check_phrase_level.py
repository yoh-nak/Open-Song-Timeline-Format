"""Measure syllable dynamics across three bilingual lines and two tempo maps."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import sys

from check_nasal_bend import CORE, SHORT
from check_phrase_v2 import compare, db, encode, frame, previous, read_stem, samples, score, slower, take

BASE = CORE+SHORT
ON = BASE+["--phrase-level"]
CASES = ("lead", "swap", "slow", "slow-swap")


def prepare(args):
    root, case, label, flags = args
    folder = root/case
    source = slower() if case.startswith("slow") else score()
    folder.mkdir(exist_ok=True)
    (folder/"song.ostf").write_bytes(source)
    assert take(source, folder/label, flags, case.endswith("swap")) == ["full", "full"]


def generate(root, label, flags):
    root.mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, case, label, flags) for case in CASES]))


def verify(root):
    for case in CASES:
        folder = root/case
        data = json.loads((folder/"song.ostf").read_bytes())
        tempos = data["timeline"]["tempoChanges"]
        for v in (0, 1):
            old, raw, prior = previous(folder/"before", v)
            job, pcm, points = previous(folder/"after", v)
            assert prior == points and job["capabilities"]["phraseLevel"]
            assert all(old[k] == job[k] for k in ("notes", "units", "phonemes", "pitchCurves", "pcm"))
            x, y = samples(raw), samples(pcm)
            origin = job["pcm"]["startFrame"]
            assert len(x) == len(y) == frame(10560, tempos)-origin+480
            levels = [[], []]
            changed = 0
            cursor = 0
            for i, vowel in enumerate(job["phonemes"][1::2]):
                a, b = vowel["startFrame"]-origin, vowel["endFrame"]-origin
                assert a+origin == frame(vowel["start_tick"], tempos)
                assert b+origin == frame(vowel["end_tick"], tempos)
                # Includes preceding rests and consonants and both 8 ms guards.
                assert x[cursor:a+384] == y[cursor:a+384]
                cursor = b-384
                if i % 7 == 6:
                    assert x[a:b] == y[a:b]
                changed += x[a:b] != y[a:b]
                q = (b-a)//4
                for row, z in zip(levels, (x, y)):
                    row.append(db(z[a+q:b-q]))
            assert x[cursor:] == y[cursor:]
            spans = [max(row)-min(row) for row in levels]
            rise = [row[9]-row[7] for row in levels]
            print(case, v, changed, *(round(d, 2) for d in spans+rise), flush=True)
            assert 0 < changed < 18 and 2 < spans[1] < spans[0] and 0 < rise[1] < rise[0]
        for label, stem in (("lead", "0.wav"), ("lower", "1.wav"), ("duet", "mix.wav")):
            pair = [read_stem(folder/name/stem) for name in ("before", "after")]
            target = folder/f"{label}.wav"
            compare(target, pair)
            ab = read_stem(target)
            n = len(pair[0])
            assert len(ab) == 2*n+24000 and not any(ab[n:n+24000])
            assert abs(db(ab[:n])-db(ab[-n:])) < .001


def edit(root):
    data = json.loads(score())
    data["tracks"][0]["clips"][0]["notes"][16]["pitch"] -= 1
    source = encode(data)
    assert take(source, root/"partial", ON, False, root/"lead"/"after") == ["partial", "reused"]
    take(source, root/"fresh", ON, False)
    for v in (0, 1):
        assert previous(root/"partial", v) == previous(root/"fresh", v)
    mix = (root/"partial/mix.wav").read_bytes()
    assert mix == (root/"fresh/mix.wav").read_bytes() != (root/"lead/after/mix.wav").read_bytes()


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root, "before", BASE)
    generate(root, "after", ON)
    verify(root)
    edit(root)
