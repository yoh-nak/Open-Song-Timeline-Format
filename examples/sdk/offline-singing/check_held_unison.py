"""Measure long unison beats before the short rest in the bilingual bird duet."""
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_ei_bridge import BASE, PAIRS, encode, matched, previous, read_stem, samples, take, transpose
from check_front_i import db, pcm_cents
from check_phrase_v6 import bird
from duet_preview import save
from unison_balance import held_unison

CASES = [(0, False), (0, True)]+PAIRS


def prepare(args):
    root, k, swap, label = args
    path = root/f"{k}{'-swap' if swap else ''}"
    source = transpose(k, label != "new") if k else bird(False)
    flags = BASE+["--ei-bridge"] if k else ["--phrase-v6"]
    prior = path/"new" if label == "partial" else None
    modes = take(source, path/label, flags, swap, prior)
    assert modes == (["partial", "reused"] if prior else ["full", "full"])


def generate(root):
    root.mkdir(parents=True)
    for k in (0, 3, 4, 5):
        (root/f"bird-{k}.ostf").write_bytes(transpose(k) if k else bird(False))
    (root/"edit-5.ostf").write_bytes(transpose(5, True))
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, [(root, k, swap, "new") for k, swap in CASES]))
        list(pool.map(prepare, [(root, 5, False, label) for label in ("partial", "fresh")]))


def controls(jobs, x, y, b):
    for fault in ("pitch", "private", "curve", "silence", "null", "tail", "overlap"):
        pair = deepcopy(jobs)
        note = pair[1]["phonemes"][24]
        other = list(y)
        if fault == "pitch":
            next(n for n in pair[1]["notes"] if n["id"] == note["resolvedNoteId"])["midi"] += 1
        elif fault == "private":
            note["namespace"] = "private"
        elif fault == "curve":
            pair[1]["pitchCurves"].append(dict(targetNoteId=note["resolvedNoteId"]))
        elif fault == "silence":
            other = [0]*len(y)
        elif fault == "null":
            other = [-v for v in x]
        elif fault == "tail":
            other[b+12] = 1
        else:
            pair[1]["phonemes"][25]["startFrame"] = note["endFrame"]-1
        wet, _ = held_unison(x, other, pair)
        assert wet == [(l+r)//2 for l, r in zip(x, other, strict=True)], fault


def measure(args):
    root, k, swap = args
    folder = root/f"{k}{'-swap' if swap else ''}"/"new"
    jobs, stems = [], []
    for i in range(2):
        job, pcm, states = previous(folder, i)
        jobs.append(job)
        stems.append(samples(pcm))
        assert states[25]["frame"] == 277099
        assert job["phonemes"][24]["symbol"] == "i" and not job["unsupported"]
    x, y = stems
    dry = read_stem(folder/"mix.wav")
    assert list(dry) == [(l+r)//2 for l, r in zip(x, y, strict=True)]
    wet = save(folder, held_unison=True)
    assert list(read_stem(folder/"held-unison.wav")) == wet
    assert dry == read_stem(folder/"mix.wav")
    for i, stem in enumerate(stems):
        assert list(read_stem(folder/f"{i}.wav")) == list(stem)
    report = json.loads((folder/"held-unison.json").read_bytes())
    assert report["requestIds"] == [job["requestId"] for job in jobs]
    row, = report["regions"]
    assert row["symbol"] == "i" and row["midi"] == 62+k
    a, b = [row[t]-jobs[0]["pcm"]["startFrame"] for t in ("startFrame", "endFrame")]
    assert (a, b) == (196176, 251176)
    assert list(dry[:a+960]) == wet[:a+960] and list(dry[b:]) == wet[b:]
    assert not any(wet[b:b+1000]) and not wet[b-1]
    if k in (4, 5) or (not k and not swap):
        assert row["mode"] == "blend" and .25 <= row["leadWeight"] <= .75
        assert row["after"]["minimum"] > row["before"]["minimum"]+2
        assert row["afterBandDb"] < row["beforeBandDb"]
        assert row["after"]["deviation"] < row["before"]["deviation"]
    else:
        assert row["mode"] == "unchanged" and list(dry) == wet
    # Sample the vibrato every 20 ms from 300 ms until 80 ms before release.
    pitch = [pcm_cents(wet, i, 62+k) for i in range(a+14400, b-3840, 960)]
    lo, hi = min(p for p, _ in pitch), max(p for p, _ in pitch)
    assert -26 < lo < -10 and 10 < hi < 26 and min(c for _, c in pitch) > .98
    if k == 5 and not swap:
        controls(jobs, x, y, b)
    matched(folder.parent/"duet-ab.wav", [list(dry), wet])
    clips = []
    for mix in (dry, wet):
        clip = list(mix[a-4800:b+1000])
        for i in range(240):
            clip[i] = round(clip[i]*i/240)
        clips.append(clip)
    matched(folder.parent/"held-ab.wav", clips)
    tail = [db(wet[b-i*48:b-(i-5)*48]) for i in (20, 10, 5)]
    assert tail[2] < tail[1] < tail[0]
    print(k, swap, row["mode"], row["before"]["minimum"], row.get("after", {}).get("minimum"), flush=True)
    return dict(shift=k, swapped=swap, region=row, vibratoCents=[lo, hi], releaseDbfs=tail)


def verify(root):
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(measure, [(root, k, swap) for k, swap in CASES]))
    for v in (0, 1):
        assert previous(root/"5/partial", v) == previous(root/"5/fresh", v)
    assert save(root/"5/partial", held_unison=True) == save(root/"5/fresh", held_unison=True)
    assert (root/"5/new/held-unison.wav").read_bytes() != (root/"5/fresh/held-unison.wav").read_bytes()
    (root/"measurements.json").write_bytes(encode(rows))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    if "--verify" not in sys.argv:
        generate(root)
    verify(root)
