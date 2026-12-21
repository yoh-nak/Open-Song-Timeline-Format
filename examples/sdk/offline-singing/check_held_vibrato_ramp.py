"""One sung /mi/ across a tempo change, held or divided into three notes."""
import base64
import json
from pathlib import Path
import sys

from check_vibrato_join import (CONNECTED, COMPACT, EXTENDED, POLICY, PROFILES,
                                encode, previous, render, run, score, single)
from check_full_tap_slide import arrival
from check_tap_fall_decay import validate_core_vocal_references


def source(ticks,bpm,one=False):
    data=json.loads(single() if one else score())
    data["timeline"]["tempoChanges"][1]["bpm"]=bpm
    clip=data["tracks"][0]["clips"][0]
    perf=clip["vocalPerformances"][0]
    edges=[0,ticks] if one else [0,240,528,ticks]
    for i,(a,b) in enumerate(zip(edges,edges[1:])):
        for item in (clip["notes"][i],perf["phonemeEvents"][1+i]):
            item.update(start=a,duration=b-a)
    raw=encode(data)
    validate_core_vocal_references(raw,1048576)
    return raw


def save(root,name,cmd,ticks,bpm,*,one=False,ramp=True,reuse=None):
    policy=json.loads(POLICY)
    policy["choices"][0].update(sourceSymbols=["m","i","i","i"],symbols=["m","i"])
    times=[840,960,1200,1488,960+ticks]
    policy["choices"][0]["timing"].update(sourceTicks=times,ticks=times)
    raw=source(ticks,bpm,one)
    (root/(name+".ostf")).write_bytes(raw)
    flags=CONNECTED+(["--held-vibrato-ramp"] if ramp else [])
    run(raw,root/name,EXTENDED+CONNECTED,routes={"voice.lead":cmd+flags},
        strict=True,mix=True,ipa_choices=None if one else encode(policy),reuse=reuse)


def trace(folder):
    job,x,_=previous(folder,0)
    a=job["phonemes"][1]["startFrame"]
    b=job["phonemes"][-1]["endFrame"]
    pos=a-job["pcm"]["startFrame"]
    values=[arrival(x,pos+k*48,79) for k in range(260,min(550,(b-a)//48-45),15)]
    print(folder.name,b-a,round(min(values),3),round(max(values),3),flush=True)
    return values

def verify(folder,label):
    for name,one in (("revised","single"),("mid","half")):
        job,pcm,states=previous(folder/name,0)
        assert pcm==previous(folder/one,0)[1]
        for i in (2,3):
            start=job["phonemes"][i]["startFrame"]
            skip=start-job["pcm"]["startFrame"]
            shape=dict(job["pcm"],startFrame=start,frameCount=job["pcm"]["frameCount"]-skip)
            suffix=dict(job,pcm=shape,resume=states[i],phonemes=job["phonemes"][i:])
            out=render(suffix,job["capabilities"],PROFILES[label])
            assert base64.b64decode(out["audio"])==pcm[2*skip:]
            assert out["checkpoints"]==states[i:]
    dry,wet,edge,mid=[trace(folder/n) for n in ("base","revised","edge","mid")]
    delta=max(abs(a-b) for a,b in zip(wet,edge,strict=True))
    print(label,"delta",delta,flush=True)
    assert delta<.05 and max(dry)-min(dry)<1 and 6<max(mid)-min(mid)<15<max(wet)-min(wet)
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]


def listen(root):
    import secrets
    import struct
    from blind_phrase import blind
    from blind_turn import page
    from check_blind_phrase import check_pack
    from check_blind_turn import check_page
    cases=[("compact","lead"),("extended","lead")]
    frames=36000
    def reader(folder,part):
        profile,mode=folder.name.split("-")
        raw=previous(root/profile/mode,0)[1]
        return struct.unpack_from(f"<{frames}h",raw)
    blind(root,secrets.randbits(63),cases=cases,reader=reader)
    page(root,cases,frames=frames)
    check_pack(root,cases,reader=reader,frames=frames)
    check_page(root,cases,frames=frames)


def controls(folder,label):
    job,_,_=previous(folder/"revised",0)
    caps=job["capabilities"]
    baseline=previous(folder/"base",0)[0]["capabilities"]
    assert caps["range"]==baseline["range"] and caps["timing"]==baseline["timing"]
    for length in (19199,19200,28800,33600):
        last=job["phonemes"][-1]
        end=job["phonemes"][1]["startFrame"]+length
        shaped=dict(job,phonemes=job["phonemes"][:-1]+[dict(last,endFrame=end)],
                    notes=job["notes"][:-1]+[dict(job["notes"][-1],endFrame=end)])
        assert render(shaped,caps,PROFILES[label])["audio"]==render(shaped,baseline,PROFILES[label])["audio"]
    separate=dict(job,phonemes=[dict(e,unit_id=str(i)) for i,e in enumerate(job["phonemes"])])
    assert render(separate,caps,PROFILES[label])["audio"]==render(separate,baseline,PROFILES[label])["audio"]


def edit(folder,cmd):
    save(folder,"edit",cmd,720,60,reuse=folder/"edge")
    for f in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/f).read_bytes()==(folder/"mid"/f).read_bytes()
    modes=[json.loads((folder/"edit"/f"{i}.report.json").read_bytes())["mode"] for i in (0,1)]
    print(folder.name,modes,flush=True)
    assert modes==["full","reused"]


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for cmd,label in [(COMPACT,"compact"),(EXTENDED,"extended")]:
        folder=root/label
        folder.mkdir()
        for name,ticks,bpm,one,ramp in [
            ("base",816,60.01,False,False),("revised",816,60.01,False,True),
            ("single",816,60.01,True,True),("edge",816,60,False,True),
            ("mid",720,60,False,True),("half",720,60,True,True)]:
            save(folder,name,cmd,ticks,bpm,one=one,ramp=ramp)
        verify(folder,label)
        controls(folder,label)
        edit(folder,cmd)
    listen(root)
