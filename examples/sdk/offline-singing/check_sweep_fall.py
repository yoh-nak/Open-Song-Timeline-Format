"""Follow the whole downward octave when measuring a vowel crest."""
import base64
from pathlib import Path
import sys

from check_vowel_release import FULL, SMALL, FLAGS, continuous, level, previous, mapping, run, rounded


def descending(bpm):
    import json
    from check_voice_choices import encode
    data=json.loads(rounded(bpm))
    track,=[t for t in data["tracks"] if t["id"]=="lower"]
    track["clips"][0]["notes"][-1]["pitch"]=57
    return encode(data)


def lower(singer,enabled):
    return singer+FLAGS+["--cycle-release=vowel","--syllable-slide"]+["--sweep-level=adaptive" if enabled else "--sweep-level=bridge"]


def save(folder,name,singer,bpm,enabled,prior=None):
    cmd=lower(singer,enabled)
    policy=mapping(cmd)[1] if singer==SMALL else None
    lead=FULL+FLAGS+["--rest-edge"]
    reports=run(descending(bpm),folder/name,lead,routes={"voice.lower":cmd},
                ipa_map=policy,strict=True,mix=True,reuse=folder/prior if prior else None)
    print(folder.name,name,[r["mode"] for r in reports],flush=True)


def build(root):
    root.mkdir()
    for bpm in (100,90):
        (root/f"chain-{bpm}.ostf").write_bytes(descending(bpm))
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,100,False)
        save(folder,"revised",singer,100,True,"base")
        save(folder,"edit",singer,90,True,"revised")
        save(folder,"fresh",singer,90,True)


from check_swept_level import trace


def crest(raw,edge):
    # Scan the full slide every millisecond with 10 ms RMS windows.
    body=level(raw,edge-5760,960)
    return max(level(raw,edge-3456+k*48,480) for k in range(63))-body


def check(folder,label,singer):
    from checkpoint_excerpt import excerpt, plan
    old,x,states=previous(folder/"base",1)
    job,y,points=previous(folder/"revised",1)
    assert old["capabilities"]["timing"]==job["capabilities"]["timing"]
    assert old["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
    assert previous(folder/"base",0)[1]==previous(folder/"revised",0)[1]
    assert states==points
    cursor=0
    for event in job["phonemes"][1:]:
        b=event["startFrame"]-job["pcm"]["startFrame"]
        assert x[2*cursor:2*(b-3456)]==y[2*cursor:2*(b-3456)]
        cursor=b
    assert x[2*cursor:]==y[2*cursor:]
    for name,edge in (("revised",203040),("edit",203200)):
        job,raw,points=previous(folder/name,1)
        assert job["phonemes"][-1]["startFrame"]==edge
        part=plan(job,points,edge-5760,edge+480)
        offset=edge-part["pcm"]["startFrame"]
        pos=edge-job["pcm"]["startFrame"]
        prior,dry=trace(part,old["capabilities"],label,lead_frames=3456)
        current,wet=trace(part,job["capabilities"],label,lead_frames=3456)
        assert prior==current and 219<current[-1]<221 and current[0]>435
        assert wet==raw[2*(pos-offset):]
        assert dry[:2*(offset-3456)]==wet[:2*(offset-3456)] and dry[2*offset:]==wet[2*offset:]
        before,after=crest(dry,offset),crest(wet,offset)
        print(label,name,before,after,current[0],current[-1],flush=True)
        assert 0<after<before-.5
        for a,b in ((edge-3456,edge),(edge,edge+480)):
            clip,_=excerpt(folder/name,1,a,b,lower(singer,True))
            assert clip==raw[2*(pos+a-edge):2*(pos+b-edge)]
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def limits():
    import struct
    hops=continuous._sweep_hops
    assert hops(-1200,3456,48000)==36
    assert hops(-1200,3456,4800)==34
    assert hops(-1200,1920,48000)==20
    assert hops(1200,3456,48000)==hops(-400,3456,48000)==20
    for duration in (4800,4992,12000):
        widths=[hops(-c,3456,duration) for c in range(0,1201,10)]
        assert widths==sorted(widths)
        for width in set(widths):
            assert width*96+1536<=duration
            raw=struct.pack(f"<{duration}h",*([16384]*duration))
            audio=bytearray(raw)
            continuous._ease_swept_peak(audio,duration,hops=width)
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
