"""Verify routed PCM, restart clocks, approximation and 20 ms spectral windows."""
import json
from pathlib import Path
import struct
import sys

from check_duet_si import bands,delta
from connected_si import read
from paired_mix import pair,previous_by_voice,rms
from paired_s import paired


def check(root):
    assert (root/"paired.ostf").read_bytes()==paired()
    base,edit,full=[previous_by_voice(root/name) for name in ("base","edit","full")]
    a,b=edit["voice.lead"],edit["voice.lower"]
    assert base["voice.lead"][1]==a[1] and base["voice.lower"][1]!=b[1]
    for key in edit:
        assert edit[key]==full[key]
    lead,lower=[json.loads((root/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert (lead["engineId"],lead["mode"])==("formants-extended-parallel-connected-s/1","reused")
    assert (lower["engineId"],lower["mode"],lower["resumedAt"])==("formants-compact/1","partial",100800)
    changed=[p for p in lower["ipaDecisions"] if p["action"]!="native"]
    assert [(p["action"],p["language"],p["source"],p["requested"],p["startFrame"],p["endFrame"])
            for p in changed]==[("approximation","ja","ɯ","u",154800,166500)]
    info,x,y=pair(a,b,focused=True)
    _,raw,z=pair(a,b,local=True)
    assert raw==x and info==json.loads((root/"placement.json").read_bytes())
    assert info["sibilantDetector"]=="focus-4-10k-v1"
    assert info["pcm"]["startFrame"]==28800 and len(y)==162480
    assert [s["frameCount"] for s in info["stems"]]==[162480,157980]
    assert read(root/"mix.wav")==y
    for name,data in (("before",x),("previous",z),("after",y)):
        saved=read(root/(name+".wav"))
        scale=2048/rms(data)
        assert saved==[round(v*scale) for v in data] and abs(rms(saved)-2048)<.1
    spans=[(p["startFrame"],p["endFrame"]) for p in info["sibilantOverlaps"]]
    assert spans==[(39600,42120),(69840,72000),(97200,100800),(168300,170100)]
    last=0
    results=[]
    for left,right in spans:
        i,j=left-28800,right-28800
        assert x[last:i+17]==y[last:i+17] and y[i:j]!=x[i:j]
        last=j-17
        for offset in (-240,0,240):
            t=(i+j)//2-480+offset
            u,v=[sum(bands(struct.unpack_from("<960h",k[1],2*t),0)[4:]) for k in (a,b)]
            f,g,h=[bands(w,t) for w in (x,z,y)]
            before,previous,after=[delta(4*sum(w[4:]),max(u,v)) for w in (f,g,h)]
            low=delta(sum(h[:3]),sum(f[:3]))
            assert -.1<after<.6 and after<before and abs(low)<.03
            results.append((delta(v,u),before,previous,after,low))
    assert x[last:]==y[last:]
    assert max(abs(r[3]) for r in results)<max(abs(r[2]) for r in results)
    print("lower/lead, raw, previous, focused, low change (dB)")
    print([(round(min(z),3),round(max(z),3)) for z in zip(*results)])


if __name__=="__main__":
    check(Path(sys.argv[1]))
