"""Carry a measured gain across an ascending vowel boundary."""
import base64
from pathlib import Path
import sys

from check_vowel_release import FULL, SMALL, FLAGS, continuous, level, previous, mapping, run, rounded


def rising(bpm):
    import json
    from check_voice_choices import encode
    data=json.loads(rounded(bpm))
    track,=[t for t in data["tracks"] if t["id"]=="lower"]
    track["clips"][0]["notes"][-1]["pitch"]=71
    return encode(data)


def lower(singer,enabled):
    return singer+FLAGS+["--cycle-release=vowel","--syllable-slide"]+["--sweep-level=joined" if enabled else "--sweep-level"]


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


def peak(raw,edge):
    body=level(raw,edge-3840,960)
    return max(level(raw,edge-480+k*48,240) for k in range(36))-body


def check_state(job,points,label,edge):
    from checkpoint_excerpt import plan
    part=plan(job,points,edge,edge+1440)
    code=base64.b64decode(part["resume"]["state"])
    assert 0<code[-1]<=250
    for invalid in (code[:-1],code[:-1]+bytes([251])):
        resume=dict(part["resume"],state=base64.b64encode(invalid).decode())
        try:
            continuous.render(dict(part,resume=resume),job["capabilities"],continuous.PROFILES[label])
        except ValueError as exc:
            assert "sweep checkpoint" in str(exc)
        else:
            raise AssertionError("accepted invalid gain state")


def check(folder,label,singer):
    from checkpoint_excerpt import excerpt, plan
    old,x,states=previous(folder/"base",1)
    job,y,points=previous(folder/"revised",1)
    assert old["capabilities"]["timing"]==job["capabilities"]["timing"]
    assert old["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
    assert previous(folder/"base",0)[1]==previous(folder/"revised",0)[1]
    assert job["capabilities"]["range"]["stateFormat"].endswith("+sweep-join/1")
    for a,b in zip(states,points,strict=True):
        assert base64.b64decode(a["state"])==base64.b64decode(b["state"])[:-1]
    cursor=0
    for event in job["phonemes"][1:]:
        b=event["startFrame"]-job["pcm"]["startFrame"]
        assert x[2*cursor:2*(b-288)]==y[2*cursor:2*(b-288)]
        cursor=b+1440
    assert x[2*cursor:]==y[2*cursor:]
    for name,edge in (("revised",203040),("edit",203200)):
        job,raw,points=previous(folder/name,1)
        assert job["phonemes"][-1]["startFrame"]==edge
        part=plan(job,points,edge-3840,edge+480)
        offset=edge-part["pcm"]["startFrame"]
        pos=edge-job["pcm"]["startFrame"]
        check_state(job,points,label,edge)
        # No optional breath points or slide fields in this fixture. The previous
        # checkpoint has no incoming cut. Compare to the original state layout.
        saved=base64.b64decode(part["resume"]["state"])
        assert saved[-1]==0
        control=dict(part,resume=dict(part["resume"],state=base64.b64encode(saved[:-1]).decode()))
        prior,dry=trace(control,old["capabilities"],label)
        if name=="revised":
            assert dry==x[2*(pos-offset):]
        current,wet=trace(part,job["capabilities"],label)
        assert prior==current and current[0]<current[-1]
        assert wet==raw[2*(pos-offset):]
        assert dry[:2*(offset-288)]==wet[:2*(offset-288)] and dry[2*(offset+1440):]==wet[2*(offset+1440):]
        before,after=peak(dry,offset),peak(wet,offset)
        print(label,name,before,after,current[0],current[-1],flush=True)
        assert 0<after<before-1
        for a,b in ((edge-2400,edge),(edge,edge+1440)):
            clip,_=excerpt(folder/name,1,a,b,lower(singer,True))
            assert clip==raw[2*(pos+a-edge):2*(pos+b-edge)]
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def limits():
    import struct
    for value in (0,64,-32768,32767):
        raw=struct.pack("<3456h",*([value]*3456))
        audio=bytearray(raw)
        continuous._ease_swept_peak(audio,3456)
        assert audio==raw


def verify(root):
    limits()
    from check_cycle_release import listen_lower
    for label,singer in (("extended",FULL),("compact",SMALL)):
        check(root/label,label,singer)
    listen_lower(root)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    verify(root)
