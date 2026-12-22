"""Check both assignments, monitor support, raw PCM and checkpoint identity."""
from copy import deepcopy
import json
from pathlib import Path
import struct
import sys

from connected_si import read
from paired_s import paired
from swap_si import bridge,monitor,previous_by_voice,rms


def check(root,reverse):
    assert (root/"paired.ostf").read_bytes()==paired()
    base,edit,full=[previous_by_voice(root/k) for k in ("base","edit","full")]
    assert edit==full
    assert edit["voice.lead"][1]==base["voice.lead"][1]
    assert edit["voice.lower"][1]!=base["voice.lower"][1]
    lead,lower=[json.loads((root/f"edit/{i}.report.json").read_bytes()) for i in range(2)]
    assert (lead["mode"],lower["mode"],lower["resumedAt"])==("reused","partial",100800)
    compact,other=(lead,lower) if reverse else (lower,lead)
    assert compact["engineId"]=="formants-compact/1"
    assert other["engineId"]=="formants-extended-parallel-connected-s/1"
    assert [(p["language"],p["source"],p["requested"]) for p in compact["ipaDecisions"]
            if p["action"]!="native"]==[("ja","ɯ","u")]
    info,x,y=monitor(edit)
    assert info==json.loads((root/"bridges.json").read_bytes())
    assert x==read(root/"mix.wav") and y==read(root/"monitor.wav")
    assert info["pcm"]["startFrame"]==28800 and len(x)==len(y)==162480
    for name,data in (("direct",x),("joined",y)):
        saved=read(root/(name+".wav"))
        gain=2048/rms(data)
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    key=compact["voiceId"]
    edges=[43200,72000,100800,136800,172800] if reverse else [42120,73440,100800,141300,170100]
    assert info["bridges"]=={key:edges,other["voiceId"]:[]}
    j,pcm,_=edit[key]
    raw=struct.unpack(f"<{len(pcm)//2}h",pcm)
    joined,_=bridge(j,pcm)
    last=0
    levels=[]
    for edge in edges:
        t=edge-28800
        assert x[last:t-96]==y[last:t-96] and x[t-96:t+576]!=y[t-96:t+576]
        last=t+576
        a,b=[rms(z[t-24:t+24]) for z in (raw,joined)]
        c,d=[rms(z[t:t+240]) for z in (raw,joined)]
        assert b>a and .6*c<d<1.02*c
        levels.append((a,b,c,d))
    assert x[last:]==y[last:]
    for field,value in (("namespace","custom"),("alphabet","other"),("symbol","ʃ")):
        job=deepcopy(j)
        for p in job["phonemes"]:
            if p["symbol"]=="s":
                p[field]=value
        assert bridge(job,pcm)==(list(raw),[])
    print(key,[(round(min(z)),round(max(z))) for z in zip(*levels)])


if __name__=="__main__":
    for label in ("original","reverse"):
        check(Path(sys.argv[1])/label,label=="reverse")
