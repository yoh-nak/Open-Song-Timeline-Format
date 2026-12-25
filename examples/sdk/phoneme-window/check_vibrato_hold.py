"""Repeated portamento, held pitch, and vibrato within one vowel."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import json
import sys
import struct
import wave

from check_vowel_motion import FLAGS, MS, START, capabilities, vibrato, synth, rms
import continuous


def contour(kind,depth=30):
    if kind=="pause":
        # 5 Hz triangle, stop for 50 ms at the crest after two cycles.
        return [(0,0),(50,depth),(150,-depth),(250,depth),(350,-depth),
                (450,depth),(500,depth),(600,-depth),(700,depth),(800,-depth),
                (900,depth),(1000,-depth)]
    if kind=="steps":
        return [(i*100+t,depth*(-1)**i) for i in range(10) for t in (0,80)]
    if kind=="drift":
        return [(i*100+t,(depth+t/500)*(-1)**i) for i in range(10) for t in (0,20,40,60,80)]
    if kind=="smooth":
        return [(0,0)]+[(50+i*100,depth*(-1)**i) for i in range(10)]+[(1000,0)]
    raise ValueError(kind)


def job_for(kind,v="i",midi=79):
    job=vibrato(v,midi,5,30)
    job["pitchCurves"][0]["points"]=[dict(frame=START+t*MS,value=y) for t,y in contour(kind)]
    return job


def matrix(root):
    root.mkdir(parents=True,exist_ok=True)
    old=capabilities(*FLAGS)
    new=capabilities(*FLAGS,"--score-vibrato-level")
    assert new["engineId"].endswith("+score-vib/4")
    rows=[]
    for v,midi in (("i",79),("ɯ",79),("e",84)):
        for kind in ("pause","steps","drift","smooth"):
            job=job_for(kind,v,midi)
            a,states=synth(job,old)
            b,updated=synth(job,new)
            assert states==updated
            changed=[i-START for i,(x,y) in enumerate(zip(a,b)) if x!=y]
            if kind in ("steps","drift"):
                assert not changed
            else:
                assert changed
            if kind=="pause":
                assert min(changed)<450*MS and max(changed)>=500*MS
                assert not any(450*MS<=i<500*MS for i in changed)
            pcm=dict(job["pcm"],startFrame=START,frameCount=1000*MS)
            resumed,_=synth(dict(job,pcm=pcm,resume=updated[1],phonemes=job["phonemes"][1:]),new)
            assert resumed==b[START:]
            rows.append(dict(vowel=v,midi=midi,kind=kind,changed=len(changed)))
            print(v,kind,len(changed),flush=True)
    (root/"holds.json").write_bytes(json.dumps(rows,ensure_ascii=False,indent=2).encode())


def duet(root,hold_ticks=48,extend_ticks=24,*,rates=(0,0)):
    from check_formant_bank import fixture,render,selection
    from check_pitch_reader import receive
    root.mkdir(parents=True,exist_ok=True)
    score=json.loads(fixture()[0])
    clip=score["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"]=79
    perf=clip["vocalPerformances"][0]
    perf["pitchCurves"]=perf["pitchCurves"][1:]
    points=[dict(at=1920+t*960//1000,value=y) for t,y in contour("pause")]
    points[6]["at"]=points[5]["at"]+hold_ticks
    perf["pitchCurves"][0]["points"]=points
    opts=selection()
    opts["default"].extend(FLAGS)
    for name,prior in (("off",None),("on","off"),("long","on"),("fresh",None)):
        if name=="on":
            opts["default"].append("--score-vibrato-level")
        if name=="long":
            points[6]["at"]+=extend_ticks
        ticks=points[6]["at"]-points[5]["at"]
        rate=rates[int(name in ("long","fresh"))]
        points[6]["value"]=30+rate*ticks/960 if rate else 30
        source=json.dumps(score,ensure_ascii=False).encode()
        folder=root/name
        folder.mkdir()
        (folder/"duet.ostf").write_bytes(source)
        reports,audit=render(source,folder/"audio",**opts,start_frame=12000,pitch_plan=True,
                             reuse=root/prior/"audio" if prior else None)
        modes=[r["mode"] for r in reports]
        print(name,modes,flush=True)
        assert modes=={"off":["full","full"],"on":["full","reused"],
                       "long":["partial","reused"],"fresh":["full","full"]}[name]
        targets=receive(folder,dict(bindings=opts["singer_bindings"],startFrame=12000,moves=[],
                                    pitchEdit=None,audit=audit,report=dict(voices=reports)))
        hold=targets[0]["phones"][4]["segments"][5]
        assert hold["firstCents"]==30
        expected=30+rate*(ticks*50-1)/48000
        assert abs(hold["lastCents"]-expected)<1e-8
        assert hold["startFrame"]==129600 and hold["endFrame"]==108000+(points[6]["at"]-1920)*50
        if name in ("off","long"):
            reference=targets
        else:
            assert reference==targets
    for f in ("0.wav","1.wav","mix.wav"):
        assert (root/"long/audio"/f).read_bytes()==(root/"fresh/audio"/f).read_bytes()
    print("edited hold exact",flush=True)


def guards():
    for length in (1199,1200,1201,2400):
        for drift in (0,5):
            answers=[]
            for cuts in (1,4):
                points=[dict(frame=START+t*MS,value=y) for t,y in contour("pause")]
                extra=[]
                for i in range(1,cuts+1):
                    n=i*length//cuts
                    extra.append(dict(frame=START+450*MS+n,value=30+drift*n/48000))
                points[6:7]=extra
                curve=dict(interpolation="linear",points=points)
                spans=list(continuous._vibrato_spans(curve,START,START+48000))
                assert len(spans)==(1 if length<1200 else 2)
                answers.append(spans)
            assert answers[0]==answers[1]
    print("hold threshold and subdivisions passed",flush=True)


def compare(root):
    from check_pitch_reader import samples_at
    off,on=[samples_at(root,label+"/audio",0) for label in ("off","on")]
    assert samples_at(root,"off/audio",1)==samples_at(root,"on/audio",1)
    start=108000-12000
    a,b=start+450*MS,start+500*MS
    assert off[a:b]==on[a:b]
    assert off[start:a]!=on[start:a] and off[b:start+48000]!=on[b:start+48000]
    assert off[:start]==on[:start] and off[start+48000:]==on[start+48000:]
    for name,signal in (("off",off),("on",on)):
        gain=2200/rms(signal)
        with wave.open(str(root/(name+"-matched.wav")),"wb") as w:
            w.setparams((1,2,48000,0,"NONE","NONE"))
            w.writeframes(struct.pack(f"<{len(signal)}h",*(round(v*gain) for v in signal)))
    print("2400 held frames exact",flush=True)


def check(root):
    guards()
    matrix(root)
    duet(root)
    compare(root)


if __name__=="__main__":
    if len(sys.argv)==2:
        check(Path(sys.argv[1]))
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
