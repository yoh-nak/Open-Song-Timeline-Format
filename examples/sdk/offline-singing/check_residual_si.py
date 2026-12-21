"""Measure fundamental phase against score time, relative to the 25 ms center."""
import cmath
import json
import math
from pathlib import Path
import sys

from bend_si import compare,previous_by_voice,rms,track
from check_approach import pitch
from connected_si import read
from residual_si import reinforce
from soft_si import bridge,expression,follow
from residual_si import score_for


def residuals(pcm,n,curve):
    pts=curve["points"]
    phase=[0.]
    segment=0
    for i in range(2200):
        frame=n["startFrame"]+i
        if frame>=pts[-1]["frame"]:
            break
        while frame>=pts[segment+1]["frame"]:
            segment+=1
        p,q=pts[segment:segment+2]
        cents=p["value"]+(q["value"]-p["value"])*(frame-p["frame"])/(q["frame"]-p["frame"])
        phase.append(phase[-1]+440*2**((n["midi"]-69+cents/100)/12)/48000)
    def measured(t):
        # Integrate the fundamental with a Hann window spanning two local cycles.
        total=0j
        for i in range(max(0,t-300),min(len(phase)-1,t+300)):
            u=phase[i]-phase[t]
            if abs(u)<1:
                total+=pcm[i]*(1+math.cos(math.pi*u))*cmath.exp(-2j*math.pi*phase[i])*(phase[i+1]-phase[i])
        return total
    ref=measured(1200)
    return [math.degrees(cmath.phase(measured(i)*ref.conjugate())) for i in range(288,961,48)]


def calibration():
    n=dict(midi=69,startFrame=0)
    curve=dict(points=[dict(frame=0,value=0),dict(frame=2200,value=0)])
    for angle in (-30,0,30):
        wave=[math.sin(2*math.pi*i*440/48000+math.radians(angle if i<720 else 0))
              for i in range(2200)]
        values=residuals(wave,n,curve)
        assert abs(values[0]-angle)<.01 and abs(values[-1])<.01


def check(folder,source):
    assert (folder/"paired.ostf").read_bytes()==source
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    changes,_,mix=compare(edit,source,processor=reinforce)
    assert edit==full and (changes,_,mix)==compare(full,source,processor=reinforce)
    meta=json.loads((folder/"reinforced.json").read_bytes())
    assert meta["voices"]==changes and meta["startFrame"]==28800
    assert meta["sourceSha256"]==edit["voice.lead"][0]["sourceSha256"]
    assert meta["frameCount"]==len(mix)==162480 and meta["gain"]==2048/rms(mix)
    previous=compare(edit,source,processor=track)[2]
    assert previous!=mix
    for name,data in (("reinforced",mix),("tracked",previous)):
        gain=2048/rms(data)
        saved=read(folder/(name+".wav"))
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    rows=[]
    for key,(job,pcm,_) in edit.items():
        dry,_=bridge(job,pcm)
        wet,_,info=expression(job,dry,source)
        x,events=follow(job,dry,wet,info,adaptive=True)
        before=track(job,x,events)[0]
        after,audit=reinforce(job,x,events)
        assert audit==changes[key]
        last=0
        for curve in job["pitchCurves"]:
            n=next(n for n in job["notes"] if n["id"]==curve["targetNoteId"])
            a=n["startFrame"]-28800
            assert before[last:a+73]==after[last:a+73]
            last=a+719
            assert before[a:last]!=after[a:last]
            ratio=rms(after[a:a+480])/rms(x[a:a+480])
            assert .89<ratio<1.11
            phases=[residuals(w[a:a+2200],n,curve) for w in (before,after)]
            diffs=[]
            for t in (600,720,960):
                f=t+n["startFrame"]
                pts=curve["points"]
                p,q=next((p,q) for p,q in zip(pts,pts[1:]) if p["frame"]<=f<=q["frame"])
                cents=p["value"]+(q["value"]-p["value"])*(f-p["frame"])/(q["frame"]-p["frame"])
                diffs.append([abs(pitch(w,a+t,n["midi"])-cents) for w in (before,after)])
            rows.append((phases,ratio,diffs))
        assert before[last:]==after[last:]
    return rows


if __name__=="__main__":
    calibration()
    for kind in ("early","turns","middle"):
        rows=[]
        for label in ("original","reverse"):
            rows.extend(check(Path(sys.argv[1])/kind/label,score_for(kind)))
        assert len(rows)==16
        ratios=[r for _,r,_ in rows]
        print(kind,min(ratios),max(ratios))
        for i in (0,1):
            angles=[abs(v) for phases,_,_ in rows for v in phases[i]]
            errors=[d[i] for _,_,ds in rows for d in ds]
            print(len(angles),rms(angles),max(angles),sum(errors)/len(errors),max(errors))
        print("phase probes worse",sum(abs(b)>abs(a) for p,_,_ in rows for a,b in zip(*p)))
        print("notes worse",sum(rms(p[1])>rms(p[0]) for p,_,_ in rows))
        assert sum(rms(p[1]) for p,_,_ in rows)<sum(rms(p[0]) for p,_,_ in rows)
