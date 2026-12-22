"""Measure actual stem gains, continuity and full vs resumed monitor PCM."""
import json
import math
from pathlib import Path
import sys

from adaptive_si import score
from check_approach import pitch
from connected_si import read
from soft_si import bridge,compare,expression,follow,previous_by_voice,rms


def sweep():
    def probe(length,level,adaptive):
        s=dict(id="s",alphabet="ipa",symbol="s",startFrame=0,endFrame=length,
               resolvedNoteId="n",unit_id="u")
        v=dict(s,id="v",symbol="i",startFrame=length,endFrame=length+2400)
        job=dict(phonemes=[s,v],pcm=dict(startFrame=0))
        dry=[level]*length+[4000]*2400
        rows=[dict(eventId="v",noteId="n",gainDb=-8)]
        wet=dry[:length]+[round(4000*10**(-.4))]*2400
        z,_=follow(job,dry,wet,rows,adaptive=adaptive)
        return z[length//2]
    fixed=[probe(n,2000,False) for n in (1439,1440)]
    lengths=[probe(n,2000,True) for n in range(479,722)]
    levels=[probe(1440,k,True) for k in range(0,2001,4)]
    def step(z):
        return max(abs(a-b) for a,b in zip(z,z[1:]))
    assert lengths[:3]==[2000]*3 and levels[:40]==list(range(0,160,4))
    assert step(lengths)<=9 and step(levels)<=6
    assert probe(1439,2000,True)==probe(1440,2000,True)
    print("fixed threshold, adaptive frame step, adaptive level step",step(fixed),step(lengths),step(levels))


def check(folder):
    source=(folder/"paired.ostf").read_bytes()
    assert source==score()
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    assert edit==full
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    events,_,y=compare(edit,source,adaptive=True)
    assert y==compare(full,source,adaptive=True)[2]==read(folder/"monitor.wav")
    x=compare(edit,source)[2]
    audit=json.loads((folder/"levels.json").read_bytes())
    assert audit["voices"]==events and audit["startFrame"]==28800 and len(y)==162480
    last=0
    for left,right in audit["mixRanges"]:
        a,b=left-28800,right-28800
        assert last<=a<b<=len(y) and x[last:a]==y[last:a]
        assert x[a]!=y[a] and x[b-1]!=y[b-1]
        last=b
    assert x[last:]==y[last:]
    for label,data in (("fixed",x),("adaptive",y)):
        saved=read(folder/(label+".wav"))
        gain=2048/rms(data)
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    for key,(job,pcm,_) in edit.items():
        dry,_=bridge(job,pcm)
        wet,_,rows=expression(job,dry,source)
        z,edges=follow(job,dry,wet,rows,adaptive=True)
        assert len(edges)==5 and edges==events[key]
        levels=[]
        last=0
        for e in edges:
            a,b=e["consonantFrame"]-28800,e["vowelFrame"]-28800
            margin=min(480,(b-a)//4)
            assert z[last:e["startFrame"]-28800]==wet[last:e["startFrame"]-28800]
            last=b+480
            core=slice(a+margin,b-margin)
            gain=20*math.log10(rms(z[core])/rms(dry[core]))
            assert abs(gain-e["coreDb"])<.01
            levels.append(round(gain,3))
            n=next(n for n in job["notes"] if n["id"]==e["noteId"])
            t=(n["startFrame"]+n["endFrame"])//2-28800
            assert pitch(z,t,n["midi"])==pitch(wet,t,n["midi"])
        assert z[last:]==wet[last:]
        assert -2.5<levels[0]<-2 and -8.01<levels[3]<-7.99 and -5.6<levels[4]<-3
        print(folder.name,key,levels,flush=True)


if __name__=="__main__":
    sweep()
    for name in ("original","reverse"):
        check(Path(sys.argv[1])/name)
