"""Compare the previous host with mixed-duration support and full renders."""
import cmath
import hashlib
import json
import math
from pathlib import Path
import sys

from connected_si import read
from upper_s import adjust
from varied_s import apply, cases, connected_mix, mixes, previous_by_voice, rms


def upper_level(wave):
    n = len(wave)
    power = sum(abs(sum(x*cmath.exp(-2j*math.pi*k*i/n) for i,x in enumerate(wave)))**2
                for k in range(math.ceil(10000*n/48000), math.floor(14000*n/48000)+1))
    return 10*math.log10(2*power/(n*sum(x*x for x in wave)))


def check(root, dest):
    changed = {n: [] for n in (300,600,900,1200)}
    modified = 0
    for folder, source, cast in cases(root):
        full = previous_by_voice(folder / "full")
        assert full == previous_by_voice(folder / "edit")
        reports = [json.loads((folder / "edit" / f"{i}.report.json").read_bytes()) for i in (0,1)]
        assert [r["mode"] for r in reports] == ["reused","partial"]
        assert reports[1]["resumedAt"] == 100800
        job = full["voice.lead"][0]
        widths = [int(t)*75//2 for t in folder.parts[-2].split("-")]
        assert [n["startFrame"] for n in job["notes"][7:]] == [136800,141600,146400]
        assert [p["frame"] for p in job["pitchCurves"][-1]["points"][:3]] == [146400,147150,148500]
        for k, end, n in zip((12,14), (141600,146400), widths, strict=True):
            v,s,w = job["phonemes"][k-1:k+2]
            assert s["symbol"] == "s" and v["endFrame"] == s["startFrame"] == end-n
            assert s["endFrame"] == w["startFrame"] == end
        for db, spans, audio in mixes(full, source, connect=connected_mix):
            target = dest / folder.relative_to(root) / str(db)
            report = json.loads((target / "varied.json").read_bytes())
            rows, clips = apply(job, spans, audio)
            assert report["rows"] == json.loads(json.dumps(rows)) and report["lowerDb"] == db
            assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
            assert (report["startFrame"],report["frameCount"]) == (28800,162480)
            result = clips["upper"]
            assert max(map(abs,result)) <= 32767
            prior = clips["dual"].copy()
            last = 0
            for row in rows:
                a,b = row["startFrame"]-28800, row["endFrame"]-28800
                size = b-a
                assert size == widths[(112800,117600).index(b)]
                assert result[last:a+1] == prior[last:a+1] and result[b-1] == prior[b-1]
                last = b
                if not row.get("upper"):
                    assert result[a:b] == prior[a:b]
                    continue
                ref, x, y = [upper_level(clips[name][a:b]) for name in ("joined","dual","upper")]
                assert abs(y-ref)+.01 <= abs(x-ref)+1e-9
                assert abs(20*math.log10(rms(result[a:b])/rms(prior[a:b]))) <= .0005
                changed[size].append((abs(x-ref),abs(y-ref)))
                if size == 300:
                    prior[a:b] = result[a:b]
            assert result[last:] == prior[last:]
            modified += int(prior != result)
            reel = []
            for name, mix in (("previous",prior), ("upper",result)):
                gain = report["gains"][name]
                wav = read(target / (name+".wav"))
                assert gain == 2048/rms(mix) and abs(rms(wav)-2048) < .1
                assert wav == [round(v*gain) for v in mix]
                reel.append(wav)
            assert read(target / "compare.wav") == reel[0]+[0]*24000+reel[1]
        print(folder.parts[-2:],modified,flush=True)
    for n, changes in changed.items():
        print(n, len(changes), [(sum(x)/len(x), max(x)) for x in zip(*changes)])
    assert modified and all(changed.values())


if __name__ == "__main__":
    for n in (299,1201):
        data = [400]*n
        assert adjust(data,data) == (data,None)
    try:
        adjust([1]*300,[1]*301)
    except ValueError:
        pass
    else:
        raise AssertionError("accepted unequal lengths")
    check(Path(sys.argv[1]), Path(sys.argv[2]))
