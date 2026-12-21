"""Validate independent note ends, audible tails, rests and cross-cast placement."""
import json
from pathlib import Path
import sys

from check_connected_mix import read,sliding,rms
from connected_mix import blend,combine,previous_by_voice


def check(root):
    takes={label:{s:previous_by_voice(root/s/label) for s in ("compact","extended")}
           for label in ("edit","full")}
    for lead in takes["edit"]:
        for lower in takes["edit"]:
            a=takes["edit"][lead]["voice.lead"]
            b=takes["edit"][lower]["voice.lower"]
            for other,enabled in ((b,False),((b[0],b[1][:-2],b[2]),True),
                                  ((dict(b[0],pcm=dict(b[0]["pcm"],startFrame=28801)),b[1],b[2]),True)):
                try:
                    combine(a,other,voice_ends=enabled)
                except ValueError:
                    pass
                else:
                    raise AssertionError("accepted invalid placement")
            info,x,y=combine(a,b,voice_ends=True)
            assert (info,x,y)==combine(takes["full"][lead]["voice.lead"],
                                      takes["full"][lower]["voice.lower"],voice_ends=True)
            dest=root/"balance"/(lead+"-"+lower)
            assert read(dest/"mix.wav")==y and json.loads((dest/"placement.json").read_bytes())==info
            assert info["pcm"]["startFrame"]==28800 and len(y)==162480
            assert [(s["bodyFrameCount"],s["frameCount"]) for s in info["stems"]]==[(162000,162480),(138000,138480)]
            top=read(root/lead/"edit/0.wav")
            bottom=read(root/lower/"edit/1.wav")
            assert any(bottom[138000:]) and len(bottom)==138480
            assert x==[(v+(bottom[i] if i<len(bottom) else 0))//2 for i,v in enumerate(top)]
            if lead==lower:
                assert x==read(root/lead/"edit/mix.wav")
                assert json.loads((root/lead/"edit/mix.json").read_bytes())["format"]=="offline-mix/2"
            for start,stop in ((0,9600),(64800,74400),(90000,101250),(138480,162480)):
                assert not any(bottom[start:stop])
                assert y[start:stop]==[v//2 for v in top[start:stop]]
            assert x[138000:]==y[138000:]
            ends=[e-28800 for e in info["releaseEndFrames"]]
            assert ends==[10800,39600,68400,103500,139500]
            for label,data in (("before",x),("after",y)):
                saved=read(dest/(label+".wav"))
                gain=2048/rms(data)
                assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
            assert x!=y
            pairs=[(sliding(x,i,480),sliding(y,i,480)) for i in ends]
            assert all(v<=u+.001 for u,v in pairs)
            print(lead,lower,sum(v<u-.001 for u,v in pairs),[(round(u,3),round(v,3)) for u,v in pairs])
    # Split by one frame. Changing only the preceding phrase cannot alter the next.
    tone=[12000]*2880
    spans=[(0,1440),(1441,2880)]
    u=blend(tone,tone,[2880],spans)
    v=blend(tone,[-12000]*1440+tone[1440:],[2880],spans)
    assert u[1440:]==v[1440:] and u[1440]==12000 and u[:1440]!=v[:1440]


if __name__=="__main__":
    check(Path(sys.argv[1]))
