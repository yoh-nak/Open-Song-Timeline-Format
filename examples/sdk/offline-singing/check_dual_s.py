"""Compare full and resumed PCM plus three spectral measurements on saved WAVs."""
import hashlib
import json
import math
from pathlib import Path
import sys

from connected_si import read
from dual_s import (band_level, cases, connected_mix, correct, mixes, previous_by_voice,
                    process, projection, relative, rms)


def upper(x):
    return 20*math.log10(rms(projection(x, 10000, 14000))/rms(x))


def check(root, dest):
    affected = []
    count = 0
    assert correct([0]*300, [0]*300, [0]*300) == ([0]*300, None)
    for folder, source, cast in cases(root):
        full = previous_by_voice(folder / "full")
        assert full == previous_by_voice(folder / "edit")
        reports = [json.loads((folder / "edit" / f"{i}.report.json").read_bytes()) for i in (0,1)]
        assert [r["mode"] for r in reports] == ["reused", "partial"]
        assert reports[1]["resumedAt"] == 100800
        job = full["voice.lead"][0]
        for db, spans, audio in mixes(full, source, connect=connected_mix):
            path = dest / folder.relative_to(root) / str(db)
            report = json.loads((path / "dual.json").read_bytes())
            details, clips = process(job, spans, audio)
            assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert report["rows"] == details and report["lowerDb"] == db
            assert (report["startFrame"], report["frameCount"]) == (28800, 162480)
            saved = {}
            for name, mix in clips.items():
                wav = read(path / (name+".wav"))
                gain = report["gains"][name]
                assert gain == 2048/rms(mix) and abs(rms(wav)-2048) < .1
                assert wav == [round(v*gain) for v in mix]
                if name != "dual":
                    assert wav == read(folder / str(db) / (name+".wav"))
                saved[name] = wav
            old, new = clips["band"], clips["dual"]
            last = 0
            for row in details:
                if not row["requiredDb"]:
                    continue
                count += 1
                a, b = row["startFrame"]-28800, row["endFrame"]-28800
                assert b-a == 300 and b in (112800, 117600)
                assert old[last:a+1] == new[last:a+1] and new[b-1] == old[b-1]
                last = b
                if not row["correction"]:
                    assert old[a:b] == new[a:b]
                    continue
                assert max(map(abs,new)) <= 32767
                assert abs(20*math.log10(rms(new[a:b])/rms(old[a:b]))) < .0005
                assert abs(20*math.log10(rms(new[a:b])/rms(clips["joined"][a:b]))-row["requiredDb"]) < .001
                parts = [saved[k][a:b] for k in ("joined","inside","band","dual")]
                for metric in (relative, band_level, upper):
                    ref, prior, before, after = map(metric, parts)
                    errors = [abs(k-ref) for k in (prior,before,after)]
                    print(folder.parts[-3:], row["phone"], metric.__name__, errors, flush=True)
                    if metric == relative:
                        assert errors[2] < errors[0] < errors[1]
                    if metric == band_level:
                        assert errors[2] < errors[1]
                    if metric == upper:
                        assert errors[2] < .2
                affected.append((folder.parts[-3:], db, row["phone"]))
            assert new[last:] == old[last:]
    assert count == 21 and len(affected) == 3
    print(count, affected)


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
