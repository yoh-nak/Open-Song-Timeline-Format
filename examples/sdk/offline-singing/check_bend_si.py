"""Probe rising and falling /i/ entries at three centers with ±0.75 ms offsets."""
from copy import deepcopy
import json
from pathlib import Path
import sys

from bend_si import bent,compare,positions,previous_by_voice,rms,settle,track
from check_approach import pitch
from connected_si import read
from soft_si import bridge,expression,follow


def check(folder):
    source=(folder/"paired.ostf").read_bytes()
    assert source==bent()
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    assert edit==full
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    events,base,y=compare(edit,source,processor=track)
    assert (events,base,y)==compare(full,source,processor=track)
    x=compare(edit,source)[2]
    audit=json.loads((folder/"bends.json").read_bytes())
    assert audit["voices"]==events and audit["startFrame"]==28800
    assert read(folder/"bends.wav")==y and len(y)==162480
    for name,data in (("prior",x),("tracked",y)):
        gain=2048/rms(data)
        saved=read(folder/(name+".wav"))
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    probes=[]
    for key,(job,pcm,_) in edit.items():
        dry,_=bridge(job,pcm)
        wet,_,rows=expression(job,dry,source)
        raw,edges=follow(job,dry,wet,rows,adaptive=True)
        prior,_=settle(job,raw,edges)
        z,changes=track(job,raw,edges)
        assert changes==events[key] and len(job["pitchCurves"])==3
        last=0
        for curve in job["pitchCurves"]:
            n=next(n for n in job["notes"] if n["id"]==curve["targetNoteId"])
            a=n["startFrame"]-28800
            length=n["endFrame"]-n["startFrame"]
            midi=n["midi"]
            first,end=[p["value"] for p in curve["points"]]
            assert first==-end and abs(first)==60
            at=positions(n,curve)
            assert min(p-i for i,p in enumerate(at))>=672 and at[-1]<length-1
            assert (at[-1]-719-at[0])*first>0
            assert prior[last:a+73]==z[last:a+73] and prior[a:a+720]!=z[a:a+720]
            last=a+719
            assert .89<rms(z[a:a+480])/rms(prior[a:a+480])<1.11
            assert (pitch(z,a+length-720,midi)-pitch(z,a+720,midi))*first<0
            for center in (600,720,960):
                for shift in (-36,0,36):
                    t=center+shift
                    expected=first+(end-first)*t/length
                    errors=[abs(pitch(w,a+t,midi)-expected) for w in (prior,z)]
                    probes.append((center,shift,*errors))
            for field,value in (("unit","hz"),("interpolation","step"),("points",[])):
                assert not positions(n,dict(curve,**{field:value}))
        assert prior[last:]==z[last:]
        bad=deepcopy(job)
        for curve in bad["pitchCurves"]:
            curve["points"][0]["frame"]+=1
        assert track(bad,raw,edges)[0]==prior
    return probes


if __name__=="__main__":
    probes=[]
    for name in ("original","reverse"):
        probes.extend(check(Path(sys.argv[1])/name))
    for shift in (0,-36,36):
        for center in (600,720,960):
            rows=[(x,y) for t,s,x,y in probes if t==center and s==shift]
            x,y=zip(*rows)
            assert len(rows)==12
            print(shift,center,round(max(x),3),round(max(y),3),sum(b>a for a,b in rows))
    assert sum(r[3] for r in probes)<sum(r[2] for r in probes)
