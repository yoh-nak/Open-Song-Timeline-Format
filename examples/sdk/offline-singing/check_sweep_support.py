"""Support deep vowel dips across a rising fifth."""
import base64
from pathlib import Path
import sys

from check_vowel_release import FULL, SMALL, FLAGS, continuous, level, previous, mapping, run, rounded


def rising(bpm):
    import json
    from check_voice_choices import encode
    data=json.loads(rounded(bpm))
    track,=[t for t in data["tracks"] if t["id"]=="lower"]
    track["clips"][0]["notes"][-1]["pitch"]=76
    return encode(data)


def lower(singer,enabled):
    return singer+FLAGS+["--cycle-release=vowel","--syllable-slide"]+["--sweep-level=supported" if enabled else "--sweep-level=joined"]


def save(folder,name,singer,bpm,enabled,prior=None):
    cmd=lower(singer,enabled)
    policy=mapping(cmd)[1] if singer==SMALL else None
    lead=FULL+FLAGS+["--rest-edge"]
    reports=run(rising(bpm),folder/name,lead,routes={"voice.lower":cmd},
                ipa_map=policy,strict=True,mix=True,reuse=folder/prior if prior else None)
    print(folder.name,name,[r["mode"] for r in reports],flush=True)


def build(root):
    root.mkdir()
    for bpm in (100,90):
        (root/f"chain-{bpm}.ostf").write_bytes(rising(bpm))
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,100,False)
        save(folder,"revised",singer,100,True,"base")
        save(folder,"edit",singer,90,True,"revised")
        save(folder,"fresh",singer,90,True)


from check_swept_level import trace
import struct


def dip(raw,edge):
    return level(raw,edge-4320,960)-level(raw,edge,480)


def check_state(job,points,label,edge):
    from checkpoint_excerpt import plan
    part=plan(job,points,edge,edge+4320)
    state=base64.b64decode(part["resume"]["state"])
    code=int.from_bytes(state[-2:],"little",signed=True)
    assert (-300<=code<0 if label=="extended" else code==0)
    for invalid in (state[:-1],state[:-2]+struct.pack("<h",-301),state[:-2]+struct.pack("<h",251)):
        resume=dict(part["resume"],state=base64.b64encode(invalid).decode())
        try:
            continuous.render(dict(part,resume=resume),job["capabilities"],continuous.PROFILES[label])
        except ValueError as exc:
            assert "sweep checkpoint" in str(exc)
        else:
            raise AssertionError("accepted invalid gain state")


def check(folder,label,singer):
    from checkpoint_excerpt import excerpt,plan
    old,x,states=previous(folder/"base",1)
    job,y,points=previous(folder/"revised",1)
    assert old["capabilities"]["timing"]==job["capabilities"]["timing"]
    assert old["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
    assert previous(folder/"base",0)[1]==previous(folder/"revised",0)[1]
    assert job["capabilities"]["range"]["stateFormat"].endswith("+sweep-join/2")
    for a,b in zip(states,points,strict=True):
        assert base64.b64decode(a["state"])[:-1]==base64.b64decode(b["state"])[:-2]
    if label=="compact":
        assert x==y
    for name,edge in (("revised",203040),("edit",203200)):
        job,raw,points=previous(folder/name,1)
        assert job["phonemes"][-1]["startFrame"]==edge
        part=plan(job,points,edge-4320,edge+4320)
        offset=edge-part["pcm"]["startFrame"]
        pos=edge-job["pcm"]["startFrame"]
        check_state(job,points,label,edge)
        # Only this fixture has no trailing slide or breath fields.
        saved=base64.b64decode(part["resume"]["state"])
        assert saved[-2:]==bytes(2)
        control=dict(part,resume=dict(part["resume"],state=base64.b64encode(saved[:-1]).decode()))
        prior,dry=trace(control,old["capabilities"],label)
        if name=="revised":
            assert dry==x[2*(pos-offset):]
        current,wet=trace(part,job["capabilities"],label)
        assert prior==current and 659<current[-1]<660
        assert wet==raw[2*(pos-offset):]
        assert dry[:2*(offset-288)]==wet[:2*(offset-288)] and dry[2*(offset+4320):]==wet[2*(offset+4320):]
        before,after=dip(dry,offset),dip(wet,offset)
        print(label,name,before,after,flush=True)
        if label=="extended":
            assert 0<after<before-2
        else:
            assert dry==wet
        for a,b in ((edge-2400,edge),(edge,edge+4320)):
            clip,_=excerpt(folder/name,1,a,b,lower(singer,True))
            assert clip==raw[2*(pos+a-edge):2*(pos+b-edge)]
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def limits():
    for value in (0,64,-32768,32767):
        raw=struct.pack("<4320h",*([value]*4320))
        assert continuous._sweep_lift(raw,4320)==0
        assert -32768<=continuous._sweep_sample(value,10**.15)<=32767


def verify(root):
    limits()
    import secrets
    from blind_phrase import blind
    from blind_turn import page
    from check_blind_phrase import check_pack
    from check_blind_turn import check_page
    cases=[("extended","duet"),("extended","lower")]
    frames=230520
    def reader(folder,part):
        profile,mode=folder.name.split("-")
        if part=="duet":
            import wave
            with wave.open(str(root/profile/mode/"mix.wav")) as wav:
                return struct.unpack(f"<{frames}h",wav.readframes(frames))
        return struct.unpack(f"<{frames}h",previous(root/profile/mode,1)[1])
    for label,singer in (("extended",FULL),("compact",SMALL)):
        check(root/label,label,singer)
    blind(root,secrets.randbits(63),cases=cases,reader=reader)
    page(root,cases,frames=frames)
    check_pack(root,cases,reader=reader,frames=frames)
    check_page(root,cases,frames=frames)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    verify(root)
