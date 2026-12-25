"""Offline final vowel decay, paired full-score WAVs and isolated probes."""
from check_bound_singer import HOST, cast, previous, render as bounce
from check_stop_ending import suffix
from pathlib import Path
import json
import sys
import wave
import base64, math, struct
from itertools import product
from copy import deepcopy
from continuous import render, PROFILES
def probe(job, midi, vowel, tail, duration, option):
    row=deepcopy(job)
    cap=row["capabilities"]
    cap["timing"].update(tailFrames=tail,latencyFrames=0)
    cap["quietClosure"]=option
    ev=row["phonemes"][-1]
    start=ev["startFrame"]
    ev.update(symbol=vowel,endFrame=start+duration)
    row["phonemes"]=[ev]
    row["notes"][-1].update(midi=midi,endFrame=start+duration)
    row["pcm"].update(startFrame=start,frameCount=duration)
    r=render(row,cap,PROFILES["extended"])
    pcm=base64.b64decode(r["audio"])
    return struct.unpack(f"<{duration+tail}h",pcm)
def db(x):
    return 10*math.log10(max(1,sum(i*i for i in x)/len(x))/32768**2)

def full(root):
    root.mkdir(parents=True,exist_ok=False)
    score=json.loads((HOST/"mixed.ostf").read_bytes())
    for track,pitch in zip(score["tracks"],(55,60),strict=True):
        track["clips"][0]["notes"][-1]["pitch"]=pitch
    raw=json.dumps(score,ensure_ascii=False).encode()
    (root/"source.ostf").write_bytes(raw)
    for name in ("original","quiet"):
        opts=cast("extended")
        for cmd,tail in zip((opts["default"],opts["routes"]["voice.lower"]),(240,960)):
            cmd.extend(["--tail-frames",str(tail)])
            if name=="quiet":
                cmd.append("--quiet-closure")
        bounce(raw,root/name,start_frame=12000,**opts)

def verify(root):
    for i in (0,1):
        old,before,points=previous(root/"original",i)
        job,after,states=previous(root/"quiet",i)
        edge=job["pcm"]["frameCount"]
        assert points==states and old["pcm"]==job["pcm"] and len(before)==len(after)
        assert before[:2*(edge-480)]==after[:2*(edge-480)]
        reply=render(suffix(job,states[-1],len(states)-1),job["capabilities"],PROFILES["extended"])
        start=states[-1]["frame"]-job["pcm"]["startFrame"]
        assert base64.b64decode(reply["audio"])==after[2*start:]
        print("score",i,[round(db(struct.unpack_from("<96h",buf,2*edge)),3)
                          for buf in (before,after)],flush=True)
    with wave.open(str(root/"compare.wav"),"wb") as out:
        out.setparams((1,2,48000,0,"NONE","NONE"))
        for name in ("original","quiet"):
            with wave.open(str(root/name/"mix.wav")) as src:
                if out.tell():
                    out.writeframes(bytes(24000))
                out.writeframes(src.readframes(src.getnframes()))
    return old

def sweep(job):
    rows=[]
    for pitch in (40,48,55,60,69,76):
        for vowel in ("a","i","ɛ","o","ɯ"):
            for duration,tail in product((5760,5871,5999),(240,480,960)):
                a,b=[probe(job,pitch,vowel,tail,duration,opt) for opt in (False,True)]
                assert len(a)==len(b)==duration+tail and a[-1]==b[-1]==0
                assert a[:duration-480]==b[:duration-480]
                assert all(abs(y)<=abs(x) for x,y in zip(a,b))
                body=db(a[duration-2304:duration-1152])
                levels=[db(x[duration:duration+96])-body for x in (a,b)]
                if levels[0]<=-28:
                    assert a==b
                steps=[max(abs(y-z) for y,z in zip(x[duration-96:],x[duration-95:]))
                       for x in (a,b)]
                rows.append([pitch,vowel,duration,tail,*steps,*levels])
    print("peak step",*[max(r[k] for r in rows) for k in (4,5)],"larger",sum(r[5]>r[4] for r in rows))
    print("changed",sum(r[-1]<r[-2] for r in rows),"worst relative dB",
          *[max(r[k] for r in rows) for k in (-2,-1)],flush=True)
    assert max(r[-1] for r in rows)<max(r[-2] for r in rows)-2
    return rows

if __name__=="__main__":
    root=Path(sys.argv[1])
    full(root)
    rows=sweep(verify(root))
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")
