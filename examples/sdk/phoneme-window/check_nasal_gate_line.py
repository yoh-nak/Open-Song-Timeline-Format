"""Measure gate-crossing glides on a 121-note connected phrase."""
from pathlib import Path
import json
import sys
import wave
from check_bent_nasal_body import MS, cast, negotiate, synth, rms
from check_tuned_vowels import phrase
from check_nasal_slope import local_pitch
import math, statistics

def caps(on):
    cmd = cast("extended")["default"] + [
        "--nasal-m","--nasal-n","--nasal-slide","--nasal-curve",
        "--cross-note-nasal","--cross-note-bend","--bent-nasal-body"]
    if on:
        cmd.append("--nasal-gate-line")
    return negotiate.exchange(cmd,dict(protocol=negotiate._VERSION,operation="capabilities"))


def song(count):
    job = phrase(("aieoɯ"*count)[:count],69,240,0)
    phones = []
    for i,(note,curve,v) in enumerate(zip(job["notes"],job["pitchCurves"],job["phonemes"],strict=True)):
        start,end = note["startFrame"],note["endFrame"]
        note["midi"] = 69 if i%2==0 else 74
        value = 50 if i%2 else -50
        curve.update(interpolation="linear",points=[dict(frame=start,value=value),dict(frame=end,value=-value)])
        if i:
            lead = (16,24,32)[(i-1)%3]*MS
            phones[-1]["endFrame"] = start-lead
            v["startFrame"] = start+48*MS-lead
            phones.append(dict(v,id=f"nasal{i}",symbol="mn"[(i//2)%2],
                               startFrame=start-lead,endFrame=v["startFrame"]))
        phones.append(v)
    job["phonemes"] = phones
    return job
import base64, struct

def phase(s):
    return struct.unpack_from("<d",base64.b64decode(s["state"]))[0]

def inspect(job,x,states):
    rows=[]
    for i in range(1,len(job["notes"])):
        a,b=job["notes"][i-1:i+1]
        g=b["startFrame"]
        p=job["phonemes"][2*i-1]
        cut,end=p["startFrame"],p["endFrame"]
        lead=g-cut
        first = 50 if i%2 else -50
        begin = 100*a["midi"]+first*(1-2*lead/(240*MS))
        target = 100*b["midi"]+first
        def pitch(f):
            if f>=g:
                return target-2*first*(f-g)/(240*MS)
            t=(f-cut)/lead
            return begin+(target-begin)*t*t*(3-2*t)
        cycles = sum(440*2**((pitch(f)-6900)/1200)/48000 for f in range(cut,end))
        residual = math.remainder(phase(states[2*i])-phase(states[2*i-1])-cycles,1.)
        def error(f):
            measured=local_pitch(x,f,pitch(f)/100)
            return None if measured is None else abs(measured-pitch(f))
        rows.append(dict(i=i,c=p["symbol"],ms=lead//MS,residual=residual,
                         early=error(cut+4*MS),late=error(end-8*MS),body=error(g+120*MS)))
    return rows

def guards(old,new):
    for case in ("interior","step","short","late","wide","early_end"):
        job=song(2)
        a,b=job["pitchCurves"]
        if case=="interior":
            a["points"].insert(1,dict(frame=235*MS,value=12))
        if case=="step":
            a["interpolation"]="step"
        if case=="short":
            job["phonemes"][0]["endFrame"]=job["phonemes"][1]["startFrame"]=234*MS
        if case=="late":
            b["points"][0]["frame"]+=1
        if case=="wide":
            job["notes"][1]["midi"]=77
        if case=="early_end":
            a["points"][-1]["frame"]=210*MS
        assert synth(job,old)==synth(job,new),case
    print("six guards PASS",flush=True)


def check(root):
    root.mkdir(parents=True,exist_ok=False)
    old,new=caps(False),caps(True)
    assert old["timing"]==new["timing"] and old["engineId"]!=new["engineId"]
    guards(old,new)
    job=song(121)
    for name,cap in (("dry",old),("wet",new)):
        x,states=synth(job,cap)
        rows=inspect(job,x,states)
        (root/(name+".json")).write_text(json.dumps(rows,indent=2),"utf8")
        gain=2200/rms(x)
        with wave.open(str(root/(name+".wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE",""))
            w.writeframes(struct.pack(f"<{len(x)}h",*(round(v*gain) for v in x)))
        print(name,len(x),max(map(abs,x)),max(abs(d["residual"]) for d in rows),flush=True)
        for k in ("early","late","body"):
            vals=[d[k] for d in rows if d[k] is not None]
            print(k,len(vals),statistics.median(vals) if vals else None,max(vals,default=None),flush=True)
    assert all(abs(d["residual"])<1e-8 for d in rows)
    assert len(x)==121*240*MS+480 and max(map(abs,x))<32767
    for idx in (119,224):
        offset=states[idx]["frame"]
        pcm=dict(job["pcm"],startFrame=offset,frameCount=job["pcm"]["frameCount"]-offset)
        z,saved=synth(dict(job,pcm=pcm,phonemes=job["phonemes"][idx:],resume=states[idx]),new)
        assert z==x[offset:] and saved==states[idx:]
        print("restart",idx,offset,"PASS",flush=True)


if __name__=="__main__":
    check(Path(sys.argv[1]).resolve())
