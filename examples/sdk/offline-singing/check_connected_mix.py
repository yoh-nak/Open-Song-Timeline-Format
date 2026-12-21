"""Check the output files, independent stem choices and invalid pairings."""
import json
import math
import shutil
import tempfile
from pathlib import Path
import sys

from check_connected_si import drop,read,rms
from connected_mix import blend,combine,previous_by_voice


def sliding(x,a,w):
    # Include the full gain ramp plus margin. Move by 1 ms, independent of its edges.
    first=a-3840
    energy=[0]
    for value in x[first:a+960]:
        energy.append(energy[-1]+value*value)
    def power(i):
        return max(1,energy[i+w]-energy[i])
    return max(10*math.log10(power(i)/power(i+w)) for i in range(0,4801-2*w,48))


def reject(a,b):
    try:
        combine(a,b)
    except ValueError:
        return
    raise AssertionError("accepted incompatible pair")


def check(root):
    takes={label:{s:previous_by_voice(root/s/label) for s in ("compact","extended")}
           for label in ("edit","full","base")}
    a,b=(takes["edit"]["compact"][v] for v in ("voice.lead","voice.lower"))
    reject(a,takes["base"]["extended"]["voice.lower"])
    reject(b,a)
    reject(a,(dict(b[0],pcm=dict(b[0]["pcm"],startFrame=28801)),b[1],b[2]))
    reject(a,(b[0],b[1][:-2],b[2]))
    with tempfile.TemporaryDirectory() as tmp:
        copy=Path(tmp)/"edit"
        shutil.copytree(root/"compact/edit",copy)
        path=copy/"1.wav"
        data=bytearray(path.read_bytes())
        data[-1]^=1
        path.write_bytes(data)
        try:
            previous_by_voice(copy)
        except ValueError as error:
            assert "stale singing PCM" in str(error)
        else:
            raise AssertionError("stale WAV accepted")
    rows={w:[] for w in (240,480,720)}
    for lead in takes["edit"]:
        for lower in takes["edit"]:
            def pair(label):
                return combine(takes[label][lead]["voice.lead"],takes[label][lower]["voice.lower"])
            info,x,y=pair("edit")
            assert (info,x,y)==pair("full")
            assert info["pcm"]["startFrame"]==28800 and info["pcm"]["frameCount"]==len(y)==162480
            assert info["bodyFrameCount"]==162000
            dest=root/"balance"/(lead+"-"+lower)
            assert json.loads((dest/"placement.json").read_bytes())==info
            assert read(dest/"mix.wav")==y
            starts=[f-28800 for f in info["releaseEndFrames"]]
            assert starts==[10800,39600,68400,103500,139500]
            if lead==lower:
                assert x==read(root/lead/"edit/mix.wav")
                prior=read(root/lead/"dry/mix.wav")
                assert all(drop(y,i,480)<drop(prior,i,480) for i in starts)
            last=0
            for i in starts:
                assert x[last:i-2880]==y[last:i-2880] and x[i-1]==y[i-1]
                assert drop(y,i,480)<drop(x,i,480)
                for w in rows:
                    rows[w].append((sliding(x,i,w),sliding(y,i,w)))
                last=i
            assert x[last:]==y[last:]
            assert all(abs(v)<=abs(u) and abs(v)>=abs(u)*10**(-1.5/20)-.51 for u,v in zip(x,y))
            for label,data in (("before",x),("after",y)):
                audio=read(dest/(label+".wav"))
                gain=2048/rms(data)
                assert audio==[round(v*gain) for v in data] and abs(rms(audio)-2048)<.1
            print(lead,lower,[(round(drop(x,i,480),3),round(drop(y,i,480),3)) for i in starts])
    for w,pairs in rows.items():
        assert len(pairs)==20 and all(y<=x+.001 for x,y in pairs)
        if w==480:
            assert all(y<x for x,y in pairs)
        print(w//48,"ms",sum(y<x-.001 for x,y in pairs),[sum(g)/len(g) for g in zip(*pairs)])
    # Orthogonal, opposite and silent pairs have no positive local cross power.
    tone=[6000,-6000]*1440
    for other in ([0]*2880,[-v for v in tone],[4000]*2880):
        baseline=[(u+v)//2 for u,v in zip(tone,other)]
        assert blend(tone,other,[2880])==baseline


if __name__=="__main__":
    check(Path(sys.argv[1]))
