"""Check terminal samples, pitch continuity, rests and whole-phrase A/B renders."""
import hashlib
import json
import math
from pathlib import Path
import struct
import sys

from blue_morning import compare, previous_by_voice, rms, soften, song
from connected_si import read


def period(wave, midi):
    # Normalized correlation near the score period, with parabolic interpolation.
    expected = 48000/(440*2**((midi-69)/12))
    def corr(lag):
        a,b = wave[:-lag],wave[lag:]
        return sum(x*y for x,y in zip(a,b))/math.sqrt(sum(x*x for x in a)*sum(y*y for y in b))
    k = max(range(round(.9*expected), round(1.1*expected)+1), key=corr)
    l,m,r = corr(k-1),corr(k),corr(k+1)
    assert m > .8 and l < m > r
    return k+.5*(l-r)/(l-2*m+r)


def check(root):
    jumps, shifts, drops = [], [], []
    for label in ("original","reverse"):
        folder = root / label
        source = song()
        assert source == (folder/"paired.ostf").read_bytes()
        takes = previous_by_voice(folder/"full")
        assert takes == previous_by_voice(folder/"edit")
        reports = [json.loads((folder/"edit"/f"{i}.report.json").read_bytes()) for i in (0,1)]
        assert [r["mode"] for r in reports] == ["reused","partial"]
        assert reports[1]["resumedAt"] == 172800
        changes, before, after = compare(takes)
        report = json.loads((folder/"release.json").read_bytes())
        assert report["sourceSha256"] == hashlib.sha256(source).hexdigest()
        assert (report["startFrame"],report["frameCount"]) == (28800,472080)
        assert report["changes"] == changes
        assert {j["phonemes"][10]["symbol"] for j,_,_ in takes.values()} == {"ɯ","u"}
        for key,(job,raw,_) in takes.items():
            assert len(job["notes"]) == 15
            assert [n["startFrame"] for n in job["notes"][::5]] == [28800,172800,338400]
            assert [c["points"][-1]["value"] for c in job["pitchCurves"]] == [-32]*3
            wet,rows = soften(job,raw)
            assert rows == changes[key] and len(rows) == 3
            x,y = (struct.unpack("<472080h",v) for v in (raw,wet))
            last = 0
            for i,row,end in zip((4,9,14),rows,(158400,320400,500400),strict=True):
                assert job["notes"][i]["endFrame"] == end
                a,b = end-28800-5760, end-28800
                stop = b+(480 if i == 14 else 0)
                assert row["startFrame"] == a+28800 and row["endFrame"] == stop+28800
                assert x[last:a+1] == y[last:a+1] and y[stop-1] == 0
                assert all(abs(v)<=abs(u) and u*v>=0 for u,v in zip(x[a:stop],y[a:stop]))
                if i != 14:
                    jumps.append(abs(x[b]-x[b-1]))
                    assert y[b-1] == y[b] == 0
                    assert not any(y[b:job["notes"][i+1]["startFrame"]-28800])
                midi = job["notes"][i]["midi"]
                px,py = [period(z[a:a+2880],midi) for z in (x,y)]
                shifts.append(abs(1200*math.log2(px/py)))
                drops.append(20*math.log10(rms(x[b-960:b])/rms(y[b-960:b])))
                last = stop
            assert x[last:] == y[last:]
        for a,b in ((0,123840),(129600,285840),(291600,465840)):
            assert before[a:b] == after[a:b]
        parts = []
        for name,mix in (("plain",before),("soft",after)):
            gain = report["gains"][name]
            audio = read(folder/(name+".wav"))
            assert gain == 2048/rms(mix) and abs(rms(audio)-2048)<.1
            assert audio == [round(v*gain) for v in mix]
            parts.append(audio)
        assert read(folder/"compare.wav") == parts[0]+[0]*24000+parts[1]
        assert all(after[b-1] == after[b] == 0 for b in (129600,291600))
        assert not any(after[129600:144000]) and not any(after[291600:309600])
        print(label, "mix jumps", [abs(before[b]-before[b-1]) for b in (129600,291600)])
    print("stem jumps",jumps,"pitch delta cents",max(shifts),"last 20 ms dB",min(drops),max(drops))
    assert max(jumps)>0 and min(drops)>0 and max(shifts)<2


if __name__ == "__main__":
    check(Path(sys.argv[1]))
