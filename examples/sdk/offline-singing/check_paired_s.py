"""Compare paired sibilants with independent spectral probes and absolute clocks."""
import json
from pathlib import Path
import struct
import sys

from check_duet_si import bands,delta
from connected_si import read,rms
from paired_mix import overlaps,pair,previous_by_voice,reduce_pair


def controls():
    def job(*gates):
        return dict(phonemes=[dict(startFrame=a,endFrame=b,alphabet="ipa",symbol="s") for a,b in gates])
    a,b=job((0,10),(20,30)),job((5,25),(25,29),(30,40))
    expected=[(5,10),(20,25),(25,29)]
    assert list(overlaps(a,b))==list(overlaps(b,a))==expected
    for field,value in (("namespace","custom"),("alphabet","other"),("symbol","ʃ")):
        c=job((0,30))
        c["phonemes"][0][field]=value
        assert not list(overlaps(a,c))
    tone=[6000,-6000]*960
    for other in ([0]*1920,[-v for v in tone]):
        z=[(u+v)//2 for u,v in zip(tone,other)]
        original=z.copy()
        assert reduce_pair(tone,other,z)==0 and z==original
    z=tone[:576]
    assert reduce_pair(z,z,z)==0 and z==tone[:576]


def check(root,*,local=False):
    controls()
    takes={label:{s:previous_by_voice(root/s/label) for s in ("compact","extended")}
           for label in ("edit","full")}
    expected=[(39600,42120),(69840,72000),(97200,100800),(168300,170100)]
    for lead in takes["edit"]:
        for lower in takes["edit"]:
            a=takes["edit"][lead]["voice.lead"]
            b=takes["edit"][lower]["voice.lower"]
            info,x,y=pair(a,b,local=local)
            assert (info,x,y)==pair(takes["full"][lead]["voice.lead"],takes["full"][lower]["voice.lower"],local=local)
            assert info["pcm"]["startFrame"]==28800 and len(x)==len(y)==162480
            assert [s["frameCount"] for s in info["stems"]]==[162480,157980]
            events=info["sibilantOverlaps"]
            assert [(p["startFrame"],p["endFrame"]) for p in events]==expected
            dest=root/("local" if local else "paired")/(lead+"-"+lower)
            assert json.loads((dest/"placement.json").read_bytes())==info
            assert read(dest/"mix.wav")==y
            for label,data in (("before",x),("after",y)):
                saved=read(dest/(label+".wav"))
                gain=2048/rms(data)
                assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
            last=0
            results=[]
            for left,right in expected:
                i,j=left-28800,right-28800
                assert x[last:i+9]==y[last:i+9] and x[i:j]!=y[i:j]
                last=j-9
                for offset in (-240,0,240):
                    t=(i+j)//2-480+offset
                    u,v=[bands(struct.unpack_from("<960h",k[1],2*t),0) for k in (a,b)]
                    ref=max(sum(u[4:]),sum(v[4:]))
                    f,g=bands(x,t),bands(y,t)
                    before,after=[delta(4*sum(z[4:]),ref) for z in (f,g)]
                    change=delta(sum(g[:3]),sum(f[:3]))
                    assert after<before and abs(change)<.5
                    results.append((before,after,change))
            assert x[last:]==y[last:]
            print(lead,lower,[(round(min(z),3),round(max(z),3)) for z in zip(*results)],flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]))
