"""Validate the two populations separately, including exported s16 signals."""
import cmath
import hashlib
import json
import math
from pathlib import Path
import sys

from connected_si import read
from upper_s import (adjust, apply, band_level, cases, connected_mix, mixes,
                     previous_by_voice, prior_cases, relative, rms)


def high_db(part):
    # A 300-frame real signal at 48 kHz has 160 Hz bins.
    power = sum(abs(sum(x*cmath.exp(-2j*math.pi*i*k/300) for i,x in enumerate(part)))**2
                for k in range(63, 88))
    return 10*math.log10(2*power/(300*sum(x*x for x in part)))


def check(root, dest, inputs):
    changed = []
    measurements = []
    for folder, source, cast in inputs(root):
        takes = previous_by_voice(folder / "full")
        assert takes == previous_by_voice(folder / "edit")
        reports = [json.loads((folder / "edit" / f"{i}.report.json").read_bytes()) for i in (0,1)]
        assert [r["mode"] for r in reports] == ["reused", "partial"]
        assert reports[1]["resumedAt"] == 100800
        job = takes["voice.lead"][0]
        pitch, order = int(folder.parts[-3]), folder.parts[-2]
        for i, vowel, frame in zip((7,8,9), order, (136800,141600,146400), strict=True):
            note = job["notes"][i]
            assert note["midi"] == pitch-(2 if i == 8 else 0)
            s,v = [p for p in job["phonemes"] if p["resolvedNoteId"] == note["id"]]
            assert (s["symbol"],v["symbol"]) == ("s",vowel)
            assert s["endFrame"] == v["startFrame"] == note["startFrame"] == frame
            if i > 7:
                assert s["startFrame"] == frame-300
        for db, spans, audio in mixes(takes, source, connect=connected_mix):
            target = dest / folder.relative_to(root) / str(db)
            report = json.loads((target / "upper.json").read_bytes())
            rows, clips = apply(job, spans, audio)
            assert report["rows"] == json.loads(json.dumps(rows)) and report["lowerDb"] == db
            assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert (report["startFrame"],report["frameCount"]) == (28800,162480)
            saved = {}
            for name in ("joined","dual","upper"):
                gain = report["gains"][name]
                data = clips[name]
                wav = read(target / (name+".wav"))
                assert gain == 2048/rms(data) and abs(rms(wav)-2048) < .1
                assert wav == [round(v*gain) for v in data]
                saved[name] = wav
            before, after = clips["dual"], clips["upper"]
            assert max(map(abs,after)) <= 32767
            last = 0
            for row in rows:
                if not row["requiredDb"]:
                    continue
                a,b = row["startFrame"]-28800, row["endFrame"]-28800
                assert b-a == 300 and b in (112800,117600)
                assert before[last:a+1] == after[last:a+1] and before[b-1] == after[b-1]
                last = b
                results = []
                for fn in (band_level,relative,high_db):
                    x,y,z = [fn(saved[k][a:b]) for k in ("joined","dual","upper")]
                    results.extend([abs(y-x),abs(z-x)])
                measurements.append(results)
                if not row.get("upper"):
                    assert before[a:b] == after[a:b]
                    continue
                changed.append(results)
                assert abs(20*math.log10(rms(after[a:b])/rms(before[a:b]))) <= .0005
                ref,old,new = [row["upper"][k] for k in ("sourceDb","beforeDb","afterDb")]
                assert abs(new[2]-ref[2])+.01 <= abs(old[2]-ref[2])
                assert all(abs(new[i]-ref[i]) <= abs(old[i]-ref[i])+.005 for i in (0,1))
                assert abs(high_db(after[a:b])-new[2]) < 1e-8
                assert results[5] < results[4]
            assert before[last:] == after[last:]
        print(folder.parts[-3:],len(measurements),len(changed),flush=True)
    print("all",len(measurements),"changed",len(changed))
    assert measurements
    for i in (0,2,4):
        print(i, [(sum(v)/len(v),max(v)) for v in list(zip(*measurements))[i:i+2]],
              "worse",sum(row[i+1]>row[i] for row in measurements),
              "largest increase",max(row[i+1]-row[i] for row in measurements))


if __name__ == "__main__":
    for test in ([0]*300,[1]*299):
        assert adjust(test,test) == (test,None)
    check(Path(sys.argv[1]), Path(sys.argv[2]), cases)
    if len(sys.argv) == 5:
        check(Path(sys.argv[3]), Path(sys.argv[4]), prior_cases)
