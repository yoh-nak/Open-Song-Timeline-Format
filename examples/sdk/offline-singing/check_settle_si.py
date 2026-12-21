"""Measure early period error and unchanged attack, sustained audio and clocks."""
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_approach import pitch
from connected_si import read
from settle_si import bridge,compare,expression,follow,previous_by_voice,rms,score,settle


def check(folder):
    source=(folder/"paired.ostf").read_bytes()
    assert source==score()
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    assert edit==full
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    events,x,y=compare(edit,source)
    assert (events,x,y)==compare(full,source)
    assert x==read(folder/"monitor.wav") and y==read(folder/"entry.wav")
    audit=json.loads((folder/"entry.json").read_bytes())
    assert audit["voices"]==events and audit["startFrame"]==28800 and len(y)==162480
    last=0
    for left,right in audit["mixRanges"]:
        a,b=left-28800,right-28800
        assert last<=a<b<=len(y) and x[last:a]==y[last:a]
        assert x[a]!=y[a] and x[b-1]!=y[b-1]
        last=b
    assert x[last:]==y[last:]
    for label,data in (("prior",x),("settled",y)):
        saved=read(folder/(label+".wav"))
        gain=2048/rms(data)
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    probes=[]
    for key,(job,pcm,_) in edit.items():
        dry,_=bridge(job,pcm)
        wet,_,rows=expression(job,dry,source)
        raw,edges=follow(job,dry,wet,rows,adaptive=True)
        z,changes=settle(job,raw,edges)
        assert changes==events[key]
        last=0
        for e in edges:
            n=next(n for n in job["notes"] if n["id"]==e["noteId"])
            t=e["vowelFrame"]-28800
            midi=n["midi"]
            assert raw[last:t+73]==z[last:t+73]
            assert (raw[t:t+720]!=z[t:t+720])==(midi!=43)
            last=t+719
            gain=20*math.log10(rms(z[t:t+480])/rms(raw[t:t+480]))
            assert abs(gain)<.85
            for offset in (600,720,960):
                a,b=[abs(pitch(w,t+offset,midi)) for w in (raw,z)]
                probes.append((offset,a,b,gain))
        assert raw[last:]==z[last:]
        curved=deepcopy(job)
        curved["pitchCurves"]=[dict(targetNoteId=e["noteId"]) for e in edges]
        assert settle(curved,raw,edges)==(raw,[])
        short=deepcopy(job)
        for phone in short["phonemes"]:
            if phone["symbol"]=="i":
                phone["endFrame"]=phone["startFrame"]+960
        assert settle(short,raw,edges)==(raw,[])
        silent=[0]*len(raw)
        assert settle(job,silent,edges)==(silent,[])
    return probes


if __name__=="__main__":
    data=[]
    for name in ("original","reverse"):
        data.extend(check(Path(sys.argv[1])/name))
    for offset in (600,720,960):
        rows=[row for row in data if row[0]==offset]
        assert len(rows)==20
        _,before,after,gain=zip(*rows)
        print(offset,max(before),max(after),round(sum(before)/20,3),round(sum(after)/20,3),
              sum(b>a for a,b in zip(before,after)),round(min(gain),3),round(max(gain),3))
        assert sum(after)<sum(before) and max(after)<{600:5.1,720:1.8,960:1.0}[offset]
