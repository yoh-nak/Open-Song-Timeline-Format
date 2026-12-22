"""A pre-note /m/ followed by /e/ or /o/ after silence."""
import base64
import json
import math
from pathlib import Path
import struct
import sys

from check_vowel_rest_edge import save, previous, continuous, COMPACT, EXTENDED, plan, listen


def generate(folder,name,cmd,v,enabled,gap=120,reuse=None):
    flags=["--phrase-dynamics","--vowel-entry","--rest-entry","--breath-variation",
           "--rest-air-span","--nasal-blend","--nasal-reentry","--nasal-balance",
           "--oral-opening","--mid-front-opening"]
    if enabled:
        flags.append("--rest-m-opening")
    save(folder,name,cmd,v,True,gap=gap,reuse=reuse,extra=flags,nasal_ticks=72)


def rise(raw,at):
    z=struct.unpack_from("<2880h",raw,2*(at-2400))
    db=[10*math.log10(sum(t*t for t in z[k:k+384])/384/32768**2)
        for k in range(0,2497,48)]
    return max(b-a for a,b in zip(db,db[4:]))


def check(folder,label,nasal="m",*,changed_frames=2160):
    j,x,_=previous(folder/"base",0)
    job,y,_=previous(folder/"revised",0)
    origin=j["pcm"]["startFrame"]
    assert j["capabilities"]["range"]==job["capabilities"]["range"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    m,v=j["phonemes"][3:]
    assert m["symbol"]==nasal and m["endFrame"]==v["startFrame"]==j["notes"][2]["startFrame"]
    at=v["startFrame"]-origin
    assert x[:2*(at-changed_frames)]==y[:2*(at-changed_frames)]
    before,after=rise(x,at),rise(y,at)
    print(folder.parent.name,label,before,after,flush=True)
    if changed_frames:
        assert after<before-.05
    else:
        # A vowel-only gain must preserve oscillator and filter state.
        assert x!=y and previous(folder/"base",0)[2]==previous(folder/"revised",0)[2]
    for name in ("revised","long"):
        job,raw,states=previous(folder/name,0)
        a,b=[p["startFrame"] for p in job["phonemes"][3:]]
        assert b-a==3600 and not any(raw[2*(34800-origin):2*(a-origin)])
        cuts=(a-1,a,a+480,b-2160,b-1,b,b+2400)
        if not changed_frames:
            cuts+=(b+9600,job["phonemes"][-1]["endFrame"])
        for start,stop in zip(cuts,cuts[1:]):
            part=plan(job,states,start,stop)
            out=continuous.render(part,part["capabilities"],continuous.PROFILES[label])
            skip=start-part["pcm"]["startFrame"]
            assert base64.b64decode(out["audio"])[2*skip:2*(skip+stop-start)]==raw[2*(start-origin):2*(stop-origin)]
    for fn in ("0.wav","1.wav","mix.wav"):
        assert (folder/"long"/fn).read_bytes()==(folder/"fresh"/fn).read_bytes()
    modes=[json.loads((folder/"long"/f"{i}.report.json").read_bytes())["mode"] for i in (0,1)]
    assert modes==["full","reused"]


def controls(folder,label,nasal="m"):
    job,_,_=previous(folder/"base",0)
    a=job["phonemes"][2]["endFrame"]
    for gap,width in [(0,3600),(960,3600),(4800,2400),(4800,3072)]:
        m,v=job["phonemes"][3:]
        onset=a+gap+width
        offset=onset-v["startFrame"]
        def move(p):
            return dict(p,startFrame=onset,endFrame=p["endFrame"]+offset)
        part=dict(job,notes=job["notes"][:2]+[move(job["notes"][2])],
                  phonemes=job["phonemes"][:3]+[dict(m,startFrame=a+gap,endFrame=onset),move(v)])
        def audio(enabled):
            caps=dict(job["capabilities"])
            caps[{"m":"restMOpening","n":"restNOpening"}[nasal]]=enabled
            return continuous.render(part,caps,continuous.PROFILES[label])["audio"]
        assert audio(False)==audio(True)
    print(label,"connected, dry and short controls passed",flush=True)


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for v in "eo":
        for label,cmd in (("compact",COMPACT),("extended",EXTENDED)):
            folder=root/v/label
            folder.mkdir(parents=True)
            generate(folder,"base",cmd,v,False)
            generate(folder,"revised",cmd,v,True)
            generate(folder,"long",cmd,v,True,gap=720,reuse=folder/"revised")
            generate(folder,"fresh",cmd,v,True,gap=720)
            check(folder,label)
            controls(folder,label)
        listen(root/v,frames=43200)
