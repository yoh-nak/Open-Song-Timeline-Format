"""Calibration independent of the target curve, then high /sa/ PCM checks."""
import json
from pathlib import Path
import sys

from check_approach import pitch
from check_register_sa import reference
from check_residual_si import residuals
from connected_si import read
from peak_sa import adaptive,align,compare,correct,previous_by_voice,rms,score
from soft_si import bridge,expression,follow
import math
import cmath


def estimate(samples,midi,center=900):
    """Estimate a turn from audio and nominal MIDI only, at 48 kHz."""
    if midi not in (57,69,81):
        raise ValueError("unsupported test register")
    hz=440*2**((midi-69)/12)
    radius=round(48000/hz)
    if center<radius+480 or center+radius+480>=len(samples):
        raise ValueError("insufficient context")
    def phase(t):
        z=sum(samples[t+i]*(1+math.cos(math.pi*i/radius))*
              cmath.exp(-1j*math.tau*hz*(t+i)/48000) for i in range(-radius,radius+1))
        if abs(z)<radius*32:
            raise ValueError("weak fundamental")
        return z
    def slope(distance):
        return cmath.phase(phase(center+distance)*phase(center-distance).conjugate())/(2*distance)
    # Across a piecewise linear peak, the average slope falls with distance.
    # Extrapolate the symmetric phase slopes to the breakpoint.
    d=max(radius,120)
    delta=2*slope(d)-slope(2*d)
    return 1200*math.log2(1+delta*48000/(math.tau*hz))


def calibrate():
    for midi in (57,69,81):
        errors=[]
        for sign in (-1,1):
            for j in range(8):
                for detune in (-20,0,20):
                    wave=reference(midi+detune/100,sign,math.tau*j/8)
                    target=55*sign+detune
                    errors.append(abs(estimate(wave,midi)-target))
                # A flat control must not be interpreted as a turn.
                hz=440*2**((midi-69)/12)
                flat=[round(8000*math.sin(math.tau*(hz*i/48000+j/8))) for i in range(1600)]
                assert abs(estimate(flat,midi))<.5
        print(midi,len(errors),sum(errors)/len(errors),max(errors))
        assert max(errors)<2.1
    for wave in ([0]*1600,[1]*200):
        try:
            estimate(wave,81)
        except ValueError:
            continue
        raise AssertionError("invalid probe accepted")


def check(folder):
    source=score(81)
    assert (folder/"paired.ostf").read_bytes()==source
    edit=previous_by_voice(folder/"edit")
    full=previous_by_voice(folder/"full")
    reports=[json.loads((folder/f"edit/{i}.report.json").read_bytes()) for i in (0,1)]
    assert [r["mode"] for r in reports]==["reused","partial"] and reports[1]["resumedAt"]==100800
    changes,base,mix=compare(edit,source,processor=correct)
    assert edit==full and (changes,base,mix)==compare(full,source,processor=correct)
    report=json.loads((folder/"aligned.json").read_bytes())
    assert report["voices"]==changes and report["startFrame"]==28800
    assert report["frameCount"]==len(mix)==162480 and report["gain"]==2048/rms(mix)
    assert report["sourceSha256"]==edit["voice.lead"][0]["sourceSha256"]
    previous=compare(edit,source,processor=adaptive)[2]
    assert previous!=mix
    for name,data in (("selected",previous),("aligned",mix)):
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
        note=job["notes"][3]
        curve=job["pitchCurves"][0]
        assert note["midi"]==81 and curve["targetNoteId"]==note["id"]
        start=note["startFrame"]
        a=start-28800
        affected=[r for r in log if r.get("phaseAdjusted")]
        assert len(affected)==1 and affected[0]["phaseWindow"]==[start+180,start+1440]
        assert before[:a+181]==after[:a+181] and before[a+1439:]==after[a+1439:]
        assert align([0]*1600,note,curve)==[0]*1600
        ratios=[rms(after[a+i:a+i+240])/rms(before[a+i:a+i+240]) for i in range(0,1201,120)]
        assert min(ratios)>=.95 and max(ratios)<=1.05
        target=curve["points"][1]["value"]
        assert abs(target)==55 and curve["points"][1]["frame"]==start+900
        waves=[w[a:a+2200] for w in (before,after)]
        phase=[rms(residuals(w,note,curve)) for w in waves]
        errors=[abs(estimate(w,81)-target) for w in waves]
        legacy=[abs(pitch(w,900,81)-target) for w in waves]
        assert phase[1]<phase[0]
        rows.append((phase,errors,legacy,min(ratios),max(ratios)))
    return rows


if __name__=="__main__":
    calibrate()
    rows=[]
    for label in ("original","reverse"):
        rows.extend(check(Path(sys.argv[1])/"81"/label))
    for i in range(3):
        print(i,[rms([r[i][j] for r in rows]) for j in (0,1)],
              [sum(r[i][j] for r in rows)/4 for j in (0,1)],
              sum(r[i][1]>r[i][0] for r in rows))
    print(min(r[3] for r in rows),max(r[4] for r in rows))
    assert sum(r[1][1] for r in rows)<sum(r[1][0] for r in rows)
