"""Check both assignments, phoneme bindings, protected friction and resumed PCM."""
from copy import deepcopy
import json
from pathlib import Path
import sys

from check_approach import pitch
from check_residual_si import residuals
from connected_si import read
from s_vowels import compare,entries,phrase,previous_by_voice,process,rms
from settle_si import settle
from soft_si import bridge,expression,follow


def check(folder,*,order="aeou",selector=None,expected=None):
    processor=selector or process
    source=(folder/"paired.ostf").read_bytes()
    assert source==(phrase(order) if expected is None else expected)
    assert json.loads(source)["lyrics"]["phrases"][0]["text"]==f"あ sí え s{order[0]} い s{order[1]} お s{order[2]} う s{order[3]}"
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    changes,dry_mix,mix=compare(edit,source,processor=processor)
    assert edit==full and (changes,dry_mix,mix)==compare(full,source,processor=processor)
    audit=json.loads((folder/("selected.json" if selector else "syllables.json")).read_bytes())
    assert audit["voices"]==changes and audit["startFrame"]==28800
    assert audit["sourceSha256"]==edit["voice.lead"][0]["sourceSha256"]
    assert audit["frameCount"]==len(mix)==162480
    prior=compare(edit,source,processor=process if selector else settle)[2]
    for name,data in (("fixed" if selector else "prior",prior),("selected" if selector else "syllables",mix)):
        saved=read(folder/(name+".wav"))
        gain=2048/rms(data)
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    rows=[]
    for key,(job,pcm,_) in edit.items():
        dry,_=bridge(job,pcm)
        wet,_,info=expression(job,dry,source)
        x,events=follow(job,dry,wet,info,adaptive=True)
        before=settle(job,x,events)[0]
        after,log=processor(job,x,events)
        fixed=process(job,x,events)[0] if selector else before
        assert log==changes[key] and not job["unsupported"]
        assert [e["vowelSymbol"] for e in entries(job)]==list(order)
        last=0
        for symbol,curve in zip(order,job["pitchCurves"],strict=True):
            n=next(n for n in job["notes"] if n["id"]==curve["targetNoteId"])
            s,v=[p for p in job["phonemes"] if p["resolvedNoteId"]==n["id"]]
            unit=next(u for u in job["units"] if u["id"]==v["unit_id"])
            assert unit["text"]==unit["pronunciation"]=="s"+symbol
            assert unit["phonetics"]==[dict(language="es",alphabet="ipa",symbols=["s",symbol])]
            assert s["startFrame"]<s["endFrame"]==v["startFrame"]==n["startFrame"]
            assert v["endFrame"]==n["endFrame"] and v["symbol"]==symbol
            a=n["startFrame"]-28800
            row=next(r for r in log if r.get("eventId")==v["id"])
            assert before[last:a+73]==after[last:a+73]
            last=a+719
            if row["status"]=="unchanged":
                assert row["reason"] in ("entryLevel","originalSelected") and before[a:last]==after[a:last]
            else:
                assert row["status"]=="blended" and before[a:last]!=after[a:last]
            ratio=rms(after[a:a+480])/rms(before[a:a+480])
            assert .99<ratio<1.01
            assert all(.95<=rms(after[a+i:a+i+240])/rms(before[a+i:a+i+240])<=1.05
                       for i in (0,240,480))
            phase=[rms(residuals(w[a:a+2200],n,curve)) for w in (before,fixed,after)]
            peak=curve["points"][1]
            assert peak["frame"]==a+28800+900
            error=[abs(pitch(w,a+900,n["midi"])-peak["value"]) for w in (before,fixed,after)]
            if selector:
                k=row.get("candidateWeight",0)
                assert k in (0,.25,.5,.75,1)
                assert after[a:last]==[round(u+k*(v-u)) for u,v in zip(before[a:last],fixed[a:last])]
                rows.append((symbol,k,ratio,phase,error))
            else:
                rows.append((symbol,row["status"],ratio,phase[1:],error[1:]))
        assert before[last:]==after[last:]
        for field,value in (("namespace","private"),("alphabet","other"),("symbol","?"),
                            ("unit_id","different"),("startFrame",0)):
            bad=deepcopy(job)
            bad["phonemes"][5][field]=value
            assert [e["vowelSymbol"] for e in entries(bad)]==list(order[1:])
    return rows


if __name__=="__main__":
    rows=[]
    for label in ("original","reverse"):
        rows.extend(check(Path(sys.argv[1])/label))
    assert len(rows)==16
    print("entry RMS",min(r[2] for r in rows),max(r[2] for r in rows))
    for symbol in "aeou":
        group=[r for r in rows if r[0]==symbol]
        print(symbol,sum(r[1]=="blended" for r in group),
              [rms([r[3][i] for r in group]) for i in (0,1)],
              [sum(r[4][i] for r in group)/len(group) for i in (0,1)])
    for col in (3,4):
        print("worse",sum(r[col][1]>r[col][0] for r in rows))
    assert sum(r[3][1]**2 for r in rows)<sum(r[3][0]**2 for r in rows)
