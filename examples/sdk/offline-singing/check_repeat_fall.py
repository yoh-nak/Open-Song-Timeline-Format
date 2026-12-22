"""Repeat a descending octave across a rest and rebuild the final phrase."""
from pathlib import Path
import json
import sys

from check_sweep_fall import FULL, SMALL, FLAGS, lower, mapping, run, previous, descending, crest, level
from check_voice_choices import encode


def repeated(bpm,gap=120,last=57):
    data=json.loads(descending(bpm))
    track,=[t for t in data["tracks"] if t["id"]=="lower"]
    clip=track["clips"][0]
    clip["notes"][2].update(pitch=57,duration=960-gap)
    clip["vocalPerformances"][0]["phonemeEvents"][2]["duration"]=960-gap
    clip["notes"][-1]["pitch"]=last
    return encode(data)


def save(folder,name,singer,enabled,prior=None):
    cmd=lower(singer,enabled)
    policy=mapping(cmd)[1] if singer==SMALL else None
    lead=FULL+FLAGS+["--rest-edge"]
    data=(folder.parent/(name+".ostf")).read_bytes()
    reports=run(data,folder/name,lead,routes={"voice.lower":cmd},
                ipa_map=policy,strict=True,mix=True,reuse=folder/prior if prior else None)
    print(folder.name,name,[r["mode"] for r in reports],flush=True)


def build(root):
    root.mkdir()
    cases={"base":repeated(100),"revised":repeated(100),"tempo":repeated(90),
           "edit":repeated(90,last=58),"fresh":repeated(90,last=58)}
    for name,data in cases.items():
        (root/(name+".ostf")).write_bytes(data)
    for label,singer in (("extended",FULL),("compact",SMALL)):
        folder=root/label
        folder.mkdir()
        save(folder,"base",singer,False)
        save(folder,"revised",singer,True,"base")
        save(folder,"tempo",singer,True,"revised")
        save(folder,"edit",singer,True,"tempo")
        save(folder,"fresh",singer,True)


def check(folder,label,singer):
    import subprocess
    import wave
    from checkpoint_batch import batch,groups
    from checkpoint_excerpt import excerpt
    cmd=lower(singer,True)
    old,x,_=previous(folder/"base",1)
    job,y,_=previous(folder/"revised",1)
    origin=job["pcm"]["startFrame"]
    for edge in (108000,203040):
        a,b=crest(x,edge-origin),crest(y,edge-origin)
        print(label,edge,a,b,flush=True)
        if label=="compact" and edge==108000:
            assert a==b and a<1
            assert x[:2*(edge-origin)]==y[:2*(edge-origin)]
        else:
            assert b<a-.3
    assert x[2*(108000-origin):2*(203040-origin-3456)]==y[2*(108000-origin):2*(203040-origin-3456)]
    for name,offset in (("revised",0),("tempo",160),("edit",160)):
        source=folder/name
        job,raw,_=previous(source,1)
        a,b=149040+offset,155040+offset
        assert job["phonemes"][2]["endFrame"]==a
        assert job["phonemes"][3]["startFrame"]==b
        assert not any(raw[2*(a-origin):2*(b-origin)])
        assert job["phonemes"][4]["startFrame"]==b+48000
        if name=="tempo":
            continue
        ranges=[[b,b+48000],[104544,108000],[a,b],[108000,a],
                [b+48000,b+48480],[b-240,b+240],[a,b]]
        assert len(groups(ranges,job["pcm"]))==1
        if name=="revised":
            path=folder/"ranges.json"
            path.write_text(json.dumps(ranges),encoding="utf8")
            dest=folder/"batch-output"
            subprocess.run([sys.executable,"-B",str(Path(__file__).with_name("checkpoint_batch.py")),
                            str(source),"1",str(path),str(dest),*cmd],check=True)
            clips=[]
            for i in range(len(ranges)):
                with wave.open(str(dest/str(i)/"excerpt.wav")) as stream:
                    clip=stream.readframes(stream.getnframes())
                clips.append((clip,json.loads((dest/str(i)/"excerpt.json").read_bytes())))
        else:
            clips=batch(source,1,ranges,cmd)
        assert len({r["contextRequestId"] for _,r in clips})==1
        for (clip,report),(start,stop) in zip(clips,ranges,strict=True):
            assert report["pcm"]==dict(job["pcm"],startFrame=start,frameCount=stop-start)
            assert clip==raw[2*(start-origin):2*(stop-origin)]
        # Restore inside the rest with no preceding audio supplied by the host.
        separate,_=excerpt(source,1,a+3000,b+240,cmd)
        assert separate==clips[2][0][6000:]+clips[0][0][:480]
    modes=[json.loads((folder/"edit"/f"{i}.report.json").read_bytes())["mode"] for i in (0,1)]
    assert modes==["reused","partial"]
    for name in ("0.wav","1.wav","mix.wav"):
        assert (folder/"edit"/name).read_bytes()==(folder/"fresh"/name).read_bytes()


def verify(root):
    from checkpoint_batch import groups
    from check_cycle_release import listen_lower
    shape=dict(startFrame=100,frameCount=20)
    assert groups([[110,120],[100,109],[101,104]],shape)==[[100,109,[1,2]],[110,120,[0]]]
    for ranges in ([],[[99,110]],[[101,121]],[[100,100]],[[100,True]],[[100,101.0]],[[105]]):
        try:
            groups(ranges,shape)
        except ValueError:
            continue
        raise AssertionError("invalid selection accepted")
    for label,singer in (("extended",FULL),("compact",SMALL)):
        check(root/label,label,singer)
    listen_lower(root)


if __name__=="__main__":
    root=Path(sys.argv[1])
    build(root)
    verify(root)
