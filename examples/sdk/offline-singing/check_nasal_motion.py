"""Measure nasal releases in a changing harmony and an octave control."""
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_moon import command, encode, lead_choices, moon, take
from check_oral_opening import prepare, rise
from check_palatal_flow import compare
from duet_preview import _steps, nasal_motion, read_stem, save
from negotiate import run
from reuse import previous


def octave(root):
    source = moon()
    (root / "octave.ostf").write_bytes(source)
    flags = ["--oral-opening"]
    run(source, root / "octave", command("compact-wide", True)+flags,
        routes={"voice.lead": command("compact", True)+flags}, strict=True,
        mix=True, voice_choices={"voice.lead": lead_choices(source)})


def verify(root):
    results = {}
    for label in ("extended-new", "compact-new", "edit", "octave"):
        folder = root / label
        jobs = [previous(folder, i)[0] for i in range(2)]
        left, right, dry = (take(folder, part) for part in ("lead", "lower", "duet"))
        assert jobs[0]["pcm"]["startFrame"] == 21600 and len(dry) == 211680
        assert [t["bpm"] for t in jobs[0]["tempos"]] == [120, 100, 80]
        wet, changes = nasal_motion(left, right, jobs)
        assert wet == save(folder, smooth_nasals=True)
        assert tuple(wet) == read_stem(folder / "motion.wav")
        assert max(map(abs, wet)) < 32767
        rows = []
        cursor = 0
        for symbol, a, b in changes:
            assert tuple(wet[cursor:a+1]) == dry[cursor:a+1]
            cursor = b-1
            assert b-a == 1680
            steps = [[_steps(x[a:b], n) for x in (dry, wet)] for n in (240, 960)]
            assert steps[0][0]-steps[0][1] >= .2 and steps[1][1] <= steps[1][0]
            rises = [[rise(x, b, n) for x in (dry, wet)] for n in (240, 960)]
            assert all(y <= x for x, y in rises)
            rows.append(dict(symbol=symbol, end=b, steps=steps, rises=rises))
        assert tuple(wet[cursor:]) == dry[cursor:]
        results[label] = rows
        print(label, [row["end"] for row in rows])
        if label.endswith("-new"):
            at = 14400
            pitches = [job["notes"][2]["midi"] for job in jobs]
            assert pitches[0]-pitches[1] == 9
            for width in (240, 960):
                baseline = take(root / label.replace("-new", "-old"), "duet")
                assert rise(wet, at, width) < min(rise(x, at, width) for x in (baseline, dry))
            compare(root / (label+"-motion.wav"), [dry, wet])
            for change in (dict(symbol="m"), dict(namespace="private"), dict(startFrame=33601)):
                altered = deepcopy(jobs)
                altered[1]["phonemes"][4].update(change)
                skipped, _ = nasal_motion(left, right, altered)
                assert tuple(skipped[12000:14400]) == dry[12000:14400]
        elif label == "edit":
            assert tuple(wet[129120:132000]) == dry[129120:132000]
            assert wet == save(root / "fresh", smooth_nasals=True)
        else:
            assert all(x["midi"]-y["midi"] == 12 for x, y in zip(
                jobs[0]["notes"], jobs[1]["notes"], strict=True))
            assert changes and tuple(wet[12000:14400]) == dry[12000:14400]
        combined = save(folder, nasal_entries=True, stop_bursts=True, smooth_nasals=True)
        assert combined == nasal_motion(left, right, jobs, entries=True, stops=True)[0]
        if label == "edit":
            assert combined == save(root / "fresh", nasal_entries=True, stop_bursts=True,
                                    smooth_nasals=True)
        assert not nasal_motion(left, left, jobs)[1]
        assert not nasal_motion(left, [-v for v in left], jobs)[1]
    (root / "motion.json").write_bytes(encode(results))


if __name__ == "__main__":
    destination = Path(sys.argv[1])
    prepare(destination)
    octave(destination)
    verify(destination)
