"""Compare final rounded vowels with a 480-frame resonance tail."""
import base64
from pathlib import Path
import json
import sys

from check_quick_light import FULL, SMALL, FLAGS, continuous, level, previous, score, mapping, run
from check_voice_choices import encode
from check_register_release import transpose


def rounded(bpm):
    data=json.loads(transpose(bpm,67))
    unit=data["lyrics"]["units"][-1]
    unit.update(text="eau",pronunciation="o")
    unit["phonetics"][0]["symbols"]=["o"]
    phrase=data["lyrics"]["phrases"][0]
    phrase["text"]=phrase["text"].removesuffix(" y")+" eau"
    for track in data["tracks"]:
        event=track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][-1]
        assert event["unitId"]==unit["id"]
        event["symbol"]="o"
    return encode(data)


def lower(singer,enabled):
    return singer+FLAGS+["--cycle-release=vowel" if enabled else "--cycle-release=balanced"]


def save(folder,name,singer,bpm,enabled,prior=None):
    cmd=lower(singer,enabled)
    policy=mapping(cmd)[1] if singer==SMALL else None
    lead=FULL+FLAGS+["--rest-edge"]
    reports=run(rounded(bpm),folder/name,lead,routes={"voice.lower":cmd},
                ipa_map=policy,strict=True,mix=True,reuse=folder/prior if prior else None)
    print(folder.name,name,[r["mode"] for r in reports],flush=True)


def build(root):
    root.mkdir()
    for bpm in (100,90):
        (root/f"chain-{bpm}.ostf").write_bytes(rounded(bpm))
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,100,False)
        save(folder,"revised",singer,100,True,"base")
        save(folder,"edit",singer,90,True,"revised")
        save(folder,"fresh",singer,90,True)


def drop(raw,edge,width=240):
    return level(raw,edge-2400,width)-level(raw,edge-width,width)


def sweep(job,points,label):
    from checkpoint_excerpt import plan
    end=job["phonemes"][-1]["endFrame"]
    part=plan(job,points,end-2400,end)
    # Isolate the final tract with the same incoming oscillator and filter state.
    rows=[]
    for symbol in "aeiouɑɯy":
        if symbol not in continuous.PROFILES[label]:
            continue
        part["phonemes"][-1]["symbol"]=symbol
        waves=[]
        for enabled in (False,True):
            caps=dict(job["capabilities"],vowelRelease=enabled)
            out=continuous.render(part,caps,continuous.PROFILES[label])
            waves.append(base64.b64decode(out["audio"]))
        assert waves[0][:-2*(672+480)]==waves[1][:-2*(672+480)]
        rows.append([drop(x,len(x)//2-480,288) for x in waves])
    def spread(values):
        return max(values)-min(values)
    a,b=map(spread,zip(*rows))
    print(label,len(rows),"6ms spread",a,b,flush=True)
    assert b<a


def check(folder,label,singer):
    from check_quick_light import trace
    from checkpoint_excerpt import excerpt, plan
    old,x,states=previous(folder/"base",1)
    job,y,points=previous(folder/"revised",1)
    assert old["capabilities"]["timing"]==job["capabilities"]["timing"]
    assert old["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
    assert previous(folder/"base",0)[1]==previous(folder/"revised",0)[1]
    assert trace(old,states,label)[0]==trace(job,points,label)[0]
    for name,end in (("revised",251040),("edit",251200)):
        job,raw,points=previous(folder/name,1)
        edge=job["pcm"]["frameCount"]
        assert job["pcm"]["startFrame"]+edge==job["phonemes"][-1]["endFrame"]==end
        assert len(raw)==2*(edge+480) and raw[-2:]==bytes(2) and any(raw[2*edge:])
        part=plan(job,points,end-2400,end)
        def render(request,caps):
            out=continuous.render(request,caps,continuous.PROFILES[label])
            return base64.b64decode(out["audio"])
        prior=render(part,old["capabilities"])
        current=render(part,job["capabilities"])
        assert raw[-len(current):]==current
        if name=="revised":
            assert x[-len(prior):]==prior
            assert raw[:2*(edge-672)]==x[:2*(edge-672)]
        size=len(current)//2-480
        before,after=drop(prior,size),drop(current,size)
        print(label,name,before,after,flush=True)
        assert 22<after<before and current[:2*(size-672)]==prior[:2*(size-672)]
        clip,report=excerpt(folder/name,1,end-2400,end,lower(singer,True))
        assert clip==raw[2*(edge-2400):2*edge]
        if name=="revised":
            import copy
            bend=copy.deepcopy(part)
            note=bend["notes"][-1]
            bend["pitchCurves"]=[dict(id="terminal",targetNoteId=note["id"],unit="cents",
                interpolation="step",points=[dict(at=0,value=25,frame=note["startFrame"])])]
            assert render(bend,old["capabilities"])==render(bend,job["capabilities"])
    probe,_,saved=previous(folder/"revised",1)
    sweep(probe,saved,label)
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def limits():
    import struct
    for body in (-32768,32767,0):
        for end in (0,16,100,900,32767):
            raw=struct.pack("<2880h",*([body]*2160+[end]*240+[body]*480))
            audio=bytearray(raw)
            continuous._balance_vowel_end(audio,2400,480,1)
            assert audio[:3456]==raw[:3456]
            if not body or not end:
                assert raw==audio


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
