"""Measure early vowel recovery and compare v3 resumes."""
import base64
from pathlib import Path
import sys

from check_quick_light import FULL, SMALL, continuous, level, previous, save, score, suffix, trace


def build(root):
    root.mkdir()
    for bpm in (100,90):
        (root/f"chain-{bpm}.ostf").write_bytes(score(bpm))
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,100,True,balance=True)
        save(folder,"revised",singer,100,True,"base",balance=True,recovery=True)
        save(folder,"edit",singer,90,True,"revised",balance=True,recovery=True)
        save(folder,"fresh",singer,90,True,balance=True,recovery=True)


def rebound(raw,edge):
    # Largest fall within 8 ms, scanning 4 ms RMS windows at 1 ms intervals.
    levels=[level(raw,edge+k*48,192) for k in range(4,25)]
    return max(a-min(levels[i:i+9]) for i,a in enumerate(levels[:17]))


def guards():
    import struct
    for room,duration,values in [(2880,4200,[16000]*576+[5000]*960),
                                 (2040,2880,[16000]*576+[5000]*960),
                                 (2040,4200,[80]*576+[20]*960),
                                 (2040,4200,[15000]*1536)]:
        raw=struct.pack("<1536h",*values)
        test=bytearray(raw)
        continuous._quick_recovery(test,0,room,duration)
        assert raw==test


def check(folder,label):
    old,x,states=previous(folder/"base",0)
    job,y,points=previous(folder/"revised",0)
    assert old["capabilities"]["timing"]["lookaheadFrames"]+1536==job["capabilities"]["timing"]["lookaheadFrames"]
    assert job["capabilities"]["range"]["stateFormat"].endswith("+brief-reattack/3")
    assert old["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    assert trace(old,states,label)[0]==trace(job,points,label)[0]
    for name,width in (("revised",2040),("edit",2200)):
        job,raw,points=previous(folder/name,0)
        assert previous(folder/name,1)[0]["notes"][3]["startFrame"]==153000+width
        assert [p["frame"] for p in points[4:7]]==[108000,111600,111600+width]
        control=continuous.render(job,old["capabilities"],continuous.PROFILES[label])
        dry=base64.b64decode(control["audio"])
        if name=="revised":
            assert dry==x
        edge=points[6]["frame"]-job["pcm"]["startFrame"]
        before,after=rebound(dry,edge),rebound(raw,edge)
        print(label,name,before,after,flush=True)
        assert 0<after<before-.1
        assert dry[:2*edge]==raw[:2*edge] and dry[2*(edge+1344):]==raw[2*(edge+1344):]
        assert control["checkpoints"]==points
        for i in (4,5,6):
            part=suffix(job,points[i],i)
            answer=continuous.render(part,job["capabilities"],continuous.PROFILES[label])
            start=points[i]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(answer["audio"])==raw[2*start:]
            assert answer["checkpoints"]==points[i:]
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def verify(root):
    guards()
    from check_held_slide_level import listen
    for label in ("extended","compact"):
        check(root/label,label)
    listen(root,frames=230520)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    verify(root)
