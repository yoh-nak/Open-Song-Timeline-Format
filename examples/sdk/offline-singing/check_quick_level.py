"""Carry the measured release correction through a short vowel checkpoint."""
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
        save(folder,"base",singer,100,True)
        save(folder,"revised",singer,100,True,"base",balance=True)
        save(folder,"edit",singer,90,True,"revised",balance=True)
        save(folder,"fresh",singer,90,True,balance=True)


def dips(job,x):
    a,b=[p["startFrame"]-job["pcm"]["startFrame"] for p in job["phonemes"][5:]]
    return [level(x,(a+b)//2-120,240)-level(x,i-120,240) for i in (a,b)]


def check(folder,label):
    old,x,states=previous(folder/"base",0)
    job,y,points=previous(folder/"revised",0)
    assert old["capabilities"]["timing"]["lookaheadFrames"]+432==job["capabilities"]["timing"]["lookaheadFrames"]
    assert job["capabilities"]["range"]["stateFormat"].endswith("+brief-reattack/3")
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    assert trace(old,states,label)[0]==trace(job,points,label)[0]
    before,after=dips(old,x),dips(job,y)
    print(label,before,after,flush=True)
    if label=="extended":
        assert before[0]==after[0] and 4<after[1]<before[1]-2
    else:
        assert before[1]==after[1] and 3<after[0]<before[0]
    for name,width in (("revised",2040),("edit",2200)):
        job,raw,points=previous(folder/name,0)
        assert previous(folder/name,1)[0]["notes"][3]["startFrame"]==153000+width
        assert [p["frame"] for p in points[4:7]]==[108000,111600,111600+width]
        # Render a v2 control without the extra gain byte at both tempos.
        caps=old["capabilities"]
        control=continuous.render(job,caps,continuous.PROFILES[label])
        dry=base64.b64decode(control["audio"])
        if name=="revised":
            assert dry==x
        print(name,dips(job,dry),dips(job,raw),flush=True)
        cursor=0
        for p in points[5:7]:
            edge=p["frame"]-job["pcm"]["startFrame"]
            assert dry[2*cursor:2*(edge-432)]==raw[2*cursor:2*(edge-432)]
            cursor=edge+432
        assert dry[2*cursor:]==raw[2*cursor:]
        for i in (4,5,6):
            part=suffix(job,points[i],i)
            answer=continuous.render(part,job["capabilities"],continuous.PROFILES[label])
            start=points[i]["frame"]-job["pcm"]["startFrame"]
            assert base64.b64decode(answer["audio"])==raw[2*start:]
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
