"""Compare short, shifted and full entry RMS, pitch and fundamental phase."""
import json
from pathlib import Path
import sys

from bend_si import compare,previous_by_voice,rms
from check_approach import pitch
from check_residual_si import residuals
from connected_si import read
from envelope_si import balance,shape
from residual_si import reinforce,score_for
from soft_si import bridge,expression,follow


def check(folder,source):
    assert (folder/"paired.ostf").read_bytes()==source
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    changes,dry_mix,mix=compare(edit,source,processor=balance)
    assert edit==full and (changes,dry_mix,mix)==compare(full,source,processor=balance)
    meta=json.loads((folder/"balanced.json").read_bytes())
    assert meta["voices"]==changes and meta["startFrame"]==28800
    assert meta["sourceSha256"]==edit["voice.lead"][0]["sourceSha256"]
    assert meta["frameCount"]==len(mix)==162480 and meta["gain"]==2048/rms(mix)
    previous=compare(edit,source,processor=reinforce)[2]
    assert previous!=mix
    for name,data in (("balanced",mix),("reinforced",previous)):
        gain=2048/rms(data)
        saved=read(folder/(name+".wav"))
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    rows=[]
    for key,(job,pcm,_) in edit.items():
        dry,_=bridge(job,pcm)
        wet,_,info=expression(job,dry,source)
        x,events=follow(job,dry,wet,info,adaptive=True)
        before=reinforce(job,x,events)[0]
        after,audit=balance(job,x,events)
        assert audit==changes[key]
        last=0
        for curve in job["pitchCurves"]:
            n=next(n for n in job["notes"] if n["id"]==curve["targetNoteId"])
            a=n["startFrame"]-28800
            assert before[last:a+73]==after[last:a+73]
            last=a+719
            assert before[a:last]!=after[a:last]
            row=next(r for r in audit if r.get("curveId")==curve["id"])
            assert row["envelopeApplied"]
            assert row["entryRms"]==[rms(w[a:a+480]) for w in (x,before,after)]
            def ratios(i,size):
                start=a+i
                return [rms(w[start:start+size])/rms(x[start:start+size]) for w in (before,after)]
            windows=[ratios(i,240) for i in (0,240,480)]
            shifted=[ratios(i,240) for i in (120,360)]
            entry=ratios(0,480)
            assert abs(entry[1]-1)<.005 and all(abs(v-1)<.015 for _,v in windows)
            peak=max(map(abs,after[a:a+720]))/max(map(abs,x[a:a+720]))
            assert peak<=1.12
            phases=[residuals(w[a:a+2200],n,curve) for w in (before,after)]
            diffs=[]
            for t in (600,720,960):
                f=t+n["startFrame"]
                pts=curve["points"]
                p,q=next((p,q) for p,q in zip(pts,pts[1:]) if p["frame"]<=f<=q["frame"])
                cents=p["value"]+(q["value"]-p["value"])*(f-p["frame"])/(q["frame"]-p["frame"])
                diffs.append([abs(pitch(w,a+t,n["midi"])-cents) for w in (before,after)])
            rows.append(([entry],windows,shifted,diffs,list(zip(*phases)),peak))
        assert before[last:]==after[last:]
    return rows


if __name__=="__main__":
    quiet=[0]*720
    base=[1000]*720
    assert shape(quiet,base)==base and shape(base,quiet)==quiet
    assert shape(base,base)==base
    for level,spike in ((1000,2000),(31000,32767)):
        hot=[level//2]*720
        hot[300]=spike
        assert shape([level]*720,hot)==hot
    rows=[]
    for kind in ("early","turns","middle"):
        for label in ("original","reverse"):
            rows.extend(check(Path(sys.argv[1])/kind/label,score_for(kind)))
    assert len(rows)==48
    for i,name in enumerate(("10 ms","5 ms","shifted","pitch","phase")):
        pairs=[p for row in rows for p in row[i]]
        target=1 if i<3 else 0
        print(name,len(pairs),"worse",sum(abs(y-target)>abs(x-target) for x,y in pairs))
        for values in zip(*pairs):
            errors=[abs(v-target) for v in values]
            print(min(values),max(values),sum(errors)/len(errors),rms(errors))
        if i<3:
            assert sum(abs(y-1) for x,y in pairs)<sum(abs(x-1) for x,y in pairs)
    print("peak ratio",max(row[-1] for row in rows))
