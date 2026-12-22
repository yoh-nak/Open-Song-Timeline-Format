"""Check actual short gates, measured period, untouched PCM and resumed stems."""
from copy import deepcopy
import json
from pathlib import Path
import struct
import sys

from check_approach import pitch
from connected_si import read
from register_si import register_score
from swap_si import bridge,monitor,previous_by_voice,rms


def check(root):
    assert (root/"paired.ostf").read_bytes()==register_score()
    edit=previous_by_voice(root/"edit")
    assert edit==previous_by_voice(root/"full")
    reports=[json.loads((root/f"edit/{i}.report.json").read_bytes()) for i in range(2)]
    assert [r["mode"] for r in reports]==["reused","partial"]
    assert reports[1]["resumedAt"]==100800
    assert [r["engineId"] for r in reports]==(["formants-compact/1","formants-extended-parallel-connected-s/1"]
            if root.name=="reverse" else ["formants-extended-parallel-connected-s/1","formants-compact/1"])
    info,x,y=monitor(edit)
    assert info==json.loads((root/"bridges.json").read_bytes())
    assert x==read(root/"mix.wav") and y==read(root/"monitor.wav")
    assert info["pcm"]["startFrame"]==28800 and len(x)==len(y)==162480
    for name,data in (("direct",x),("joined",y)):
        gain=2048/rms(data)
        saved=read(root/(name+".wav"))
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    results=[]
    windows=[]
    for key,(j,pcm,_) in edit.items():
        raw=struct.unpack(f"<{len(pcm)//2}h",pcm)
        z,edges=bridge(j,pcm)
        windows.extend((t-28800-96,t-28800+576) for t in edges)
        for k,midi in enumerate((45,57,69,81)):
            s,v=j["phonemes"][3*k+1:3*k+3]
            assert s["endFrame"]==v["startFrame"]==edges[k]
            assert s["endFrame"]-s["startFrame"]==(600,720,840,900)[k]
            n=v["endFrame"]-v["startFrame"]
            assert n==(2400,2880,4200,4800)[k]
            t=v["startFrame"]-28800
            a,b=[rms(w[t-24:t+24]) for w in (raw,z)]
            assert a<b<rms(raw[t-480:t-96])
            u,w=[rms(data[t:t+n]) for data in (raw,z)]
            assert .96<w/u<1.01
            f,g=[pitch(data,t+n//2,midi) for data in (raw,z)]
            assert abs(f)<1 and f==g
            assert list(raw[t+576:t+n])==z[t+576:t+n]
            results.append((a,b,abs(g),w/u))
        # At 10 ms the earlier friction window is intentionally disabled.
        job=deepcopy(j)
        event=job["phonemes"][1]
        event["startFrame"]=event["endFrame"]-480
        assert event["endFrame"] not in bridge(job,pcm)[1]
        # Replace everything preceding the first consonant. No leakage into its tail.
        start=j["phonemes"][1]["startFrame"]-28800
        assert bridge(j,bytes(2*start)+pcm[2*start:])[0][start:]==z[start:]
    end=0
    for a,b in sorted(windows):
        assert x[end:a]==y[end:a] and x[a:b]!=y[a:b]
        end=max(end,b)
    assert x[end:]==y[end:]
    print(root.name,[(round(min(col),4),round(max(col),4)) for col in zip(*results)])


if __name__=="__main__":
    for name in ("original","reverse"):
        check(Path(sys.argv[1])/name)
