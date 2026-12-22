"""Close the final vowel inside its gate when the voice ends before the mix."""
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
        save(folder,"base",singer,100,True,balance=True,recovery=True)
        save(folder,"revised",singer,100,True,"base",balance=True,recovery=True,close=True)
        save(folder,"edit",singer,90,True,"revised",balance=True,recovery=True,close=True)
        save(folder,"fresh",singer,90,True,balance=True,recovery=True,close=True)


def check(folder,label):
    import struct
    from checkpoint_excerpt import excerpt, save as save_clip
    from check_quick_light import chain_command
    cmd=chain_command(FULL if label=="extended" else SMALL,True,True,True,True)
    old,x,states=previous(folder/"base",0)
    job,y,points=previous(folder/"revised",0)
    assert old["capabilities"]["timing"]==job["capabilities"]["timing"]
    assert old["capabilities"]["engineId"]!=job["capabilities"]["engineId"]
    assert previous(folder/"base",1)[1]==previous(folder/"revised",1)[1]
    assert trace(old,states,label)[0]==trace(job,points,label)[0]
    for name,width in (("revised",2040),("edit",2200)):
        source=folder/name
        job,raw,points=previous(source,0)
        end=job["phonemes"][-1]["endFrame"]
        assert end==115800+width
        assert previous(source,1)[0]["notes"][3]["startFrame"]==153000+width
        control=continuous.render(job,old["capabilities"],continuous.PROFILES[label])
        dry=base64.b64decode(control["audio"])
        if name=="revised":
            assert dry==x
        edge=end-job["pcm"]["startFrame"]
        assert raw[:2*(edge-144)]==dry[:2*(edge-144)]
        assert raw[2*edge:]==dry[2*edge:] and not any(raw[2*(edge-1):])
        last=struct.unpack_from("<h",dry,2*(edge-1))[0]
        assert last!=0
        print(label,name,end,last,"-> 0",flush=True)
        # Ask a new engine process for adjacent pieces, including a rest-only request.
        pieces=[]
        bounds=[end-480,end-144,end,end+480]
        for a,b in zip(bounds,bounds[1:]):
            chunk,report=excerpt(source,0,a,b,cmd)
            assert report["pcm"]["startFrame"]==a and len(chunk)==2*(b-a)
            pieces.append(chunk)
        assert b"".join(pieces)==raw[2*(edge-480):2*(edge+480)]
        chunk,report=excerpt(source,0,end-4200,end+4800,cmd)
        save_clip(folder/(name+"-exit"),chunk,report)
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
