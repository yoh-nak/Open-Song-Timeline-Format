"""Compare /ha/ and /ho/ at four glottal phases from the same consonant boundary."""
import base64
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean
import sys

from check_long_air import PROFILES, compare, encode, levels, previous, render, samples, suffix


def trial(args):
    root, output, i, k, name, voice, q, vowel = args
    job, pcm, states = previous(root/f"{i}-{name}-on", voice)
    assert "-longair3" in job["capabilities"]["engineId"]
    part = suffix(job, states[k-1], k-1)
    if vowel:
        # Synthetic IPA probes only. Leave the source score and snapshots intact.
        part["phonemes"][1] = dict(part["phonemes"][1], symbol=vowel)
        target = part["phonemes"][1]["resolvedNoteId"]
        part["notes"] = [dict(note, midi=note["midi"]+(2 if voice else -2))
                         if note["id"] == target else note for note in part["notes"]]
    origin = part["pcm"]["startFrame"]
    j = job["phonemes"][k]["startFrame"]-origin
    caps = dict(job["capabilities"], pulsePhaseCycles=q/4)
    replies = [render(part, config, PROFILES[name])
               for config in (dict(caps, longAirBlend=False), caps)]
    raw, wet = [base64.b64decode(r["audio"]) for r in replies]
    if not q:
        offset = 2*(origin-job["pcm"]["startFrame"])
        assert wet == pcm[offset:]
        assert raw == previous(root/f"{i}-{name}-off", voice)[1][offset:]
    assert raw[:2*j] == wet[:2*j] and len(raw) == len(wet)
    x, y = samples(raw), samples(wet)
    a, b = levels(x, j), levels(y, j)
    assert max(map(abs, y)) < 32767 and abs(a["ref"]-b["ref"]) < .5
    if voice and not vowel:
        compare(output/f"{i}-{name}-q{q}.wav", (x, y))
    return dict(probe=vowel, score=i, profile=name, voice=voice, phase=q/4, off=a, on=b)


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    tasks = [(root, output, i, k, name, voice, q, None) for i, k in ((2, 1), (4, 7))
             for name in ("compact", "extended") for voice in (1, 0) for q in range(4)]
    extra = [(root, output, 4, 7, name, voice, q, vowel) for name in ("compact", "extended")
             for voice in (0, 1) for q in (.5, 2.5) for vowel in ("e", "u")]
    with ProcessPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(trial, tasks))
        probes = list(pool.map(trial, extra))
    assert len(rows) == 32
    assert mean(r["on"]["largest"] for r in rows) < mean(r["off"]["largest"] for r in rows)
    for voice in (0, 1):
        group = [r for r in rows if r["voice"] == voice]
        print(voice, [mean(r[key]["largest"] for r in group) for key in ("off", "on")],
              sum(r["on"]["largest"] < r["off"]["largest"] for r in group))
    print("extra", [mean(r[key]["largest"] for r in probes) for key in ("off", "on")],
          sum(r["on"]["largest"] < r["off"]["largest"] for r in probes))
    (output/"probes.json").write_bytes(encode(probes))
    (output/"phase.json").write_bytes(encode(rows))


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
