"""Vary only vowel length and the final pitch segment. Inspect both stems."""
from collections import Counter
import cmath
import json
import math
from pathlib import Path
import sys

from check_high_s import windowed
from check_residual_si import residuals
from connected_si import read
from high_s import adaptive,compare,correct,orders,phrase,previous_by_voice,rms,sliding
from length_s import score


def direct(wave,sign,t):
    # Independent analytic pitch clock for this fixture and a direct Hann sum.
    basis=[]
    phase=0.
    for i in range(t+120):
        if i>=t-120:
            basis.append((wave[i]*math.cos(math.pi*(i-t)/240)**2,cmath.exp(-1j*phase)))
        cents=-50+105*i/900 if i<900 else 55-55*(i-900)/1200
        phase+=math.tau*880*2**(sign*cents/1200)/48000
    a=[abs(sum(v*z**h for v,z in basis)) for h in range(1,6)]
    return [20*math.log10(max(.01,v/max(.5,a[0]))) for v in a[1:]]


def check(folder,order,ticks,*,local=None):
    name='local' if local else 'sliding'
    source=score(order,ticks)
    assert (folder/"paired.ostf").read_bytes()==source
    song=json.loads(source)
    for part in song["tracks"]:
        clip=part["clips"][0]
        note=clip["notes"][7]
        perf=clip["vocalPerformances"][0]
        v=perf["phonemeEvents"][11]
        end=perf["pitchCurves"][2]["points"][-1]
        assert note["duration"]==v["duration"]==end["at"]-note["start"]==ticks
        note["duration"]=v["duration"]=128
        end["at"]=note["start"]+128
    assert song==json.loads(phrase(order))
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    assert edit==full
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    rows=[]

    def inspect(job,samples,events):
        before=adaptive(job,samples,events)[0]
        old=correct(job,samples,events,dense=local is not None)[0]
        after,log=correct(job,samples,events,dense=True,local=local)
        n=job["notes"][7]
        c=job["pitchCurves"][2]
        assert n["endFrame"]-n["startFrame"]==ticks*75//2 and n["midi"]==81
        s,v=[p for p in job["phonemes"] if p["resolvedNoteId"]==n["id"]]
        assert s["symbol"]=="s" and v["symbol"]==order[2]
        assert s["endFrame"]==v["startFrame"]==n["startFrame"]
        assert n["endFrame"]==v["endFrame"]==c["points"][-1]["frame"]
        a=n["startFrame"]-28800
        assert before[:a+181]==after[:a+181] and before[a+1439:]==after[a+1439:]
        row=next(r for r in log if r["noteId"]==n["id"])
        waves=[w[a:a+2200] for w in (before,old,after)]
        levels=[sliding(w,n,c) for w in waves]
        delta=[max(abs(u-v) for u,v in zip(levels[0],data)) for data in levels[1:]]
        assert delta[1]<=.5 and delta[1]==row.get("maxHarmonicChangeDb",0)
        sign=c["points"][1]["value"]/55
        for w,data in zip(waves,levels):
            for t in (120,181,287,659,900,1439,1560):
                for h,val in enumerate(direct(w,sign,t)):
                    assert abs(data[1441*h+t-120]-val)<1e-6
        ratios=[rms(waves[-1][i:i+240])/rms(waves[0][i:i+240]) for i in range(0,1441,30)]
        phase=[rms(residuals(w,n,c)) for w in waves]
        errors=[abs(windowed(w,81)-55*sign) for w in waves]
        assert after[a+1440:a+ticks*75//2]==before[a+1440:a+ticks*75//2]
        rows.append((delta,phase,errors,row.get("minShiftScale" if local else "phaseWeight",0),min(ratios),max(ratios)))
        return after,log

    changes,_,mix=compare(full,source,processor=inspect)
    report=json.loads((folder/f"{name}.json").read_bytes())
    assert report["voices"]==changes and report["startFrame"]==28800
    assert report["sourceSha256"]==full["voice.lead"][0]["sourceSha256"]
    assert report["frameCount"]==len(mix)==162480 and report["gain"]==2048/rms(mix)
    saved=read(folder/f"{name}.wav")
    assert saved==[round(v*report["gain"]) for v in mix] and abs(rms(saved)-2048)<.1
    return rows


if __name__=="__main__":
    reference=None
    for ticks in (64,128,320):
        rows=[]
        for order in orders():
            for label in ("original","reverse"):
                rows.extend(check(Path(sys.argv[1])/str(ticks)/order/label,order,ticks))
        assert len(rows)==16
        if reference is None:
            reference=rows
        assert rows==reference
        print(ticks,Counter(r[3] for r in rows),min(r[4] for r in rows),max(r[5] for r in rows))
        print("max dB",[max(r[0][j] for r in rows) for j in range(2)])
        print("phase",[rms([r[1][j] for r in rows]) for j in range(3)])
        print("pitch",[sum(r[2][j] for r in rows)/16 for j in range(3)])
