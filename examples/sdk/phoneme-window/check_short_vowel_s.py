"""Short vowel RMS before an anticipatory s with two reference voices."""
from check_gap_s_join import previous, db, cast, run, Path, sys, wave, json, deepcopy, matched
from continuous import render, PROFILES
import base64
import struct


def probe(job,name,ms,fric_ms,midi=71,symbol="ɑ"):
    req=deepcopy(job)
    left,fric,vowel=req["phonemes"][2:5]
    edge=vowel["startFrame"]
    start=edge-48*fric_ms
    fric["startFrame"]=start
    left.update(startFrame=start-48*ms,endFrame=start,symbol=symbol)
    vowel["endFrame"]=edge+480
    req["notes"][1].update(startFrame=left["startFrame"],midi=midi)
    req["phonemes"]=[left,fric,vowel]
    req["pcm"].update(startFrame=left["startFrame"],frameCount=48*(ms+fric_ms)+480)
    reply=render(req,req["capabilities"],PROFILES[name])
    pcm=base64.b64decode(reply["audio"])
    n=ms*48
    return struct.unpack_from(f"<{n}h",pcm),pcm[2*n:],reply["checkpoints"]


def setup(root):
    from check_region_boundary import inputs
    root.mkdir(parents=True,exist_ok=False)
    doc=json.loads(inputs()[0])
    clip=doc["tracks"][0]["clips"][0]
    clip["notes"][1].update(start=1810,duration=110)
    events=clip["vocalPerformances"][0]["phonemeEvents"]
    for name in ("extended","compact-wide"):
        opts=cast(name)
        opts["default"].extend(["--isolated-s-rise","--short-s-rise","--gap-s-rise"])
        if name=="extended":
            opts["default"].append("--sibilant")
        for key,tick in (("old",1840),("new",1840),("body",1840),("fresh",1848),("partial",1848)):
            if key=="new":
                opts["default"].append("--gap-s-join")
            if key=="body":
                opts["default"].append("--short-vowel-s")
            events[2].update(start=1810,duration=tick-1810)
            events[3].update(start=tick,duration=1920-tick)
            raw=json.dumps(doc,ensure_ascii=False).encode()
            (root/f"{tick}.ostf").write_bytes(raw)
            prior=root/(name+"-body") if key=="partial" else None
            reports=run(raw,root/(name+"-"+key),strict=True,mix=True,reuse=prior,**opts)
            print(name,key,[r["mode"] for r in reports],flush=True)
            if prior:
                assert [r["mode"] for r in reports]==["partial","reused"]


def sweep(ref):
    rows=[]
    for name in ("compact-wide","extended"):
        dry,join=[previous(ref/(name+"-"+key),0)[0] for key in ("old","new")]
        active=previous(ref/(name+"-body"),0)[0]
        for ms in (6,8,10,12,16,20,24,30,40,60):
            for pitch,sym in ((48,"o"),(60,"i"),(71,"ɑ"),(76,"a")):
                for consonant in (8,42,80):
                    x,y,z=[probe(j,name,ms,consonant,pitch,sym) for j in (dry,join,active)]
                    assert y[1:]==z[1:]
                    assert y[0][:48]==z[0][:48] and y[0][-48:]==z[0][-48:]
                    rows.append([name,ms,pitch,sym,consonant,db(y[0])-db(x[0]),db(z[0])-db(x[0])])
    return rows


def verify(root):
    for name in ("compact-wide","extended"):
        keys=[name+"-"+k for k in ("old","new","body")]
        for i in (0,1):
            assert previous(root/(name+"-fresh"),i)==previous(root/(name+"-partial"),i)
        assert (root/(name+"-fresh")/"mix.wav").read_bytes()==(root/(name+"-partial")/"mix.wav").read_bytes()
        assert len({previous(root/k,1)[1] for k in keys})==1
        job,pcm,points=previous(root/keys[2],0)
        before=previous(root/keys[1],0)[1]
        origin=job["pcm"]["startFrame"]
        start,end=[e["startFrame"]-origin for e in job["phonemes"][2:4]]
        assert end-start==1100
        assert pcm[:2*(start+48)]==before[:2*(start+48)]
        assert pcm[2*(end-192):]==before[2*(end-192):]
        for i,split in ((2,start),(3,end)):
            shape=dict(job["pcm"],startFrame=origin+split,frameCount=job["pcm"]["frameCount"]-split)
            suffix=dict(job,resume=points[i],pcm=shape,phonemes=job["phonemes"][i:])
            reply=render(suffix,job["capabilities"],PROFILES[name])
            assert base64.b64decode(reply["audio"])==pcm[2*split:]
            assert reply["checkpoints"]==points[i:]
        x,y,z=matched(root,keys).values()
        print(name,[round(db(t[start:end]),3) for t in (x,y,z)],flush=True)
        assert abs(db(z[start:end])-db(x[start:end])) < abs(db(y[start:end])-db(x[start:end]))
        with wave.open(str(root/(name+".wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            for key in keys[1:]:
                with wave.open(str(root/(key+".wav"))) as f:
                    f.setpos(start-4800)
                    if out.tell():
                        out.writeframes(bytes(24000))
                    out.writeframes(f.readframes(30000))


def check(root):
    from statistics import median
    verify(root)
    rows=sweep(root)
    assert len(rows)==240
    assert all(abs(r[6])<=abs(r[5]) for r in rows)
    assert sum(abs(r[6])<abs(r[5]) for r in rows)==168
    print("median absolute dB",*[median(abs(r[i]) for r in rows) for i in (5,6)])
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


if __name__=="__main__":
    root=Path(sys.argv[1])
    setup(root)
    check(root)
