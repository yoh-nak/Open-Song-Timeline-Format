"""Check phrase contours, adjacent vowel levels and preserved release samples."""
import hashlib
import json
import math
from pathlib import Path
import struct
import sys

from check_blue_morning import period
from connected_si import read
from morning_arc import contour, previous_by_voice, render, rms, song


def delta(wave, t, gap=0):
    return abs(20*math.log10(rms(wave[t+gap:t+gap+1440])/rms(wave[t-gap-1440:t-gap])))


def check(root, dest):
    edges, bodies, pitch, contrast, bus = [], [], [], [], []
    for label in ("original","reverse"):
        folder, target = root/label, dest/label
        full = previous_by_voice(folder/"full")
        assert full == previous_by_voice(folder/"edit")
        reports = [json.loads((folder/"edit"/f"{i}.report.json").read_bytes()) for i in (0,1)]
        assert [r["mode"] for r in reports] == ["reused","partial"]
        assert reports[1]["resumedAt"] == 172800
        changes, mixes = render(full)
        info = json.loads((target/"arc.json").read_bytes())
        assert info["sourceSha256"] == hashlib.sha256(song()).hexdigest()
        assert (info["startFrame"],info["frameCount"]) == (28800,472080)
        assert info["voices"] == changes
        for key,(job,raw,_) in full.items():
            rows, files = contour(job, raw)
            assert rows == changes[key] and len(rows) == 15
            waves = [struct.unpack("<472080h", f) for f in files]
            x,y,z = waves
            last = 0
            gains = []
            for row,note in zip(rows,job["notes"],strict=True):
                a,b = row["startFrame"]-28800, row["endFrame"]-28800
                assert -4.5 <= row["gainDb"] <= 0
                assert x[last:a] == y[last:a] == z[last:a]
                assert all(max(abs(w),abs(v))<=abs(u) and u*w>=0
                           for u,v,w in zip(x[a:b],y[a:b],z[a:b],strict=True))
                if a == last and a:
                    edges.append([delta(w,a) for w in waves])
                    bodies.append([delta(w,a,3360) for w in waves])
                m = (a+b)//2
                px,pz = [period(w[m-1440:m+1440],note["midi"]) for w in (x,z)]
                pitch.append(abs(1200*math.log2(px/pz)))
                gains.append(20*math.log10(rms(z[m-1440:m+1440])/rms(y[m-1440:m+1440])))
                last = b
            assert x[last:] == y[last:] == z[last:]
            for i in (0,5,10):
                contrast.append(gains[i+2]-(gains[i]+gains[i+4])/2)
        for t in (21600,43200,72000,165600,187200,219600,246600,336600,363600,399600):
            bus.append([delta(mixes[k],t) for k in ("soft","level","arc")])
        for a,b in ((123840,144000),(285840,309600),(465840,472080)):
            assert mixes["soft"][a:b] == mixes["level"][a:b] == mixes["arc"][a:b]
        for name,mix in mixes.items():
            gain = info["gains"][name]
            audio = read(target/(name+".wav"))
            assert gain == 2048/rms(mix) and abs(rms(audio)-2048)<.1
            assert audio == [round(v*gain) for v in mix]
        assert read(target/"soft.wav") == read(folder/"soft.wav")
        assert read(target/"compare.wav") == read(folder/"soft.wav")+[0]*24000+read(target/"arc.wav")
    for name,values in (("edge",edges),("body",bodies),("mix",bus)):
        print(name,len(values),[(sum(col)/len(col),max(col)) for col in zip(*values)],
              "larger by >0.001 dB",sum(z>x+.001 for x,y,z in values))
    print("pitch",max(pitch),"contrast",min(contrast),max(contrast))
    assert all(z <= x+.001 for x,y,z in edges+bus)
    assert max(pitch) < .01
    assert len(edges)==40 and len(pitch)==60 and min(contrast)>0


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
