"""Harmonic calibration and independent checks of both high vowel stems."""
import cmath
from collections import Counter
import json
import math
from pathlib import Path
import sys

from check_peak_sa import estimate
from check_residual_si import residuals
from connected_si import read
from high_s import adaptive,compare,correct,orders,phrase,previous_by_voice,rms,spectrum
from soft_si import bridge,expression,follow


def windowed(samples,midi,center=900):
    """Estimate a turn from audio and nominal MIDI only, at 48 kHz."""
    if midi not in (57,69,81):
        raise ValueError("unsupported test register")
    hz=440*2**((midi-69)/12)
    radius=round(1.5*48000/hz)
    d=max(round(48000/hz),120)
    if center<radius+2*d or center+radius+2*d>=len(samples):
        raise ValueError("insufficient context")
    def phase(t):
        z=sum(samples[t+i]*(0.84+math.cos(math.pi*i/radius)+.16*math.cos(2*math.pi*i/radius))*
              cmath.exp(-1j*math.tau*hz*(t+i)/48000) for i in range(-radius,radius+1))
        if abs(z)<radius*32:
            raise ValueError("weak fundamental")
        return z
    def slope(distance):
        return cmath.phase(phase(center+distance)*phase(center-distance).conjugate())/(2*distance)
    # Across a piecewise linear peak, the average slope falls with distance.
    # Extrapolate the symmetric phase slopes to the breakpoint.
    delta=2*slope(d)-slope(2*d)
    return 1200*math.log2(1+delta*48000/(math.tau*hz))


def harmonic(midi,sign,angle,detune,profile):
    samples=[]
    for start,end,left,right in ((0,900,-50,55),(900,1860,55,0),(1860,2880,0,-90)):
        for i in range(start,end):
            cents=detune+sign*(left+(right-left)*(i-start)/(end-start))
            samples.append(round(6000*sum(level*math.sin(k*angle+.3*k*k)
                                           for k,level in enumerate(profile,1))))
            angle+=math.tau*440*2**((midi-69+cents/100)/12)/48000
    return samples


def controls(fn):
    for m in (57,69,81):
        for profile in ((1,.5,.25,.125,.0625),(1,1.5,.8,.25,.1)):
            errors=[]
            for s in (-1,1):
                for j in range(8):
                    for d in (-20,0,20):
                        w=harmonic(m,s,math.tau*j/8,d,profile)
                        errors.append(abs(fn(w,m)-55*s-d))
            print(fn.__name__,m,profile[1],sum(errors)/len(errors),max(errors))
            if m==81 and fn==windowed:
                assert max(errors)<.7


def shifted(wave,curve):
    # Intermediate centers, using the fixture's analytic relative pitch.
    assert curve["points"][2]["frame"]-curve["points"][1]["frame"]==1200
    sign=curve["points"][1]["value"]/55
    phase=0.
    basis=[]
    for i in range(1440):
        cents=-50+105*i/900 if i<900 else 55-55*(i-900)/1200
        basis.append(cmath.exp(-1j*phase))
        phase+=math.tau*880*2**(sign*cents/1200)/48000
    levels=[]
    for t in (480,720,960,1200):
        a=[abs(sum(wave[t+j]*basis[t+j]**h*math.cos(math.pi*j/240)**2
                   for j in range(-120,120))) for h in range(1,6)]
        levels.extend(20*math.log10(max(.01,v/a[0])) for v in a[1:])
    return levels



def check(folder,order):
    source=phrase(order)
    assert (folder/"paired.ostf").read_bytes()==source
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    changes,base,mix=compare(edit,source,processor=correct)
    assert edit==full and (changes,base,mix)==compare(full,source,processor=correct)
    report=json.loads((folder/"high.json").read_bytes())
    assert report["voices"]==changes and report["startFrame"]==28800
    assert report["frameCount"]==len(mix)==162480 and report["gain"]==2048/rms(mix)
    assert report["sourceSha256"]==edit["voice.lead"][0]["sourceSha256"]
    previous=compare(edit,source,processor=adaptive)[2]
    assert previous!=mix
    for name,data in (("selected",previous),("high",mix)):
        gain=2048/rms(data)
        saved=read(folder/(name+".wav"))
        assert saved==[round(v*gain) for v in data] and abs(rms(saved)-2048)<.1
    rows=[]
    for key,(job,pcm,_) in edit.items():
        dry,_=bridge(job,pcm)
        wet,_,info=expression(job,dry,source)
        x,events=follow(job,dry,wet,info,adaptive=True)
        before=adaptive(job,x,events)[0]
        after,log=correct(job,x,events)
        assert log==changes[key]
        note=job["notes"][7]
        curve=job["pitchCurves"][2]
        assert note["midi"]==81 and curve["targetNoteId"]==note["id"]
        start=note["startFrame"]
        a=start-28800
        row=next(r for r in log if r["noteId"]==note["id"])
        assert row["vowelSymbol"]==order[2]
        weight=row.get("phaseWeight",0)
        assert before[:a+181]==after[:a+181] and before[a+1439:]==after[a+1439:]
        waves=[w[a:a+2200] for w in (before,after)]
        if not weight:
            assert before==after and (row["status"]=="unchanged" or row["phaseStatus"]=="bypassed")
        else:
            assert before!=after
        ratios=[rms(after[a+i:a+i+240])/rms(before[a+i:a+i+240]) for i in range(0,1201,120)]
        assert min(ratios)>=.95 and max(ratios)<=1.05
        delta=max(abs(u-v) for u,v in zip(*(spectrum(w,note,curve) for w in waves)))
        assert delta==row.get("maxHarmonicChangeDb",0) and delta<=.5
        extra=max(abs(u-v) for u,v in zip(*(shifted(w,curve) for w in waves)))
        assert extra<=.500001
        target=curve["points"][1]["value"]
        assert abs(target)==55 and curve["points"][1]["frame"]==start+900
        phase=[rms(residuals(w,note,curve)) for w in waves]
        errors=[abs(windowed(w,81)-target) for w in waves]
        rows.append((phase,errors,weight,delta,extra))
    return rows


if __name__=="__main__":
    controls(estimate)
    controls(windowed)
    rows=[]
    for order in orders():
        group=[]
        for label in ("original","reverse"):
            group.extend(check(Path(sys.argv[1])/order/label,order))
        print(order[2],[rms([r[0][j] for r in group]) for j in (0,1)])
        rows.extend(group)
    assert len(rows)==16
    print(Counter(r[2] for r in rows),max(r[3] for r in rows),max(r[4] for r in rows))
    for i in (0,1):
        print(i,[rms([r[i][j] for r in rows]) for j in (0,1)],
              [sum(r[i][j] for r in rows)/16 for j in (0,1)],
              sum(r[i][1]>r[i][0] for r in rows))
        assert sum(r[i][1] for r in rows)<sum(r[i][0] for r in rows)
