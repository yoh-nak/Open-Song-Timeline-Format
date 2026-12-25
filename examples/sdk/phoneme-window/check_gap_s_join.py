"""Separate the voiced tail from the friction jet at a pre-note IPA s."""
from check_gap_s_rise import sample, previous, db, cast, run, Path, sys, wave, json, deepcopy
from check_trill import matched
from continuous import render, PROFILES
import base64
import struct


def setup(root):
    from check_region_boundary import inputs
    root.mkdir(parents=True,exist_ok=False)
    doc=json.loads(inputs()[0])
    events=doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"]
    events[3].update(start=1840,duration=80)
    for name in ("extended","compact-wide"):
        opts=cast(name)
        opts["default"].extend(["--isolated-s-rise","--short-s-rise","--gap-s-rise","--rest-boundary-resume"])
        if name=="extended":
            opts["default"].append("--sibilant")
        for key,ticks in (("old",880),("gap",879),("new",880),("closed",880)):
            events[2]["duration"]=ticks
            raw=json.dumps(doc,ensure_ascii=False).encode()
            if key=="gap":
                opts["default"].append("--gap-s-join")
            if key=="new":
                (root/"joined.ostf").write_bytes(raw)
            prior=root/(name+"-gap") if key=="closed" else None
            reports=run(raw,root/(name+"-"+key),strict=True,mix=True,reuse=prior,**opts)
            print(name,key,[r["mode"] for r in reports],flush=True)
            if prior:
                assert [r["mode"] for r in reports]==["full","reused"]


def sweep(root):
    rows=[]
    for name in ("compact-wide","extended"):
        old,new=[previous(root/(name+"-"+mode),0)[0] for mode in ("old","new")]
        for vowel in "aieouɑ":
            for midi in (48,60,72,79):
                for job in (old,new):
                    job["phonemes"][2]["symbol"]=vowel
                    job["notes"][1]["midi"]=midi
                x,y=[sample(j,name,2000,0) for j in (old,new)]
                z=sample(new,name,2000,1)
                assert z==sample(old,name,2000,1)
                levels=[db(p[:144]) for p in (x,y,z)]
                before,after=[abs(v-levels[2]) for v in levels[:2]]
                rows.append([name,vowel,midi,before,after])
        group=[r for r in rows if r[0]==name]
        print(name,max(r[3] for r in group),max(r[4] for r in group),sum(r[4]>=r[3] for r in group),flush=True)
    return rows


def components(job,name):
    # Observe the two actual synthesis stages before compression. Test only.
    import inspect
    lines,first=inspect.getsourcelines(render)
    def line(prefix):
        match,=[first+i for i,text in enumerate(lines) if text.strip().startswith(prefix)]
        return match
    before=line('if (symbol == "s" or voiced_z) and frame < end:')
    after=line('if s_air_in and frame-start < s_air_in:')
    voice,air=[],[]
    elapsed=0
    def trace(frame,event,arg):
        nonlocal elapsed
        if frame.f_code is not render.__code__:
            return None
        if event=="line" and frame.f_lineno in (before,after) and len(air)<144:
            if frame.f_lineno==before:
                elapsed+=1
            if elapsed<=1440:
                return trace
            ctx=frame.f_locals
            if ctx["symbol"]=="s":
                if frame.f_lineno==before:
                    voice.append(ctx["sample"])
                else:
                    air.append(ctx["sample"]-voice[-1])
        return trace
    prior=sys.gettrace()
    try:
        sys.settrace(trace)
        sample(job,name,2000,0)
    finally:
        sys.settrace(prior)
    assert len(voice)==len(air)==144
    return voice,air


def verify(root):
    import math
    rows=sweep(root)
    assert all(r[4]<r[3] and r[4]<1.7 for r in rows)
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")
    for name in ("compact-wide","extended"):
        keys=[name+"-"+mode for mode in ("old","new")]
        (base,x,_),(job,y,points)=[previous(root/k,0) for k in keys]
        assert x!=y and previous(root/keys[0],1)[1]==previous(root/keys[1],1)[1]
        assert previous(root/(name+"-closed"),0)==(job,y,points)
        assert (root/(name+"-closed")/"mix.wav").read_bytes()==(root/keys[1]/"mix.wav").read_bytes()
        origin=job["pcm"]["startFrame"]
        edge=job["phonemes"][3]["startFrame"]-origin
        assert x[:2*(edge-768)]==y[:2*(edge-768)]
        for i in (2,3,4):
            frame=job["phonemes"][i]["startFrame"]
            split=frame-origin
            shape=dict(job["pcm"],startFrame=frame,frameCount=job["pcm"]["frameCount"]-split)
            req=dict(job,pcm=shape,resume=points[i],phonemes=job["phonemes"][i:])
            reply=render(req,job["capabilities"],PROFILES[name])
            assert base64.b64decode(reply["audio"])==y[2*split:]
            assert reply["checkpoints"]==points[i:]
        voice,air=components(base,name)
        reduced,hiss=components(job,name)
        error=max(abs(v-w) for v,w in zip(air,hiss))
        change=10*math.log10(sum(v*v for v in reduced)/sum(v*v for v in voice))
        print(name,"pre-compression",error,change,flush=True)
        assert error<1e-14 and change < -40
        matched(root,keys)
        with wave.open(str(root/(name+".wav")),"wb") as out:
            out.setparams((1,2,48000,0,"NONE","NONE"))
            for key in keys:
                with wave.open(str(root/(key+".wav"))) as f:
                    f.setpos(edge-12000)
                    if out.tell():
                        out.writeframes(bytes(24000))
                    out.writeframes(f.readframes(36000))


if __name__=="__main__":
    root=Path(sys.argv[1])
    setup(root)
    verify(root)
