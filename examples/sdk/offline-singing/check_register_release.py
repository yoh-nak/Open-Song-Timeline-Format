"""Compare transposed final vowels with a 480-frame resonance tail."""
import base64
from pathlib import Path
import json
import sys

from check_quick_light import FULL, SMALL, FLAGS, continuous, level, previous, score, mapping, run, chain_command
from check_voice_choices import encode


def transpose(bpm,midi):
    data=json.loads(score(bpm))
    track,=[t for t in data["tracks"] if t["id"]=="lower"]
    for note in track["clips"][0]["notes"]:
        note["pitch"]+=midi-57
    return encode(data)


def lower(singer,enabled):
    return singer+FLAGS+["--cycle-release=balanced" if enabled else "--cycle-release"]


def save(folder,name,singer,bpm,enabled,prior=None):
    cmd=lower(singer,enabled)
    policy=mapping(cmd)[1] if singer==SMALL else None
    lead=chain_command(FULL,True,True,True,True)
    reports=run(transpose(bpm,67),folder/name,lead,routes={"voice.lower":cmd},
                ipa_map=policy,strict=True,mix=True,reuse=folder/prior if prior else None)
    print(folder.name,name,[r["mode"] for r in reports],flush=True)


def build(root):
    root.mkdir()
    for bpm in (100,90):
        (root/f"chain-{bpm}.ostf").write_bytes(transpose(bpm,67))
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,100,False)
        save(folder,"revised",singer,100,True,"base")
        save(folder,"edit",singer,90,True,"revised")
        save(folder,"fresh",singer,90,True)


def span(raw,edge,midi):
    # Integrate whole nominal periods, including at least 5 ms of PCM.
    import math
    hz=440*2**((midi-69)/12)
    window=round(math.ceil(.005*hz)*48000/hz)
    def drop(start):
        if not any(raw[2*start:2*(start+window)]):
            return math.inf
        return body-level(raw,start,window)
    body=level(raw,edge-2400,window)
    drops=[drop(edge-1920+k*24) for k in range((2400-window)//24+1)]
    def crossing(db):
        for k in range(len(drops)-1):
            if min(drops[k:k+2])>=db:
                return k/2
        raise AssertionError((midi,db,drops[-3:]))
    return crossing(15)-crossing(3)


def sweep(job,points,label):
    from checkpoint_excerpt import plan
    end=job["phonemes"][-1]["endFrame"]
    part=plan(job,points,end-2400,end)
    # Isolate the last note with a fixed incoming state. This is a DSP probe,
    # not a continuation of a score edited before that checkpoint.
    for midi in (45,57,64,67,69,72,81):
        part["notes"][-1]["midi"]=midi
        waves=[]
        for enabled in (False,True):
            caps=dict(job["capabilities"],balancedCycles=enabled)
            out=continuous.render(part,caps,continuous.PROFILES[label])
            waves.append(base64.b64decode(out["audio"]))
        a,b=[span(x,len(x)//2-480,midi) for x in waves]
        print(label,midi,a,b,flush=True)
        if midi in (45,57,81):
            assert waves[0]==waves[1]
        else:
            assert b>a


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
            assert raw[:2*(edge-1344)]==x[:2*(edge-1344)]
        size=len(current)//2-480
        before,after=span(prior,size,67),span(current,size,67)
        print(label,name,before,after,flush=True)
        assert after>before and current[:2*(size-1344)]==prior[:2*(size-1344)]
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


def verify(root):
    from check_cycle_release import listen_lower
    for label,singer in (("extended",FULL),("compact",SMALL)):
        check(root/label,label,singer)
    listen_lower(root)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    verify(root)
