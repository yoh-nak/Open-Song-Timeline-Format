"""Compare brief isolated vowels before anticipatory /s/ in two offline voices."""
from check_short_vowel_s import probe, previous, db, cast, run, Path, sys, wave, json, matched
from continuous import render, PROFILES
import base64
import statistics


def setup(root):
    from check_region_boundary import inputs
    root.mkdir(parents=True,exist_ok=False)
    doc=json.loads(inputs()[0])
    clip=doc["tracks"][0]["clips"][0]
    clip["notes"][1].update(start=1828,duration=92)
    events=clip["vocalPerformances"][0]["phonemeEvents"]
    for name in ("extended","compact-wide"):
        opts=cast(name)
        opts["default"].extend(["--isolated-s-rise","--short-s-rise","--gap-s-rise"])
        if name=="extended":
            opts["default"].append("--sibilant")
        for key,tick in (("old",1840),("new",1840),("body",1840),("fresh",1844),("partial",1844)):
            if key=="new":
                opts["default"].extend(["--gap-s-join","--short-vowel-s"])
            if key=="body":
                opts["default"].append("--brief-vowel-s")
            events[2].update(start=1828,duration=tick-1828)
            events[3].update(start=tick,duration=1920-tick)
            raw=json.dumps(doc,ensure_ascii=False).encode()
            (root/f"{tick}.ostf").write_bytes(raw)
            prior=root/(name+"-body") if key=="partial" else None
            reports=run(raw,root/(name+"-"+key),strict=True,mix=True,reuse=prior,**opts)
            print(name,key,[r["mode"] for r in reports],flush=True)
            if prior:
                assert [r["mode"] for r in reports]==["partial","reused"]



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
        assert end-start==300
        assert pcm[:2*(start+48)]==before[:2*(start+48)]
        assert pcm[2*(end-48):]==before[2*(end-48):]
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



def sweep(root):
    rows=[]
    for name in ("extended","compact-wide"):
        jobs=[previous(root/(name+"-"+key),0)[0] for key in ("old","new","body")]
        for ms in range(3,13):
            for pitch,vowel in ((48,"o"),(60,"i"),(71,"ɑ"),(76,"a")):
                a,b,c=[probe(job,name,ms,42,pitch,vowel) for job in jobs]
                assert b[1:]==c[1:]
                assert b[0][:48]==c[0][:48] and b[0][-48:]==c[0][-48:]
                if ms in (3,12):
                    assert b==c
                rows.append([name,ms,pitch,vowel,db(b[0])-db(a[0]),db(c[0])-db(a[0])])
    return rows


def check(root):
    verify(root)
    rows=sweep(root)
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")
    print("median absolute dB",*[statistics.median(abs(r[i]) for r in rows) for i in (4,5)])
    print("closer",sum(abs(r[5])<abs(r[4]) for r in rows))
    print("six ms",*[max(abs(r[i]) for r in rows if r[1]==6) for i in (4,5)])
    print("worse",[r for r in rows if abs(r[5])>abs(r[4])][:5])
    assert len(rows)==80 and all(abs(r[5])<=abs(r[4]) for r in rows)


if __name__=="__main__":
    root=Path(sys.argv[1])
    setup(root)
    check(root)
