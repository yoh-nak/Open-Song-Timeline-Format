"""Probe rising and falling /i/ entries at three centers with ±0.75 ms offsets."""
from copy import deepcopy
import math
from bend_si import cycle_sample,linear_sample
import json
from pathlib import Path

from turn_si import turns
from bend_si import compare,positions,previous_by_voice,rms,settle,track
from check_approach import pitch
from connected_si import read
from soft_si import bridge,expression,follow


def check_tones():
    for hz in (1000,4000,8000):
        def wave(t):
            return math.sin(2*math.pi*hz*t/48000)
        samples=[wave(i) for i in range(100)]
        probes=[i+k/16 for i in range(1,97) for k in range(1,16)]
        errors=[rms([fn(samples,0,t,len(samples))-wave(t) for t in probes])
                for fn in (linear_sample,cycle_sample)]
        print("unit sine RMS error",hz,*errors)
        assert errors[1]<errors[0]
    assert cycle_sample([99,0,1,2,3,99],1,2.5,4)==2.5
    assert cycle_sample([99,0,1,2,3,99],1,.5,4)==.5


def check(folder,early):
    source=(folder/"paired.ostf").read_bytes()
    assert source==turns(early=early)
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
    def linear(job,samples,events):
        return track(job,samples,events,sample=linear_sample)
    baseline=compare(edit,source,processor=linear)[2]
    assert baseline!=y
    for name,data in (("prior",x),("linear",baseline),("tracked",y)):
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
        assert changes==events[key] and len(job["pitchCurves"])==4
        last=0
        for curve in job["pitchCurves"]:
            n=next(n for n in job["notes"] if n["id"]==curve["targetNoteId"])
            a=n["startFrame"]-28800
            length=n["endFrame"]-n["startFrame"]
            midi=n["midi"]
            pts=curve["points"]
            sign=-pts[0]["value"]/70
            assert abs(sign)==1 and pts[1]["frame"]==n["startFrame"]+(600 if early else 1200)
            assert [p["value"] for p in pts]==[sign*v for v in ([-70,35,0,-90] if length<5000 else [-70,35,0,0,-90])]
            def target(t):
                frame=t+n["startFrame"]
                for p,q in zip(pts,pts[1:]):
                    if frame<=q["frame"]:
                        return p["value"]+(q["value"]-p["value"])*(frame-p["frame"])/(q["frame"]-p["frame"])
            for field,value in (("frame",pts[0]["frame"]),("frame",pts[2]["frame"]+1),
                                ("frame",1.5),("frame",None),("value",101),("value",float("nan"))):
                bad=deepcopy(curve)
                bad["points"][1][field]=value
                assert not positions(n,bad)
            at=positions(n,curve)
            assert min(p-i for i,p in enumerate(at))>=672 and at[-1]<length-1
            assert at[-1]>1200
            phase=[0.]
            for t in range(int(at[-1])+1):
                phase.append(phase[-1]+440*2**((midi-69)/12)*2**(target(t)/1200)/48000)
            cycles=round(phase[int(at[0]+.5)])
            for i,pos in enumerate(at):
                j=int(pos)
                actual=phase[j]+(phase[j+1]-phase[j])*(pos-j)
                assert abs(actual-phase[i]-cycles)<1e-9
            assert prior[last:a+73]==z[last:a+73] and prior[a:a+720]!=z[a:a+720]
            last=a+719
            assert .89<rms(z[a:a+480])/rms(prior[a:a+480])<1.11
            entry,peak,tail=[sign*pitch(z,a+t,midi) for t in (600,1200,length-600)]
            if early:
                assert entry>0 and peak>0 and tail<0
            else:
                assert entry<0<peak and tail<0
            if length>5000:
                assert abs(pitch(z,a+length//2,midi))<6
            for center in (600,720,960):
                for shift in (-36,0,36):
                    t=center+shift
                    expected=target(t)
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
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("--early",action="store_true")
    args=parser.parse_args()
    check_tones()
    probes=[]
    for name in ("original","reverse"):
        probes.extend(check(args.folder/name,args.early))
    for shift in (0,-36,36):
        for center in (600,720,960):
            rows=[(x,y) for t,s,x,y in probes if t==center and s==shift]
            x,y=zip(*rows)
            assert len(rows)==16
            print(shift,center,round(max(x),3),round(max(y),3),sum(b>a for a,b in rows))
    for i in (2,3):
        print(len(probes),max(r[i] for r in probes),sum(r[i] for r in probes)/len(probes))
    print("worse",sum(r[3]>r[2] for r in probes))
    assert sum(r[3] for r in probes)<sum(r[2] for r in probes)
