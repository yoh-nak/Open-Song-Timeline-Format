"""Measure a fixed-blend duet preview on real renders and guarded controls."""
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_mi_arrival import BALANCED, matched, previous, read_stem, score, take
from duet_preview import save
from unison_balance import band_levels, interference, sustain_level


def prepare(args):
    root, label = args
    modes = take(score(label == "fresh"), root/label, BALANCED, label.endswith("swap"))
    assert modes == ["full", "full"]


def generate(root):
    root.mkdir(parents=True)
    (root/"lines.ostf").write_bytes(score(False))
    (root/"edit.ostf").write_bytes(score(True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, label) for label in ("new", "new-swap", "fresh")]))
    modes = take(score(True), root/"partial", BALANCED, False, root/"new")
    assert modes == ["partial", "reused"]


def controls(jobs, x, y):
    for partner, expected in ((x, "unchanged"), ([-v for v in x], "insufficient-energy"),
                              ([0]*len(x), "insufficient-energy"),
                              ([-v//2 for v in x], "deep-cancellation")):
        out, report = sustain_level(x, partner, jobs)
        assert report["regions"] and all(r["mode"] == expected for r in report["regions"])
        assert all(z == (a+b)//2 for a, b, z in zip(x, partner, out))
    for field in ("namespace", "pitch", "frame", "curve"):
        pair = deepcopy(jobs)
        job = pair[1]
        event = job["phonemes"][-1]
        if field == "namespace":
            event["namespace"] = "private"
        elif field == "pitch":
            job["notes"][-1]["midi"] += 1
        elif field == "frame":
            event["startFrame"] += 1
        else:
            job["pitchCurves"].append(dict(targetNoteId=event["resolvedNoteId"], interpolation="linear",
                                           points=[dict(frame=event["startFrame"], value=0)]))
        out, report = sustain_level(x, y, pair)
        assert len(report["regions"]) == 2
        start = event["startFrame"]-job["pcm"]["startFrame"]-1
        assert all(z == (a+b)//2 for a, b, z in zip(x[start:], y[start:], out[start:]))


def verify(root, label):
    folder = root/label
    jobs = [previous(folder, i)[0] for i in (0, 1)]
    x, y = [read_stem(folder/f"{i}.wav") for i in (0, 1)]
    dry = read_stem(folder/"mix.wav")
    assert all(z == (a+b)//2 for a, b, z in zip(x, y, dry, strict=True))
    wet = save(folder, sustain_level=True)
    assert list(read_stem(folder/"sustain-level.wav")) == wet
    assert dry == read_stem(folder/"mix.wav")
    for i, stem in enumerate((x, y)):
        assert stem == read_stem(folder/f"{i}.wav")
    report = json.loads((folder/"sustain-level.json").read_bytes())
    assert report["requestIds"] == [j["requestId"] for j in jobs]
    assert report["pcm"] == dict(jobs[0]["pcm"], frameCount=len(x))
    regions = report["regions"]
    assert [r["mode"] for r in regions] == ["unchanged", "lift", "lift"]
    origin = report["pcm"]["startFrame"]
    cursor = 0
    for row in regions[1:]:
        a, b = row["startFrame"]-origin, row["endFrame"]-origin
        assert wet[cursor:a+960] == list(dry[cursor:a+960])
        cursor = b-960
        span = a+4800, b-4800
        old, new = [interference(x, y, span, output=z) for z in (dry, wet)]
        assert old["minimum"] < new["minimum"] < 0
        assert abs(old["spread"]-new["spread"]) < .01
        assert abs(old["deviation"]-new["deviation"]) < .01
        gain = row["gainDb"]
        assert 0 < gain <= 2
        bands = zip(band_levels(dry, span), band_levels(wet, span))
        assert all(abs(10*math.log10(after/before)-gain) < .02 for before, after in bands)
        print(label, row["symbol"], "minimum dB", round(old["minimum"], 3),
              round(new["minimum"], 3), "gain", round(gain, 3), flush=True)
    assert wet[cursor:] == list(dry[cursor:])
    assert max(map(abs, wet)) < 32767
    if label == "new":
        controls(jobs, x, y)
    if label.startswith("new"):
        name = "compact" if label.endswith("swap") else "extended"
        matched(root/f"{name}-duet.wav", [list(dry), wet])
        start = jobs[0]["phonemes"][25]["startFrame"]-origin
        matched(root/f"{name}-ending.wav", [list(dry[start:]), wet[start:]])
    return wet


if __name__ == "__main__":
    target = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(target)
    for label in ("new", "new-swap"):
        verify(target, label)
    assert verify(target, "partial") == verify(target, "fresh")
