"""Verify level contrast, four new turns, harmonic changes and resumed audio."""
from pathlib import Path
import json
import math
import sys

from check_high_s import windowed
from check_residual_si import residuals
from connected_si import read
from dynamics_s import score
from high_s import adaptive,compare,correct,previous_by_voice,rms,sliding
from shift_s import limited


def check(folder,velocity):
    source=score(velocity)
    assert source==(folder/"paired.ostf").read_bytes()
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    assert edit==full
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    rows={}

    def inspect(job,samples,events):
        base=adaptive(job,samples,events)[0]
        previous=correct(job,samples,events,dense=True)[0]
        after,log=correct(job,samples,events,dense=True,local=limited)
        last=0
        for symbol,i,c,center,depth in zip("aeou",(3,5,7,9),job["pitchCurves"],
                                          (660,1050,1125,750),(35,65,45,75),strict=True):
            n=job["notes"][i]
            assert c["targetNoteId"]==n["id"] and n["midi"]==81
            s,v=[p for p in job["phonemes"] if p["resolvedNoteId"]==n["id"]]
            assert s["symbol"]=="s" and v["symbol"]==symbol
            assert s["endFrame"]==v["startFrame"]==n["startFrame"]
            assert n["endFrame"]==v["endFrame"]==c["points"][-1]["frame"]
            peak=c["points"][1]
            assert peak["frame"]==n["startFrame"]+center and abs(peak["value"])==depth
            a=n["startFrame"]-job["pcm"]["startFrame"]
            assert base[last:a+181]==after[last:a+181]
            last=a+1439
            row=next(r for r in log if r["noteId"]==n["id"])
            waves=[w[a:a+2200] for w in (base,previous,after)]
            levels=[sliding(w,n,c) for w in waves]
            delta=[max(abs(u-v) for u,v in zip(levels[0],data)) for data in levels[1:]]
            assert max(delta)<=.5 and delta[1]==row.get("maxHarmonicChangeDb",0)
            phase=[rms(residuals(w,n,c)) for w in waves]
            error=[abs(windowed(w,81,center)-peak["value"]) for w in waves]
            rows[n["id"]]=(phase,error,delta[1],rms(after[a+1680:a+2160]),row.get("minShiftScale",0))
        assert base[last:]==after[last:]
        return after,log

    changes,_,mix=compare(full,source,processor=inspect)
    report=json.loads((folder/"local.json").read_bytes())
    assert report["voices"]==changes and report["startFrame"]==28800
    assert report["sourceSha256"]==full["voice.lead"][0]["sourceSha256"]
    assert report["frameCount"]==len(mix)==162480 and report["gain"]==2048/rms(mix)
    saved=read(folder/"local.wav")
    assert saved==[round(v*report["gain"]) for v in mix] and abs(rms(saved)-2048)<.1
    return rows


if __name__=="__main__":
    root=Path(sys.argv[1])
    results={}
    for velocity in (24,80):
        rows={}
        for label in ("original","reverse"):
            group=check(root/str(velocity)/label,velocity)
            rows.update({(label,k):v for k,v in group.items()})
        results[velocity]=rows
        assert len(rows)==16
        print(velocity,"max dB",max(r[2] for r in rows.values()),"applied",sum(r[4]>0 for r in rows.values()))
        for i in (0,1):
            values=list(zip(*(r[i] for r in rows.values())))
            print(i,[(rms(v) if i==0 else sum(v)/len(v)) for v in values],
                  "better",sum(x<y for x,y in zip(values[2],values[1])),
                  "worse",sum(x>y for x,y in zip(values[2],values[1])))
    gains=[20*math.log10(results[80][key][3]/row[3]) for key,row in results[24].items()]
    print("body level difference",min(gains),max(gains))
    assert all(abs(g-7)<.02 for g in gains)
    for label in ("original","reverse"):
        reel=read(root/(label+"-levels.wav"))
        assert len(reel)==348960 and not any(reel[162480:186480])
        assert max(map(abs,reel))==24000
        # Check the common scale against the recovered monitor mixes,
        # allowing half a sample unit for final rounding.
        raw=[]
        for velocity in (24,80):
            folder=root/str(velocity)/label
            gain=json.loads((folder/"local.json").read_bytes())["gain"]
            raw.append([v/gain for v in read(folder/"local.wav")])
        scale=24000/max(max(map(abs,clip)) for clip in raw)
        for offset,clip in zip((0,186480),raw,strict=True):
            assert all(abs(reel[offset+i]-v*scale)<=.5 for i,v in enumerate(clip))
        job=previous_by_voice(root/"24"/label/"edit")["voice.lead"][0]
        for i in (3,5,7,9):
            start=job["notes"][i]["startFrame"]-28800+1680
            a,b=[rms(reel[j+start:j+start+480]) for j in (0,186480)]
            print(label,i,round(20*math.log10(b/a),3))
