"""Sustained line-final accents, PCM headroom, and dry-engine reuse."""
from concurrent.futures import ProcessPoolExecutor
import json
import math
from pathlib import Path
import struct
import sys

from accent_host import apply, envelope, sing
from check_phrase_level import ON, compare, db, encode, previous, read_stem, samples, score, slower
from check_phrase_v2 import COMPACT, EXTENDED


def marked(slow, edit=False):
    data = json.loads(slower() if slow else score())
    for v, track in enumerate(data["tracks"]):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        perf["techniques"] = []
        for i in (6, 13, 20):
            note = clip["notes"][i]
            strength = .4 if edit and v == 0 and i == 20 else 1.
            perf["techniques"].append(dict(id="accent."+note["id"], kind="accent",
                targetNoteId=note["id"], start=note["start"], duration=note["duration"], intensity=strength))
    return encode(data)


def prepare(args):
    root, label = args
    data = marked(label != "normal", label in ("edit", "fresh"))
    (root/f"{label}.ostf").write_bytes(data)
    reports = sing(data, root/label, COMPACT+ON, {"voice.lead": EXTENDED+ON},
                   root/"slow/dry" if label == "edit" else None)
    modes = [r["mode"] for r in reports]
    print(label, modes, flush=True)
    assert modes == (["reused", "reused"] if label == "edit" else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        for labels in (("normal", "slow"), ("edit", "fresh")):
            list(pool.map(prepare, [(root, label) for label in labels]))


def headroom():
    for length in (1440, 9120, 21359, 21360, 21361, 31440, 41519, 41520, 41521, 96000):
        guard, crest, weights = envelope(length)
        assert weights[0] == weights[-1] == 0 and weights[crest] == 1
        assert guard+len(weights) <= length-(12480 if length >= 21360 else 240)
    length = 48000
    guard, crest, weights = envelope(length)
    for peak in (32767, -32768, 31000, -31000):
        for index in (0, 1, crest//2, crest, len(weights)-2):
            x = [8000]*length
            x[guard+index] = peak
            row = dict(startFrame=0, endFrame=length, technique=dict(intensity=1))
            y = samples(apply(struct.pack(f"<{length}h", *x), 0, [row]))
            if index in (crest//2, crest):
                assert row["headroomLimited"]
                assert y[guard+index] == (32767 if peak > 0 else -32768)
            else:
                assert row["gainDb"] == 2.5 and not row["headroomLimited"]
                assert y[guard+index] == peak
            assert max(y) <= 32767 and min(y) >= -32768
    row["technique"]["intensity"] = 0.
    pcm = struct.pack(f"<{length}h", *x)
    assert apply(pcm, 0, [row]) == pcm and row["gainDb"] == 0.


def reference(x, start):
    # Previous 180 ms envelope, all test vowels at least 375 ms.
    a = start+240
    gain = min(2.5, max(0., 20*math.log10(32767/max(map(abs, x[a:a+8640])))))
    for i in range(8640):
        t = i/2160 if i <= 2160 else (8639-i)/6479
        x[a+i] = round(x[a+i]*10**(gain*t*t*(3-2*t)/20))


def shape(x, a, b):
    # 50 ms windows, 25 ms hop. Measure the largest drop between
    # neighbouring windows at entry and any later rise after 150 ms.
    levels = [db(x[i:i+2400]) for i in range(a, b-2399, 1200)]
    fall = max(p-q for p, q in zip(levels[:7], levels[1:8]))
    rise = max(max(levels[i:])-levels[i] for i in range(6, len(levels)))
    return fall, rise


def verify(root):
    for label in ("normal", "slow"):
        folder = root/label
        audit = json.loads((folder/"accents.json").read_bytes())
        for v, voice in enumerate(audit["voices"]):
            job, pcm, _ = previous(folder/"dry", v)
            dry = samples(pcm)
            before = list(dry)
            after = read_stem(folder/f"{v}.wav")
            cursor = 0
            for row in audit["accents"][voice]:
                origin = job["pcm"]["startFrame"]
                a, b = row["startFrame"]-origin, row["endFrame"]-origin
                assert row["gainDb"] == 2.5 and not row["headroomLimited"]
                assert dry[cursor:a+240] == after[cursor:a+240]
                cursor = row["gainEndFrame"]-origin
                if b-a >= 21360:
                    assert cursor <= b-12480
                reference(before, a)
                old, new = shape(before, a, b), shape(after, a, b)
                print(label, v, round((b-a)/48, 2), *(round(n, 3) for n in old+new), flush=True)
                if label == "slow":
                    assert new[0] < old[0] and new[1] < old[1]
                if b-a <= 21360:
                    assert tuple(before[a:b]) == after[a:b]
            assert dry[cursor:] == after[cursor:]
            target = folder/f"compare-{v}.wav"
            compare(target, (before, after))
            pair = read_stem(target)
            assert abs(db(pair[:len(dry)])-db(pair[-len(dry):])) < .001
    for name in ("0.wav", "1.wav", "mix.wav", "accents.json"):
        assert (root/"edit"/name).read_bytes() == (root/"fresh"/name).read_bytes()
    assert (root/"edit/1.wav").read_bytes() == (root/"slow/1.wav").read_bytes()
    assert (root/"edit/0.wav").read_bytes() != (root/"slow/0.wav").read_bytes()


if __name__ == "__main__":
    root = Path(sys.argv[1])
    headroom()
    generate(root)
    verify(root)
