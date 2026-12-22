"""Tempo change inside a short, explicitly rearticulated middle vowel."""
import base64
import json
from pathlib import Path
import sys

from check_light_chain import chain, FLAGS, MARK, FULL, SMALL, mapping, run, previous, suffix, level
from check_voice_choices import encode
import continuous


def score(bpm):
    data=json.loads(chain())
    data["timeline"]["tempoChanges"].extend([dict(at=2964,bpm=bpm),dict(at=3012,bpm=60)])
    return encode(data)


def chain_command(singer,enabled,balance,recovery,close):
    cmd=singer+FLAGS+MARK+["--close-reattack","--brief-reattack","--reattack=a.lead.4",
        "--reattack-core","--light-reattack=a.lead.3","--light-reattack=a.lead.4","--brief-light"]
    if enabled:
        cmd.append("--quick-light")
    if balance:
        cmd.append("--quick-level")
    if recovery:
        cmd.append("--quick-recovery")
    if close:
        cmd.append("--rest-edge")
    return cmd


def save(folder,name,singer,bpm,enabled,prior=None,*,balance=False,recovery=False,close=False):
    cmd=chain_command(singer,enabled,balance,recovery,close)
    policy=mapping(cmd)[1] if singer==SMALL else None
    reports=run(score(bpm),folder/name,FULL+FLAGS,routes={"voice.lead":cmd},
                ipa_map=policy,strict=True,mix=True,reuse=folder/prior if prior else None)
    print(folder.name,name,[r["mode"] for r in reports],flush=True)


def build(root):
    root.mkdir()
    for bpm in (100,90):
        (root/f"chain-{bpm}.ostf").write_bytes(score(bpm))
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,100,False)
        save(folder,"revised",singer,100,True,"base")
        save(folder,"edit",singer,90,True,"revised")
        save(folder,"fresh",singer,90,True)


def trace(job,points,profile):
    from math import log2
    part=suffix(job,points[4],4)
    pulse=continuous.glottal_pulse
    pitch={}
    def watch(*args,**kwargs):
        local=sys._getframe(1).f_locals
        pitch[local["frame"]]=6900+1200*log2(local["hz"]/440)
        return pulse(*args,**kwargs)
    continuous.glottal_pulse=watch
    try:
        out=continuous.render(part,part["capabilities"],continuous.PROFILES[profile])
    finally:
        continuous.glottal_pulse=pulse
    return pitch,out


def metrics(folder,label):
    job,x,points=previous(folder,0)
    pitch,_=trace(job,points,label)
    a,b=[p["startFrame"] for p in job["phonemes"][5:]]
    start=job["pcm"]["startFrame"]
    def db(f):
        return level(x,f-start-120,240)
    error=max(abs(pitch[i]-6800) for i in range(a+(b-a+2)//3,a+2*(b-a)//3))
    jump=max(abs(pitch[i]-pitch[i-1]) for i in range(a-1100,b+1100))
    print(label,folder.name,"center",round(error,3),"jump",round(jump,3),
          "dips",[round(db((a+b)//2)-db(i),3) for i in (a,b)],flush=True)
    return error,jump


def check(folder,label):
    _,jump=metrics(folder/"base",label)
    assert jump>699
    old,_,_=previous(folder/"base",0)
    assert "+brief-reattack/1" in old["capabilities"]["range"]["stateFormat"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    for name,width in (("revised",2040),("edit",2200)):
        job,x,points=previous(folder/name,0)
        lower,y,_=previous(folder/name,1)
        assert "+brief-reattack/2" in job["capabilities"]["range"]["stateFormat"]
        assert job["tempos"]==lower["tempos"]
        assert job["tempos"][-2:]==[dict(at=2964,bpm=100 if name=="revised" else 90),
                                    dict(at=3012,bpm=60)]
        assert [p["frame"] for p in points[4:7]]==[108000,111600,111600+width]
        assert lower["notes"][3]["startFrame"]==153000+width
        assert len(x)==len(y)==2*(228480+width)
        error,jump=metrics(folder/name,label)
        assert error<1e-6 and jump<1
        for i in (4,5,6):
            part=suffix(job,points[i],i)
            answer=continuous.render(part,part["capabilities"],continuous.PROFILES[label])
            start=points[i]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(answer["audio"])==x[2*start:]
            assert answer["checkpoints"]==points[i:]
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def verify(root):
    from check_held_slide_level import listen
    for label in ("extended","compact"):
        check(root/label,label)
    listen(root,frames=230520)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    verify(root)
