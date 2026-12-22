"""Recovery of sustained /e/ and /o/ after a rising melisma."""
import base64
import math
from pathlib import Path
import struct
import sys

from check_held_slide_level import (previous, save, continuous, listen, measure,
                                    harmonic_share, COMPACT, EXTENDED)


def levels(raw,pos):
    def rms(a,b):
        x=struct.unpack_from(f"<{(b-a)*48}h",raw,2*(pos+48*a))
        return 10*math.log10(sum(v*v for v in x)/len(x))
    return rms(0,50),rms(300,750)


def compare(folder,label):
    j,x,_=previous(folder/"base",0)
    job,y,states=previous(folder/"revised",0)
    hz=measure(folder/"base",label)
    assert hz==measure(folder/"revised",label)
    assert j["capabilities"]["range"]==job["capabilities"]["range"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    origin=job["pcm"]["startFrame"]
    start=job["phonemes"][2]["startFrame"]
    assert job["phonemes"][2]["endFrame"]-start==42000
    pos=start-origin
    a,b=levels(x,pos)
    c,d=levels(y,pos)
    print(folder.parent.name,label,"deficit",b-a,d-c,"body change",d-b,flush=True)
    assert 0<d-c<b-a-1.5 and abs(d-b)<.8
    assert x[:2*(pos-3000)]==y[:2*(pos-3000)]
    assert max(map(abs,struct.unpack(f"<{len(y)//2}h",y)))<32767
    phase=[]
    angle=0.
    for f in range(start,start+36000):
        phase.append(angle)
        angle+=math.tau*hz[f]/48000
    shares=[harmonic_share(raw,pos+36000,36000,phase) for raw in (x,y)]
    shift=max(abs(u-v) for u,v in zip(*shares,strict=True))
    print("harmonic share",shift,flush=True)
    assert shift<.01
    for i in (2,3):
        edge=job["phonemes"][i]["startFrame"]
        skip=edge-origin
        shape=dict(job["pcm"],startFrame=edge,frameCount=job["pcm"]["frameCount"]-skip)
        suffix=dict(job,pcm=shape,resume=states[i],phonemes=job["phonemes"][i:])
        resumed=continuous.render(suffix,job["capabilities"],continuous.PROFILES[label])
        assert base64.b64decode(resumed["audio"])==y[2*skip:]
        assert resumed["checkpoints"]==states[i:]


def controls(folder,label):
    job,y,_=previous(folder/"revised",0)
    caps=job["capabilities"]
    def pcm(data,enabled=True):
        return base64.b64decode(continuous.render(data,dict(caps,highMidRecovery=enabled),
                                                  continuous.PROFILES[label])["audio"])
    note=job["notes"][1]
    event=job["phonemes"][2]
    for at in (12000,24000):
        edge=event["startFrame"]+at
        notes=[job["notes"][0],dict(note,endFrame=edge),dict(note,id="split",startFrame=edge),job["notes"][2]]
        phones=job["phonemes"][:2]+[dict(event,endFrame=edge),dict(event,id="split.v",startFrame=edge,resolvedNoteId="split"),job["phonemes"][3]]
        split=dict(job,notes=notes,phonemes=phones)
        z=pcm(split)
        assert y==z
    curve=dict(id="explicit",targetNoteId=note["id"],interpolation="step",
               points=[dict(frame=note["startFrame"],value=20)])
    scored=dict(job,pitchCurves=[curve])
    assert pcm(scored)==pcm(scored,False)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for vowel in ("e","o"):
        for label,cmd in (("compact",COMPACT),("extended",EXTENDED)):
            folder=root/vowel/label
            folder.mkdir(parents=True)
            for name,enabled in (("base",False),("revised",True)):
                save(folder,name,cmd,True,level=True,vowel=vowel,crest=True,
                     extra_ticks=672,recovery=enabled)
            compare(folder,label)
            controls(folder,label)
        listen(root/vowel,frames=72000)
