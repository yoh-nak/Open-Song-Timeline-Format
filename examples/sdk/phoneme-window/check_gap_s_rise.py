"""Measure very short pauses before a voiced vowel preceded by s."""
from check_short_s_rise import db, PROFILES, render, previous, base64, deepcopy, struct, cast, run
from pathlib import Path
import json
import sys
import wave


def sample(job,name,frames,gap):
    req=deepcopy(job)
    left,fric,vowel=req["phonemes"][2:5]
    edge=vowel["startFrame"]
    start=edge-frames
    fric["startFrame"]=start
    left.update(startFrame=start-gap-1440,endFrame=start-gap)
    vowel["endFrame"]=edge+960
    req["phonemes"]=[left,fric,vowel]
    req["pcm"].update(startFrame=left["startFrame"],frameCount=1440+gap+frames+960)
    reply=render(req,req["capabilities"],PROFILES[name])
    pcm=base64.b64decode(reply["audio"])
    assert pcm[2880:2880+2*gap]==bytes(2*gap)
    return struct.unpack_from(f"<{frames+960}h",pcm,2880+2*gap)


def setup(root):
    from check_region_boundary import inputs
    root.mkdir(parents=True,exist_ok=False)
    doc=json.loads(inputs()[0])
    events=doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[3].update(start=1840,duration=80)
    for name in ("extended","compact-wide"):
        opts=cast(name)
        opts["default"].extend(["--isolated-s-rise","--short-s-rise","--rest-boundary-resume"])
        if name=="extended":
            opts["default"].append("--sibilant")
        for key,ticks in (("old",876),("long",840),("new",876),("partial",876)):
            events[2]["duration"]=ticks
            raw=json.dumps(doc,ensure_ascii=False).encode()
            if key=="long":
                opts["default"].append("--gap-s-rise")
            if key=="new":
                (root/"two-ms.ostf").write_bytes(raw)
            prior=root/(name+"-long") if key=="partial" else None
            reports=run(raw,root/(name+"-"+key),strict=True,mix=True,reuse=prior,**opts)
            print(name,key,[r["mode"] for r in reports],flush=True)
            if prior:
                assert [r["mode"] for r in reports]==["partial","reused"]


def verify(root):
    from check_trill import matched
    measurements=[]
    for name in ("extended","compact-wide"):
        old,new,partial=[root/(name+"-"+k) for k in ("old","new","partial")]
        for i in (0,1):
            assert previous(new,i)==previous(partial,i)
        assert (new/"mix.wav").read_bytes()==(partial/"mix.wav").read_bytes()
        assert previous(old,1)[1]==previous(new,1)[1]
        job,pcm,points=previous(new,0)
        base,original,_=previous(old,0)
        origin=job["pcm"]["startFrame"]
        start=103600-origin
        assert job["phonemes"][2]["endFrame"]==103500
        assert job["phonemes"][3]["startFrame"]==103600
        assert pcm[:2*start]==original[:2*start]
        assert pcm[2*(start+286):]==original[2*(start+286):]
        assert pcm[2*(start-100):2*start]==bytes(200)
        for index in (3,4):
            frame=job["phonemes"][index]["startFrame"]
            split=frame-origin
            shape=dict(job["pcm"],startFrame=frame,frameCount=job["pcm"]["frameCount"]-split)
            suffix=dict(job,pcm=shape,resume=points[index],phonemes=job["phonemes"][index:])
            reply=render(suffix,job["capabilities"],PROFILES[name])
            assert base64.b64decode(reply["audio"])==pcm[2*split:]
            assert reply["checkpoints"]==points[index:]
        keys=[name+"-old",name+"-new"]
        x,y=matched(root,keys).values()
        print(name, "score",db(x[start:start+144]),db(y[start:start+144]),flush=True)
        with wave.open(str(root/(name+".wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            for key in keys:
                with wave.open(str(root/(key+".wav"))) as f:
                    f.setpos(start-12000)
                    if out.tell():
                        out.writeframes(bytes(24000))
                    out.writeframes(f.readframes(36000))
        for frames in (576,2000,4800):
            rows=[]
            for gap in (0,1,48,96,240,480,720,960,1200,1439,1440,1920):
                a,b=[sample(j,name,frames,gap) for j in (base,job)]
                if not gap or gap>=1440:
                    assert a==b
                assert a[frames:]==b[frames:]
                rows.append([gap,db(a[:144]),db(b[:144])])
            assert abs(rows[1][2]-rows[0][2]) < abs(rows[1][1]-rows[0][1])
            assert all(b[2]<=a[2]+.001 for a,b in zip(rows,rows[1:]))
            measurements.append(dict(singer=name,frames=frames,levels=rows))
            print(name,frames,[round(abs(rows[1][i]-rows[0][i]),2) for i in (1,2)],flush=True)
    (root/"measurements.json").write_text(json.dumps(measurements,indent=2),encoding="utf8")


if __name__=="__main__":
    root=Path(sys.argv[1])
    setup(root)
    verify(root)
