"""Voicing and air after short and long rests on /e/ and /o/."""
import base64
import json
import math
from pathlib import Path
import struct
import sys

from check_vowel_rest_edge import save, previous, continuous, COMPACT, EXTENDED, plan, listen


def generate(folder,name,cmd,v,span,gap=120,reuse=None):
    flags=["--phrase-dynamics","--vowel-entry","--rest-entry","--breath-variation"]
    if span:
        flags.append("--rest-air-span")
    save(folder,name,cmd,v,True,gap=gap,reuse=reuse,extra=flags)


def probe(folder):
    j,raw,_=previous(folder,0)
    edge=j["phonemes"][3]["startFrame"]-j["pcm"]["startFrame"]
    y=struct.unpack_from("<4800h",raw,edge*2)
    def db(i):
        return 10*math.log10(max(1,sum(t*t for t in y[i:i+480])/480)/32768**2)
    lag=round(48000/(440*2**((66-69)/12)))
    def periodicity(i):
        a=y[i:i+480]
        b=y[i+lag:i+lag+480]
        return sum(u*v for u,v in zip(a,b))/math.sqrt(sum(t*t for t in a)*sum(t*t for t in b))
    print(folder.name,[round(db(k),2) for k in range(0,2880,480)],
          [round(periodicity(k),3) for k in range(0,2880,480)],flush=True)
    return periodicity(0),periodicity(2400),db(0),db(2400)

def verify(folder,label):
    j,x,_=previous(folder/"base",0)
    job,y,_=previous(folder/"revised",0)
    assert job["capabilities"]["timing"]==j["capabilities"]["timing"]
    fmt=j["capabilities"]["range"]["stateFormat"]
    assert "+rest-entry/1" in fmt
    assert job["capabilities"]["range"]["stateFormat"]==fmt.replace("+rest-entry/1","+rest-entry/2")
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    origin=job["pcm"]["startFrame"]
    pos=job["phonemes"][3]["startFrame"]-origin
    assert x[:2*pos]==y[:2*pos]
    a,b,c,d=probe(folder/"base")
    e,f,g,h=probe(folder/"revised")
    assert e>a+.08 and .95<e<1 and f>.99 and abs(h-d)<.2 and c+5<g<h-8
    for name in ("revised","long"):
        job,raw,states=previous(folder/name,0)
        edge=job["phonemes"][2]["endFrame"]
        onset=job["phonemes"][3]["startFrame"]
        assert not any(raw[2*(edge-origin):2*(onset-origin)])
        points=(onset-1,onset,onset+1,onset+480,onset+2016,onset+4800)
        for a,b in zip(points,points[1:]):
            part=plan(job,states,a,b)
            out=continuous.render(part,part["capabilities"],continuous.PROFILES[label])
            skip=a-part["pcm"]["startFrame"]
            assert base64.b64decode(out["audio"])[2*skip:2*(skip+b-a)]==raw[2*(a-origin):2*(b-origin)]
    assert previous(folder/"old-long",0)[1]==previous(folder/"long",0)[1]
    for filename in ("0.wav","1.wav","mix.wav"):
        assert (folder/"long"/filename).read_bytes()==(folder/"fresh"/filename).read_bytes()
    modes=[json.loads((folder/"long"/f"{i}.report.json").read_bytes())["mode"] for i in (0,1)]
    print(label,modes,flush=True)
    assert modes==["full","reused"]


def sweep(folder):
    job,_,_=previous(folder/"revised",0)
    caps=job["capabilities"]
    onset=job["phonemes"][3]["startFrame"]
    edge=job["phonemes"][2]["endFrame"]
    def attack(gap):
        offset=edge+gap-onset
        def move(p):
            return dict(p,startFrame=p["startFrame"]+offset,endFrame=p["endFrame"]+offset)
        part=dict(job,notes=job["notes"][:2]+[move(job["notes"][2])],
                  phonemes=job["phonemes"][:3]+[move(job["phonemes"][3])])
        out=continuous.render(part,caps,continuous.PROFILES["compact"])
        raw=base64.b64decode(out["audio"])
        start=edge+gap-job["pcm"]["startFrame"]
        return struct.unpack_from("<480h",raw,2*start)
    for boundary in (960,4800,12000):
        a,b,c=[attack(boundary+k) for k in (-1,0,1)]
        step=max(max(u)-min(u) for u in zip(a,b,c))
        assert step<=1
        print("gap",boundary,"step",step,flush=True)
    prior=0.
    for gap in (4800,7200,9600,12000):
        y=attack(gap)
        level=10*math.log10(sum(t*t for t in y)/480/32768**2)
        assert level<prior
        prior=level
        print(gap,round(level,3),flush=True)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for v in "eo":
        for label,cmd in (("compact",COMPACT),("extended",EXTENDED)):
            folder=root/v/label
            folder.mkdir(parents=True)
            generate(folder,"base",cmd,v,False)
            generate(folder,"revised",cmd,v,True)
            generate(folder,"old-long",cmd,v,False,gap=720)
            generate(folder,"long",cmd,v,True,gap=720,reuse=folder/"revised")
            generate(folder,"fresh",cmd,v,True,gap=720)
            verify(folder,label)
        listen(root/v,frames=43200)
    sweep(root/"e"/"compact")
