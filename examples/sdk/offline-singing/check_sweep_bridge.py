"""Support deep vowel dips across a rising octave."""
import base64
from pathlib import Path
import sys

from check_vowel_release import FULL, SMALL, FLAGS, continuous, level, previous, mapping, run, rounded


def rising(bpm):
    import json
    from check_voice_choices import encode
    data=json.loads(rounded(bpm))
    track,=[t for t in data["tracks"] if t["id"]=="lower"]
    track["clips"][0]["notes"][-1]["pitch"]=81
    return encode(data)


def lower(singer,enabled):
    return singer+FLAGS+["--cycle-release=vowel","--syllable-slide"]+["--sweep-level=bridge" if enabled else "--sweep-level=supported"]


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


def dip(raw,edge):
    # Independent 5 ms RMS windows at 1 ms spacing over the last 20 ms.
    body=level(raw,edge-4320,960)
    return body-min(level(raw,edge-960+k*48,240) for k in range(16))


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
        assert x[2*cursor:2*(b-1248)]==y[2*cursor:2*(b-1248)]
        cursor=b
    assert x[2*cursor:]==y[2*cursor:]
    for name,edge in (("revised",203040),("edit",203200)):
        job,raw,points=previous(folder/name,1)
        assert job["phonemes"][-1]["startFrame"]==edge
        part=plan(job,points,edge-3840,edge+480)
        offset=edge-part["pcm"]["startFrame"]
        pos=edge-job["pcm"]["startFrame"]
        prior,dry=trace(part,old["capabilities"],label)
        current,wet=trace(part,job["capabilities"],label)
        assert prior==current and 879<current[-1]<881
        assert wet==raw[2*(pos-offset):]
        assert dry[:2*(offset-1248)]==wet[:2*(offset-1248)] and dry[2*offset:]==wet[2*offset:]
        before,after=dip(dry,offset),dip(wet,offset)
        print(label,name,before,after,current[0],current[-1],flush=True)
        assert -1<after<before-.5
        for a,b in ((edge-2400,edge),(edge,edge+480)):
            clip,_=excerpt(folder/name,1,a,b,lower(singer,True))
            assert clip==raw[2*(pos+a-edge):2*(pos+b-edge)]
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def limits():
    import struct
    for value in (0,64,-32768,32767):
        raw=struct.pack("<3456h",*([value]*3456))
        audio=bytearray(raw)
        continuous._bridge_sweep_dip(audio,3456,1200)
        assert audio==raw

    # Do not amplify a quiet ending, silence, or a sub-threshold interval.
    for left,middle,right,interval in ((5000,500,400,1200),(5000,0,5000,1200),(5000,500,5000,800)):
        raw=struct.pack("<1536h",*([left]*576+[middle]*768+[right]*192))
        audio=bytearray(raw)
        continuous._bridge_sweep_dip(audio,1536,interval)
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
