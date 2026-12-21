"""Measure /s/ balance, pitch and the complete post-mix footprint."""
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path
import sys

from check_approach import pitch
from connected_si import read
from soft_si import bridge,compare,expression,follow,phrase,previous_by_voice,rms


def db(x,y):
    return 20*math.log10(rms(x)/rms(y))


def check(folder):
    source=(folder/"paired.ostf").read_bytes()
    assert source==phrase()
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    assert edit==full
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    events,x,y=compare(edit,source)
    assert (events,x,y)==compare(full,source)
    audit=json.loads((folder/"dynamics.json").read_bytes())
    assert audit["sourceSha256"]==hashlib.sha256(source).hexdigest()
    assert audit["voices"]==events and audit["startFrame"]==28800
    assert audit["frameCount"]==len(y)==162480 and read(folder/"linked.wav")==y
    last=0
    for a,b in audit["mixRanges"]:
        i,j=a-28800,b-28800
        assert last<=i<j<=len(x) and x[last:i]==y[last:i]
        assert x[i]!=y[i] and x[j-1]!=y[j-1]
        last=j
    assert x[last:]==y[last:]
    assert 96720-432<=audit["mixRanges"][0][0]<96720
    for label,data in (("vowels",x),("syllables",y)):
        saved=read(folder/(label+".wav"))
        gain=2048/rms(data)
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    change=db(y[68880:71520],x[68880:71520])
    assert -5.5<change<-4.5
    print(folder.name,audit["mixRanges"],round(change,3),flush=True)
    for key,(job,pcm,_) in edit.items():
        dry,_=bridge(job,pcm)
        wet,_,rows=expression(job,dry,source)
        z,edges=follow(job,dry,wet,rows)
        assert len(edges)==2 and edges==events[key]
        assert (edges[0]["consonantFrame"],edges[0]["vowelFrame"])==(97200,100800)
        assert edges[0]["priorDb"]==-6 and edges[1]["priorDb"]==0
        last=0
        for e in edges:
            a,b=e["consonantFrame"]-28800,e["vowelFrame"]-28800
            assert wet[last:e["startFrame"]-28800]==z[last:e["startFrame"]-28800]
            last=b+480
            assert abs(db(z[a+480:b-480],dry[a+480:b-480])-e["coreDb"])<.01
            assert abs(db(z[b-48:b+48],dry[b-48:b+48])-.85*e["vowelDb"])<.2
            n=next(n for n in job["notes"] if n["id"]==e["noteId"])
            center=(n["startFrame"]+n["endFrame"])//2-28800
            assert pitch(z,center,n["midi"])==pitch(wet,center,n["midi"])
        assert z[last:]==wet[last:]
        for field,value in (("namespace","custom"),("symbol","ʃ"),("resolvedNoteId","other"),
                            ("unit_id","other"),("endFrame",100799),("startFrame",100000)):
            j=deepcopy(job)
            j["phonemes"][7][field]=value
            assert len(follow(j,dry,wet,rows)[1])==1


if __name__=="__main__":
    for label in ("original","reverse"):
        check(Path(sys.argv[1])/label)
